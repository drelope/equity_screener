import json

from scripts import fetch_g3_methodology_inputs as inputs


def test_parse_fred_csv_returns_latest_valid_observation():
    text = "observation_date,DFF\n2026-12-01,3.88\n2026-12-02,.\n2026-12-03,3.89\n"
    result = inputs.parse_fred_csv(text, "DFF")
    assert result == {"series": "DFF", "observation_date": "2026-12-03", "value": 3.89}


def test_parse_fred_csv_rejects_bad_header():
    try:
        inputs.parse_fred_csv("bad,header\n1,2\n", "DFF")
    except ValueError as exc:
        assert "unexpected FRED CSV header" in str(exc)
    else:
        raise AssertionError("expected ValueError")


def test_run_keeps_policy_choices_owner_gated(monkeypatch):
    monkeypatch.setattr(
        inputs,
        "fetch_series",
        lambda series: {
            "series": series,
            "observation_date": "2026-12-03",
            "value": 3.89 if series == "DFF" else 7405.98,
            "source": "test",
        },
    )
    report = inputs.run()
    assert report["fed_funds"]["fed_funds_rate_decimal"] == 0.0389
    assert report["leverage"]["observed"] is None
    assert report["leverage"]["owner_ruling_required"] is True
    assert report["benchmark"]["is_total_return"] is False
    assert report["promotion_claim"] is False
    assert "leverage" in report["still_owner_gated"]


def test_main_writes_factual_report(tmp_path, monkeypatch):
    monkeypatch.setattr(
        inputs,
        "fetch_series",
        lambda series: {
            "series": series,
            "observation_date": "2026-12-03",
            "value": 3.89,
            "source": "test",
        },
    )
    out = tmp_path / "report.json"
    assert inputs.main(["--out", str(out)]) == 0
    written = json.loads(out.read_text(encoding="utf-8"))
    assert written["promotion_claim"] is False
    assert written["leverage"]["observed"] is None
