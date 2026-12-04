"""G3 frozen-holdout evaluation of rule_scoring_v1 (DRAFT, non-promotion).

Verifies the DEC-002 frozen holdout (hash, read-only), checks the DEC-003
policy reference, then computes descriptive ranking metrics twice and compares
them. Fail-closed: any unmet precondition writes a ``blocked`` record and exits
2. Exit 0 means "evidence produced", never "accepted": DEC-003 has no numeric
model-performance threshold, so the verdict is ``not_determinable``.

Usage:
    python3 scripts/evaluate_rule_scoring_v1.py --out <dir>
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.crispdm import g3_holdout as g3  # noqa: E402
from src.crispdm.run_manifest import get_git_state  # noqa: E402
from src.crispdm.versioning import MODEL_VERSION  # noqa: E402

VAL = ROOT / "docs/speckit-recovery/08-implementation-validation"
DEC002 = VAL / "dec-002-holdout-freeze-record-v1.0.0.json"
DEC003 = VAL / "dec-003-acceptance-policy-ap-p0-001-v1.0.0.json"
EXPECTED_HOLDOUT_ID = "HOLDOUT-EVAL-V1-FINAL-FREEZE-2026-12-02"


def run(dec002_path: Path, dec003_path: Path, holdout_dir: Path | None, out: Path) -> dict:
    dec002 = json.loads(dec002_path.read_text())
    dec003 = json.loads(dec003_path.read_text())
    blockers: list[str] = []
    ds = dec002["holdout_dataset"]
    if ds["id"] != EXPECTED_HOLDOUT_ID:
        blockers.append("holdout_id_mismatch")
    pol = dec003.get("acceptance_policy", {})
    if dec003.get("status") != "approved" or (pol.get("id"), pol.get("version")) != (
        "AP-P0-001",
        "1.0.0",
    ):
        blockers.append("dec003_policy_not_approved_ap_p0_001_v1_0_0")
    directory = holdout_dir or (ROOT / ds["storage_location"])
    integrity = g3.verify_holdout(dec002, directory)
    blockers += integrity["blockers"]
    record = {
        "schema": "g3_holdout_evaluation/v1",
        "model_version": MODEL_VERSION,
        "holdout_id": ds["id"],
        "policy": {
            "id": pol.get("id"),
            "version": pol.get("version"),
            "file_sha256": g3.sha256_file(dec003_path),
        },
        "dec002_file_sha256": g3.sha256_file(dec002_path),
        "integrity": integrity,
        "git": get_git_state(ROOT),
        "created_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "acceptance_verdict": "not_determinable",
        "verdict_note": "DEC-003 defines no numeric model-performance threshold.",
        "promotion_claim": False,
    }
    if not blockers:
        df = g3.load_holdout(directory)
        metrics, repro = g3.run_twice_equivalent(g3.evaluate_scores, df)
        record["metrics"] = metrics
        record["reproducibility"] = repro
        if not repro["equivalent"]:
            blockers.append("reproducibility_mismatch")
        if metrics.get("periods_evaluated", 0) == 0:
            blockers.append("insufficient_holdout_data")
    record["blockers"] = blockers
    record["status"] = "blocked" if blockers else "complete"
    out.mkdir(parents=True, exist_ok=True)
    (out / "holdout-evaluation-record.json").write_text(
        json.dumps(record, indent=2, default=str) + "\n"
    )
    return record


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dec002", type=Path, default=DEC002)
    ap.add_argument("--dec003", type=Path, default=DEC003)
    ap.add_argument("--holdout-dir", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    rec = run(a.dec002, a.dec003, a.holdout_dir, a.out)
    print(f"status={rec['status']} blockers={rec['blockers']} promotion_claim=false")
    return 0 if rec["status"] == "complete" else 2


if __name__ == "__main__":
    sys.exit(main())
