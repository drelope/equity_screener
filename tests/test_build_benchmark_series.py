import json

import pandas as pd
import pytest

from scripts import build_benchmark_series as bench


def price_series(days=600):
    index = pd.bdate_range("2025-01-01", periods=days)
    return pd.Series([100.0 + i for i in range(days)], index=index)


def test_forward_return_uses_same_trading_day_window():
    close = price_series()
    row = bench.forward_return(close, "2025-10-31", 252)
    position = close.index.get_loc(pd.Timestamp("2025-10-31"))
    assert row["benchmark_start_date"] == "2025-10-31"
    assert row["benchmark_end_date"] == close.index[position + 252].date().isoformat()
    expected = close.iloc[position + 252] / close.iloc[position] - 1.0
    assert row["benchmark_return"] == round(expected, 10)


def test_forward_return_requires_enough_history():
    with pytest.raises(ValueError, match="does not cover"):
        bench.forward_return(price_series(30), "2025-01-02", 252)


def test_forward_return_rejects_missing_start():
    with pytest.raises(ValueError, match="no benchmark observation"):
        bench.forward_return(price_series(), "2030-01-01", 252)


def test_main_writes_benchmark_csv_and_non_claim_report(tmp_path, monkeypatch):
    monkeypatch.setattr(bench, "fetch_close", lambda symbol, as_of, window_days: price_series())
    out = tmp_path / "bench.csv"
    report = tmp_path / "bench.json"
    assert (
        bench.main(
            [
                "--as-of",
                "2025-10-31",
                "--window-days",
                "252",
                "--out",
                str(out),
                "--report",
                str(report),
            ]
        )
        == 0
    )
    csv = pd.read_csv(out)
    assert csv.loc[0, "symbol"] == "^SP500TR"
    payload = json.loads(report.read_text())
    assert payload["holdout_modified"] is False
    assert payload["database_written"] is False
    assert payload["promotion_claim"] is False
    assert payload["row"]["benchmark_return"] == csv.loc[0, "benchmark_return"]
