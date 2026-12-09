"""Read-only audit of fresh successor-holdout window availability.

Applies the owner-approved forward-return eligibility rule to the stored model
tables and reports which as-of dates have enough eligible rows to serve as an
evaluation window. It never writes to the database, never freezes a holdout, and
never runs an evaluation.
"""

from __future__ import annotations

import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path

from sqlalchemy import create_engine, text

ROOT = Path(__file__).resolve().parents[1]

RULE_ID = "FORWARD-RETURN-ELIGIBILITY-V1"
MIN_PRICE = 1.00
MAX_FORWARD_RETURN = 10.0
MIN_FORWARD_RETURN_EXCLUSIVE = -0.99
MIN_WINDOW_ROWS = 2000
CLOSED_HOLDOUT_AS_OF = "2025-10-31"

WINDOW_QUERY = """
SELECT s.as_of_date,
       count(*) FILTER (
           WHERE f.current_price >= :min_price
             AND fr.total_return <= :max_return
             AND fr.total_return > :min_return
       ) AS eligible_rows
FROM model.scores s
JOIN model.features f
  ON f.security_id = s.security_id AND f.as_of_date = s.as_of_date
JOIN model.forward_returns fr
  ON fr.security_id = s.security_id
 AND fr.as_of_date = s.as_of_date
 AND fr.window_days = 252
WHERE s.as_of_date > :after_date
  AND s.composite_score IS NOT NULL
  AND f.current_price IS NOT NULL
  AND f.current_price > 0
  AND fr.total_return IS NOT NULL
GROUP BY s.as_of_date
ORDER BY s.as_of_date
"""

MISSING_FORWARD_QUERY = """
SELECT s.as_of_date,
       count(*) AS scored_rows,
       count(fr.security_id) AS forward_rows
FROM model.scores s
LEFT JOIN model.forward_returns fr
  ON fr.security_id = s.security_id
 AND fr.as_of_date = s.as_of_date
 AND fr.window_days = 252
WHERE s.as_of_date > :after_date
  AND s.composite_score IS NOT NULL
GROUP BY s.as_of_date
HAVING count(*) >= :min_rows
ORDER BY s.as_of_date
LIMIT 6
"""


def database_url() -> str:
    url = os.environ.get("DATABASE_URL")
    if url:
        return url
    env_file = ROOT / ".env"
    for line in env_file.read_text(encoding="utf-8").splitlines():
        if line.startswith("DATABASE_URL="):
            return line.split("=", 1)[1].strip()
    raise SystemExit("DATABASE_URL not set and not found in .env")


def scalar(conn, sql, **params):
    return conn.execute(text(sql), params).scalar()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    engine = create_engine(database_url())
    with engine.connect() as conn:
        market_max = scalar(conn, "SELECT max(observation_date) FROM raw.market_data")
        forward_max = scalar(
            conn,
            "SELECT max(as_of_date) FROM model.forward_returns "
            "WHERE window_days = 252 AND total_return IS NOT NULL",
        )
        scores_max = scalar(
            conn, "SELECT max(as_of_date) FROM model.scores WHERE composite_score IS NOT NULL"
        )
        rows = conn.execute(
            text(WINDOW_QUERY),
            {
                "after_date": CLOSED_HOLDOUT_AS_OF,
                "min_price": MIN_PRICE,
                "max_return": MAX_FORWARD_RETURN,
                "min_return": MIN_FORWARD_RETURN_EXCLUSIVE,
            },
        ).mappings()
        post_holdout = [
            {
                "as_of_date": str(row["as_of_date"]),
                "eligible_rows": int(row["eligible_rows"]),
                "meets_minimum": int(row["eligible_rows"]) >= MIN_WINDOW_ROWS,
            }
            for row in rows
        ]
        missing_rows = conn.execute(
            text(MISSING_FORWARD_QUERY),
            {"after_date": CLOSED_HOLDOUT_AS_OF, "min_rows": MIN_WINDOW_ROWS},
        ).mappings()
        missing_forward = [
            {
                "as_of_date": str(row["as_of_date"]),
                "scored_rows": int(row["scored_rows"]),
                "forward_rows": int(row["forward_rows"]),
            }
            for row in missing_rows
        ]

    report = {
        "schema": "g3_fresh_window_availability/v1",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "promotion_claim": False,
        "rule": {
            "rule_id": RULE_ID,
            "min_price": MIN_PRICE,
            "max_forward_return": MAX_FORWARD_RETURN,
            "min_forward_return_exclusive": MIN_FORWARD_RETURN_EXCLUSIVE,
            "min_window_rows": MIN_WINDOW_ROWS,
            "excluded_as_of": {
                "closed_holdout": CLOSED_HOLDOUT_AS_OF,
                "candidate_freeze": "2025-09-30",
            },
        },
        "database": {
            "market_data_max_observation_date": str(market_max),
            "forward_returns_max_as_of": str(forward_max),
            "scores_max_as_of": str(scores_max),
        },
        "post_closed_holdout_windows": post_holdout,
        "next_scored_dates_missing_forward_returns": missing_forward,
        "eligible_fresh_windows": [w for w in post_holdout if w["meets_minimum"]],
        "status": "blocked" if not any(w["meets_minimum"] for w in post_holdout) else "available",
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
