"""G3 gross/net/benchmark evidence under DEC-004 (DRAFT, non-promotion).

Same fail-closed holdout gate as ``evaluate_rule_scoring_v1.py``. Methodology
choices DEC-004 leaves open (top-N, window length, Fed Funds level, leverage)
are required arguments with no defaults. Writes
``gross-return-analysis-v1.csv``, ``net-return-analysis-v1.csv``,
``exposure-match-report.json`` and ``cost-benchmark-evidence-record.json``.
Any NaN, missing benchmark, or blocked exposure match yields status
``blocked``/exit 2; this never claims DEC-004 closure or promotion.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.crispdm import g3_holdout as g3  # noqa: E402
from src.crispdm.portfolio import LONG_COUNT  # noqa: E402
from src.crispdm.run_manifest import get_git_state  # noqa: E402

VAL = ROOT / "docs/speckit-recovery/08-implementation-validation"
DEC002 = VAL / "dec-002-holdout-freeze-record-v1.0.0.json"
DEC004 = VAL / "dec-004-cost-benchmark-methodology-v1.0.0.json"


def run(a) -> dict:
    dec002 = json.loads(a.dec002.read_text())
    dec004 = json.loads(a.dec004.read_text())
    blockers: list[str] = []
    top_n_rule = None
    top_n = a.top_n
    if getattr(a, "top_n_rule", None):
        top_n_rule = g3.derive_top_n(LONG_COUNT)
        top_n = top_n_rule["top_n"]
    if dec004.get("status") != "approved":
        blockers.append("dec004_not_approved")
    directory = a.holdout_dir or (ROOT / dec002["holdout_dataset"]["storage_location"])
    integrity = g3.verify_holdout(dec002, directory)
    blockers += integrity["blockers"]
    record = {
        "schema": "g3_cost_benchmark_evidence/v1",
        "cost_model": {k: dec004["cost_model"][k] for k in ("id", "version")},
        "benchmark": {k: dec004["benchmark"][k] for k in ("id", "version")},
        "parameters": {
            "top_n": top_n,
            "top_n_rule": top_n_rule,
            "window_days": a.window_days,
            "fed_funds_rate": a.fed_funds_rate,
            "leverage": a.leverage,
            "turnover_assumption": "full_rebalance_each_period",
        },
        "dec004_file_sha256": g3.sha256_file(a.dec004),
        "integrity": integrity,
        "git": get_git_state(ROOT),
        "created_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "promotion_claim": False,
    }
    a.out.mkdir(parents=True, exist_ok=True)
    if not blockers:
        df = g3.load_holdout(directory)
        benchmark_csv = getattr(a, "benchmark_csv", None)
        if benchmark_csv:
            bench = pd.read_csv(benchmark_csv)
            missing = [c for c in ("as_of_date", "benchmark_return") if c not in bench.columns]
            if missing:
                blockers.append(f"benchmark_csv_missing_columns:{','.join(missing)}")
            else:
                df = df.drop(columns=["benchmark_return"], errors="ignore").merge(
                    bench[["as_of_date", "benchmark_return"]],
                    on="as_of_date",
                    how="left",
                    validate="many_to_one",
                )
                record["benchmark_input"] = {
                    "path": str(benchmark_csv),
                    "sha256": g3.sha256_file(benchmark_csv),
                }
        kw = dict(
            top_n=top_n,
            window_days=a.window_days,
            fed_funds_rate=a.fed_funds_rate,
            leverage=a.leverage,
        )
        econ = g3.build_economics(df, dec004, **kw)
        again = g3.build_economics(df, dec004, **kw)
        same = econ["table"].equals(again["table"])
        tbl = econ["table"]
        gross_cols = [
            c
            for c in ("as_of_date", "n_selected", "portfolio_gross", "benchmark_gross")
            if c in tbl
        ]
        tbl[gross_cols].to_csv(a.out / "gross-return-analysis-v1.csv", index=False)
        tbl.to_csv(a.out / "net-return-analysis-v1.csv", index=False)
        exposure = g3.exposure_match_report(df)
        exposure_policy = dec004.get("benchmark", {}).get("exposure_match", {})
        automated = exposure_policy.get("exposure_match_requirement", True) is True
        exposure["automated_matching"] = automated
        if not automated:
            exposure["status"] = "manual_monthly_report_required"
            exposure["manual_report_policy"] = exposure_policy.get("validation_method")
        (a.out / "exposure-match-report.json").write_text(json.dumps(exposure, indent=2) + "\n")
        record["summary"] = econ["summary"]
        record["exposure_match"] = exposure
        record["reproducibility"] = {"equivalent": same}
        if not same:
            blockers.append("reproducibility_mismatch")
        if econ["summary"]["benchmark_status"] != "computed":
            blockers.append("benchmark_not_computed")
        if automated:
            blockers.append("exposure_match_blocked")
    record["blockers"] = blockers
    record["status"] = "blocked" if blockers else "complete"
    (a.out / "cost-benchmark-evidence-record.json").write_text(
        json.dumps(record, indent=2, default=str) + "\n"
    )
    return record


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dec002", type=Path, default=DEC002)
    ap.add_argument("--dec004", type=Path, default=DEC004)
    ap.add_argument("--holdout-dir", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    top = ap.add_mutually_exclusive_group(required=True)
    top.add_argument("--top-n", type=int)
    top.add_argument("--top-n-rule", choices=[g3.TOP_N_RULE_ID])
    ap.add_argument("--benchmark-csv", type=Path)
    ap.add_argument("--window-days", type=int, required=True)
    ap.add_argument("--fed-funds-rate", type=float, required=True, help="decimal, e.g. 0.0533")
    ap.add_argument("--leverage", type=float, required=True, help="0.0 = unlevered long-only")
    a = ap.parse_args()
    rec = run(a)
    print(f"status={rec['status']} blockers={rec['blockers']} promotion_claim=false")
    return 0 if rec["status"] == "complete" else 2


if __name__ == "__main__":
    sys.exit(main())
