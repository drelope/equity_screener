"""Build an external benchmark-return series for the G3 holdout window (DRAFT).

Reads a total-return index through the yfinance provider adapter and computes
the forward return over the same trading-day window as the holdout. It never
writes to the frozen holdout or the database, and it does not decide whether the
source is acceptable: benchmark-source acceptance and exposure matching remain
owner rulings (DEC-004 D8).
"""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import yfinance as yf


def forward_return(close: pd.Series, as_of: str, window_days: int) -> dict:
    series = close.dropna()
    eligible = series[series.index >= pd.Timestamp(as_of)]
    if eligible.empty:
        raise ValueError(f"no benchmark observation on or after {as_of}")
    start = eligible.index[0]
    position = series.index.get_loc(start)
    if position + window_days >= len(series):
        raise ValueError(
            f"benchmark history does not cover {window_days} trading days after {as_of}"
        )
    end = series.index[position + window_days]
    start_level = float(series.iloc[position])
    end_level = float(series.iloc[position + window_days])
    return {
        "as_of_date": pd.Timestamp(as_of).date().isoformat(),
        "benchmark_start_date": start.date().isoformat(),
        "benchmark_end_date": end.date().isoformat(),
        "benchmark_start_level": start_level,
        "benchmark_end_level": end_level,
        "benchmark_return": round(end_level / start_level - 1.0, 10),
    }


def fetch_close(symbol: str, as_of: str, window_days: int) -> pd.Series:
    start = (pd.Timestamp(as_of) - pd.Timedelta(days=7)).date().isoformat()
    end = (pd.Timestamp(as_of) + pd.Timedelta(days=int(window_days * 1.6) + 15)).date().isoformat()
    frame = yf.download(symbol, start=start, end=end, progress=False, auto_adjust=False)
    if frame.empty or "Close" not in frame:
        raise ValueError(f"no benchmark data for {symbol}")
    close = frame["Close"]
    if isinstance(close, pd.DataFrame):
        close = close.iloc[:, 0]
    return close


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--as-of", required=True)
    parser.add_argument("--window-days", type=int, required=True)
    parser.add_argument("--symbol", default="^SP500TR")
    parser.add_argument("--out", type=Path, required=True, help="benchmark CSV path")
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args(argv)

    close = fetch_close(args.symbol, args.as_of, args.window_days)
    row = forward_return(close, args.as_of, args.window_days)
    row.update(
        {
            "symbol": args.symbol,
            "source": "yfinance provider adapter (Yahoo Finance)",
            "fetched_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        }
    )
    args.out.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame([row]).to_csv(args.out, index=False)
    report = {
        "schema": "g3_benchmark_series_report/v1",
        "benchmark_csv": str(args.out),
        "row": row,
        "holdout_modified": False,
        "database_written": False,
        "promotion_claim": False,
        "owner_rulings_pending": [
            "accept the benchmark source as licensed/usable",
            "exposure-match disposition (inputs or amend DEC-004)",
        ],
    }
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(
        f"benchmark_return={row['benchmark_return']} {row['benchmark_start_date']}->{row['benchmark_end_date']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
