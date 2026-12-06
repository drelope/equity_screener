import json

import pytest

from scripts import check_acceptance_threshold as threshold

RULE = {
    "policy_id": "AP-P0-001",
    "policy_version": "1.1.0",
    "owner_selection_label": "IC>0 and spread>0",
    "rule": {
        "rule_id": "C1-IC-NET-SPREAD-V1",
        "conditions": [
            {"metric": "mean_rank_ic", "operator": ">", "value": 0.0},
            {"metric": "net_return_spread", "operator": ">", "value": 0.0},
        ],
    },
}


def test_evaluate_rule_passes_when_all_conditions_hold():
    result = threshold.evaluate_rule(RULE, {"mean_rank_ic": 0.01, "net_return_spread": 0.02})
    assert result["verdict"] == "pass"
    assert result["acceptance_claimed"] is False
    assert result["promotion_claim"] is False


def test_evaluate_rule_fails_on_negative_ic():
    result = threshold.evaluate_rule(RULE, {"mean_rank_ic": -0.128, "net_return_spread": 0.005})
    assert result["verdict"] == "fail"
    assert result["checks"][0]["result"] == "fail"
    assert result["checks"][1]["result"] == "pass"


def test_rank_ic_interval_is_negative_for_negative_ic():
    interval = threshold.rank_ic_interval(-0.128, 2618)
    assert interval["low"] < -0.128 < interval["high"] < 0
    assert "Fisher z" in interval["method"]


def test_rank_ic_interval_requires_rows():
    assert threshold.rank_ic_interval(0.1, None) is None


def test_evaluate_rule_missing_metric_is_not_determinable():
    result = threshold.evaluate_rule(RULE, {"mean_rank_ic": 0.01})
    assert result["verdict"] == "not_determinable"
    assert result["checks"][1]["result"] == "metric_missing"


def test_evaluate_rule_rejects_unknown_operator():
    rule = {"rule": {"conditions": [{"metric": "x", "operator": "~", "value": 0}]}}
    with pytest.raises(ValueError, match="unsupported operator"):
        threshold.evaluate_rule(rule, {"x": 1})


def test_main_writes_result_and_returns_one_on_fail(tmp_path):
    rule = tmp_path / "rule.json"
    evaluation = tmp_path / "eval.json"
    cost = tmp_path / "cost.json"
    out = tmp_path / "result.json"
    rule.write_text(json.dumps(RULE))
    evaluation.write_text(json.dumps({"metrics": {"mean_rank_ic": -0.1}}))
    cost.write_text(json.dumps({"summary": {"return_spread_net_mean": 0.01}}))
    code = threshold.main(
        [
            "--rule",
            str(rule),
            "--evaluation",
            str(evaluation),
            "--cost",
            str(cost),
            "--json-out",
            str(out),
        ]
    )
    assert code == 1
    assert json.loads(out.read_text())["verdict"] == "fail"
