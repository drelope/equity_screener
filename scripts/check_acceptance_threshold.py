"""Evaluate the owner-approved DEC-003 C1 numeric threshold (fail-closed).

Reads the versioned rule and the recorded holdout/cost evidence; a missing
metric yields ``not_determinable`` and any failed condition yields ``fail``.
Never edits DEC records and never claims promotion.
"""

from __future__ import annotations

import argparse
import json
import math
import operator
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
VAL = ROOT / "docs/speckit-recovery/08-implementation-validation"
DEFAULT_RULE = VAL / "dec-003-c1-threshold-v1.1.0.json"
DEFAULT_EVALUATION = VAL / "g3-execution-evidence/holdout-evaluation/holdout-evaluation-record.json"
DEFAULT_COST = VAL / "g3-execution-evidence/holdout-evaluation/cost-benchmark-evidence-record.json"

OPERATORS = {
    ">": operator.gt,
    ">=": operator.ge,
    "<": operator.lt,
    "<=": operator.le,
    "==": operator.eq,
}


def metric_values(evaluation: dict, cost: dict) -> dict[str, Any]:
    return {
        "mean_rank_ic": evaluation.get("metrics", {}).get("mean_rank_ic"),
        "rows_evaluated": evaluation.get("metrics", {}).get("rows_evaluated"),
        "net_return_spread": cost.get("summary", {}).get("return_spread_net_mean"),
    }


def rank_ic_interval(value: float, rows: int | None) -> dict | None:
    """Descriptive 95% CI via Fisher z; assumes independent cross-sectional rows."""
    if rows is None or rows < 4 or not -1.0 < value < 1.0:
        return None
    z = math.atanh(value)
    half = 1.959963984540054 / math.sqrt(rows - 3)
    return {
        "low": round(math.tanh(z - half), 10),
        "high": round(math.tanh(z + half), 10),
        "method": "Fisher z, SE=1/sqrt(n-3)",
        "assumption": "independent cross-sectional rows; ignores serial correlation and multiple testing",
    }


def evaluate_rule(rule: dict, values: dict[str, Any]) -> dict:
    checks = []
    for condition in rule.get("rule", {}).get("conditions", []):
        metric = condition["metric"]
        observed = values.get(metric)
        op = OPERATORS.get(condition["operator"])
        if op is None:
            raise ValueError(f"unsupported operator: {condition['operator']}")
        if observed is None:
            passed = None
            detail = "metric_missing"
        else:
            passed = bool(op(observed, condition["value"]))
            detail = "pass" if passed else "fail"
        checks.append(
            {
                "metric": metric,
                "observed": observed,
                "operator": condition["operator"],
                "required": condition["value"],
                "result": detail,
            }
        )
    if any(check["result"] == "fail" for check in checks):
        verdict = "fail"
    elif any(check["result"] == "metric_missing" for check in checks):
        verdict = "not_determinable"
    else:
        verdict = "pass"
    ic = values.get("mean_rank_ic")
    interval = rank_ic_interval(ic, values.get("rows_evaluated")) if ic is not None else None
    return {
        "schema": "dec003_threshold_result/v1",
        "rule_id": rule.get("rule", {}).get("rule_id"),
        "policy_id": rule.get("policy_id"),
        "policy_version": rule.get("policy_version"),
        "owner_selection_label": rule.get("owner_selection_label"),
        "checks": checks,
        "mean_rank_ic_ci95": interval,
        "verdict": verdict,
        "acceptance_claimed": False,
        "promotion_claim": False,
        "note": "Minimum numeric gate only; one holdout period with no confidence interval.",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rule", type=Path, default=DEFAULT_RULE)
    parser.add_argument("--evaluation", type=Path, default=DEFAULT_EVALUATION)
    parser.add_argument("--cost", type=Path, default=DEFAULT_COST)
    parser.add_argument("--json-out", type=Path)
    args = parser.parse_args(argv)

    rule = json.loads(args.rule.read_text(encoding="utf-8"))
    evaluation = json.loads(args.evaluation.read_text(encoding="utf-8"))
    cost = json.loads(args.cost.read_text(encoding="utf-8"))
    result = evaluate_rule(rule, metric_values(evaluation, cost))
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(
            json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
    print(f"verdict={result['verdict']} promotion_claim=false")
    return 0 if result["verdict"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
