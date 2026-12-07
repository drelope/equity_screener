"""Extract a candidate holdout CSV from stored model data (DRAFT, non-frozen).

The date, universe, and score provenance are an owner decision (gap register
B1/B3). This tool only extracts rows that already exist in the warehouse:
precomputed `model.scores.composite_score`, `model.features.current_price`, and
`model.forward_returns.total_return` for one explicit as-of date. It does no
feature engineering, does not write to the database, does not freeze anything,
and never edits DEC-002.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, text

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.crispdm import g3_holdout as g3  # noqa: E402

QUERY = """
SELECT s.security_id::text AS security_id,
       s.as_of_date::text AS as_of_date,
       s.composite_score,
       fr.total_return AS forward_return,
       f.current_price AS price
FROM model.scores s
JOIN model.features f
  ON f.security_id = s.security_id AND f.as_of_date = s.as_of_date
JOIN model.forward_returns fr
  ON fr.security_id = s.security_id
 AND fr.as_of_date = s.as_of_date
 AND fr.window_days = 252
WHERE s.as_of_date = :as_of
  AND s.composite_score IS NOT NULL
  AND f.current_price IS NOT NULL
  AND f.current_price > 0
  AND fr.total_return IS NOT NULL
ORDER BY s.security_id
"""


def database_url() -> str:
    url = os.environ.get("DATABASE_URL")
    if url:
        return url
    env_file = ROOT / ".env"
    if env_file.is_file():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            if line.startswith("DATABASE_URL="):
                return line.split("=", 1)[1].strip()
    raise SystemExit("DATABASE_URL is not set")


def extract(as_of: str) -> pd.DataFrame:
    engine = create_engine(database_url())
    with engine.connect() as connection:
        df = pd.read_sql_query(text(QUERY), connection, params={"as_of": as_of})
    for col in ("composite_score", "forward_return", "price"):
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    return df


def projected_snapshot_hash(csv_path: Path) -> str:
    with tempfile.TemporaryDirectory() as tmp:
        staging = Path(tmp) / "holdout"
        staging.mkdir()
        shutil.copyfile(csv_path, staging / g3.HOLDOUT_FILE)
        return g3.compute_directory_hash(staging)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--as-of", required=True, help="explicit as-of date (YYYY-MM-DD)")
    parser.add_argument("--out", type=Path, required=True, help="candidate CSV path (not frozen)")
    parser.add_argument("--report", type=Path, required=True, help="provenance report path")
    args = parser.parse_args()

    df = extract(args.as_of)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(args.out, index=False)
    validated = g3.load_holdout_file(args.out)
    report = {
        "schema": "holdout_candidate_report/v1",
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "as_of": args.as_of,
        "source": "read-only extraction from model.scores/model.features/model.forward_returns",
        "sql": " ".join(QUERY.split()),
        "candidate_csv": str(args.out.relative_to(ROOT))
        if args.out.is_relative_to(ROOT)
        else str(args.out),
        "candidate_sha256": g3.sha256_file(args.out),
        "projected_snapshot_hash": projected_snapshot_hash(args.out),
        "projected_hash_note": "Provisional: valid only if the owner freezes this exact CSV as holdout.csv; DEC-002 is not edited.",
        "size_bytes": args.out.stat().st_size,
        "record_count": int(len(validated)),
        "periods": int(validated["as_of_date"].nunique()),
        "mean_composite_score": float(validated["composite_score"].mean()),
        "mean_forward_return": float(validated["forward_return"].mean()),
        "min_price": float(validated["price"].min()),
        "max_price": float(validated["price"].max()),
        "has_benchmark_return": "benchmark_return" in validated.columns,
        "not_frozen": True,
        "dec002_edited": False,
        "promotion_claim": False,
        "owner_rulings_pending": ["B1", "B3", "D8"],
    }
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"rows={report['record_count']} as_of={args.as_of} sha256={report['candidate_sha256']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
