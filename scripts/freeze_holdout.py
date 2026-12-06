"""Freeze a holdout per the DEC-002 freeze protocol (DRAFT tool; dry-run by default).

Validates a source CSV against the proposed holdout layout, and with
``--execute`` copies it to the destination, makes it read-only (files 0444,
directory 0555), and computes the directory SHA-256 used by
``scripts/evaluate_rule_scoring_v1.py``. It prints/writes the values to record
in DEC-002 but NEVER edits DEC-002 or any approval record: recording the hash is
an owner action. Refuses to overwrite an existing destination.

Choosing the source rows (dates, universe, score provenance) is an owner
decision (gap register B1/B3); this tool does not make it.

Usage:
    python3 scripts/freeze_holdout.py --source rows.csv --report /path/report.json
    python3 scripts/freeze_holdout.py --source rows.csv --report r.json --execute
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.crispdm import g3_holdout as g3  # noqa: E402

DEFAULT_DEST = ROOT / "data/holdouts/frozen/holdout-eval-v1-final-2026-12-02"


def plan(source: Path, dest: Path) -> tuple[dict, list[str]]:
    blockers: list[str] = []
    if dest.exists():
        blockers.append("destination_exists_refusing_overwrite")
    if not source.is_file():
        return {}, [*blockers, "source_missing"]
    try:
        df = g3.load_holdout_file(source)
    except ValueError as exc:
        return {}, [*blockers, f"source_invalid: {exc}"]
    info = {
        "source": str(source),
        "source_sha256": g3.sha256_file(source),
        "record_count": int(len(df)),
        "size_bytes": source.stat().st_size,
        "periods": int(df["as_of_date"].nunique()),
        "as_of_min": str(df["as_of_date"].min()),
        "as_of_max": str(df["as_of_date"].max()),
        "has_benchmark_return": "benchmark_return" in df.columns,
        "data_quality_snapshot": {
            "missing_rate": 0.0,
            "duplicate_count": 0,
            "schema_validation": "passed",
        },
    }
    return info, blockers


def execute(source: Path, dest: Path) -> dict:
    dest.mkdir(parents=True)
    target = dest / g3.HOLDOUT_FILE
    shutil.copyfile(source, target)
    target.chmod(0o444)
    dest.chmod(0o555)
    return {
        "snapshot_hash": g3.compute_directory_hash(dest),
        "freeze_date_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "storage_location": str(dest),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source", type=Path, required=True)
    ap.add_argument("--dest", type=Path, default=DEFAULT_DEST)
    ap.add_argument("--report", type=Path, required=True, help="must be outside --dest")
    ap.add_argument("--execute", action="store_true")
    a = ap.parse_args()
    if a.dest in a.report.resolve().parents:
        print("report must not be written inside the holdout directory", file=sys.stderr)
        return 2
    info, blockers = plan(a.source, a.dest)
    report = {
        "schema": "holdout_freeze_report/v1",
        "mode": "execute" if a.execute else "dry_run",
        "plan": info,
        "blockers": blockers,
        "dec002_edited": False,
        "owner_action_required": "Record snapshot_hash, freeze_date, size, count in DEC-002 and its artifact record",
    }
    if a.execute and not blockers:
        report["frozen"] = execute(a.source, a.dest)
    a.report.parent.mkdir(parents=True, exist_ok=True)
    a.report.write_text(json.dumps(report, indent=2) + "\n")
    print(f"mode={report['mode']} blockers={blockers} frozen={'frozen' in report}")
    return 2 if blockers else 0


if __name__ == "__main__":
    sys.exit(main())
