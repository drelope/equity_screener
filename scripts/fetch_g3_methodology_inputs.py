"""Fetch fetchable DEC-004 methodology inputs with provenance (DRAFT).

Uses the OpenBB FRED provider when a key is configured and falls back to the
public FRED CSV endpoint for the same series otherwise. It does not decide
methodology: leverage is a policy choice, and FRED's SP500 series is a price
index rather than the total-return benchmark DEC-004 describes. Writes no
database changes and claims no promotion.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.crispdm import openbb_client as openbb  # noqa: E402

FRED_CSV = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}"


def parse_fred_csv(text: str, series: str) -> dict[str, Any]:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines or not lines[0].startswith("observation_date"):
        raise ValueError(f"unexpected FRED CSV header for {series}")
    for line in reversed(lines[1:]):
        date, _, value = line.partition(",")
        if value and value not in (".", "NA"):
            return {"series": series, "observation_date": date, "value": float(value)}
    raise ValueError(f"no observations for {series}")


def fetch_series(series: str) -> dict[str, Any]:
    source = "FRED public CSV"
    if openbb._has_fred_key():
        frame = openbb.macro_fred([series])
        if not frame.empty:
            column = frame.columns[-1]
            clean = frame.dropna(subset=[column])
            if not clean.empty:
                last = clean.iloc[-1]
                return {
                    "series": series,
                    "observation_date": str(clean.index[-1])[:10],
                    "value": float(last[column]),
                    "source": "OpenBB FRED provider",
                }
    url = FRED_CSV.format(series=series)
    if not url.startswith("https://fred.stlouisfed.org/graph/fredgraph.csv?id="):
        raise ValueError("unexpected FRED URL")
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    text = response.text
    result = parse_fred_csv(text, series)
    result["source"] = source
    result["url"] = FRED_CSV.format(series=series)
    return result


def run() -> dict[str, Any]:
    dff = fetch_series("DFF")
    spx = fetch_series("SP500")
    return {
        "schema": "g3_methodology_inputs/v1",
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "fed_funds": {
            "series": "DFF",
            "observation_date": dff["observation_date"],
            "value_percent": dff["value"],
            "fed_funds_rate_decimal": round(dff["value"] / 100.0, 6),
            "source": dff["source"],
            "url": dff.get("url"),
        },
        "benchmark": {
            "series": "SP500",
            "observation_date": spx["observation_date"],
            "value_index": spx["value"],
            "source": spx["source"],
            "url": spx.get("url"),
            "is_total_return": False,
            "owner_ruling_required": "accept price-index benchmark or supply licensed SPX total-return series",
        },
        "leverage": {
            "observed": None,
            "reason": "leverage is a portfolio policy choice, not market data",
            "proposed_from_gap_register": 0.0,
            "owner_ruling_required": True,
        },
        "still_owner_gated": [
            "top_n",
            "window_days",
            "fed_funds_rate_adoption",
            "leverage",
            "benchmark_total_return",
        ],
        "promotion_claim": False,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    report = run()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(
        "dff={date}:{value}% benchmark={series}:{bdate} leverage=pending "
        "promotion_claim=false".format(
            date=report["fed_funds"]["observation_date"],
            value=report["fed_funds"]["value_percent"],
            series=report["benchmark"]["series"],
            bdate=report["benchmark"]["observation_date"],
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
