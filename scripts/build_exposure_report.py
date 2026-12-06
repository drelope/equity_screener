"""Build the manual monthly exposure report for the G3 holdout (DRAFT).

Sector exposure is computed from the frozen holdout's top book against SPY's
sector weights (an SPX proxy from the yfinance provider adapter). Market-cap and
factor benchmark exposures are reported as blocked rather than approximated.
No database writes, no holdout changes, and no promotion claim.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import yfinance as yf
from sqlalchemy import create_engine, text

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.crispdm import g3_holdout as g3  # noqa: E402
from src.crispdm.portfolio import LONG_COUNT  # noqa: E402

DEC002 = (
    ROOT / "docs/speckit-recovery/08-implementation-validation/dec-002-holdout-freeze-record-v1.0.0.json"
)
SECTOR_ALIASES = {
    "financial services": "financial_services",
    "communication services": "communication_services",
    "consumer cyclical": "consumer_cyclical",
    "consumer defensive": "consumer_defensive",
    "basic materials": "basic_materials",
    "real estate": "realestate",
}


def normalize_sector(value: str) -> str:
    text = str(value).strip().lower()
    return SECTOR_ALIASES.get(text, text.replace(" ", "_"))


def database_url() -> str:
    url = os.environ.get("DATABASE_URL")
    if url:
        return url
    for line in (ROOT / ".env").read_text(encoding="utf-8").splitlines():
        if line.startswith("DATABASE_URL="):
            return line.split("=", 1)[1].strip()
    raise SystemExit("DATABASE_URL is not set")


def portfolio_metadata(security_ids: list[str]) -> dict[str, dict]:
    engine = create_engine(database_url())
    with engine.connect() as connection:
        rows = connection.execute(
            text(
                """
                SELECT security_id::text, ticker, sector
                FROM clean.ticker_profile
                WHERE active
                  AND (security_id = any(:ids) OR source_security_ids && :ids)
                """
            ),
            {"ids": security_ids},
        ).fetchall()
    return {row[0]: {"ticker": row[1], "sector": row[2]} for row in rows}


def benchmark_sector_weights() -> dict[str, float]:
    funds = yf.Ticker("SPY").funds_data
    weights = funds.sector_weightings
    return {normalize_sector(key): float(value) for key, value in weights.items()}


def compare_sectors(
    portfolio: dict[str, float], benchmark: dict[str, float], tolerance_rel_pct: float
) -> list[dict]:
    rows = []
    for sector in sorted(set(portfolio) | set(benchmark)):
        p = float(portfolio.get(sector, 0.0))
        b = float(benchmark.get(sector, 0.0))
        if b == 0.0:
            relative_pct = None
            breach = p > 0.0
        else:
            relative_pct = round((p - b) / b * 100.0, 4)
            breach = abs(relative_pct) > tolerance_rel_pct
        rows.append(
            {
                "sector": sector,
                "portfolio_weight": round(p, 6),
                "benchmark_weight": round(b, 6),
                "relative_diff_pct": relative_pct,
                "tolerance_rel_pct": tolerance_rel_pct,
                "breach": breach,
            }
        )
    return rows


def market_cap_block(tickers: list[str]) -> dict:
    values = {}
    for ticker in tickers:
        try:
            info = yf.Ticker(ticker).info
            value = info.get("marketCap")
            if value:
                values[ticker] = int(value)
        except Exception as exc:  # noqa: BLE001
            values[ticker] = f"error:{type(exc).__name__}"
    numeric = [v for v in values.values() if isinstance(v, int)]
    return {
        "portfolio_equal_weight_mean": int(sum(numeric) / len(numeric)) if numeric else None,
        "per_ticker": values,
        "benchmark": "blocked_missing_spx_constituent_market_caps",
        "status": "partial" if numeric else "blocked_missing_inputs",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--skip-market-cap", action="store_true")
    args = parser.parse_args(argv)

    dec002 = json.loads(DEC002.read_text())
    holdout_dir = ROOT / dec002["holdout_dataset"]["storage_location"]
    frame = g3.load_holdout(holdout_dir)
    rule = g3.derive_top_n(LONG_COUNT)
    selected = frame.sort_values(
        ["composite_score", "security_id"], ascending=[False, True]
    ).head(rule["top_n"])
    ids = selected["security_id"].tolist()
    metadata = portfolio_metadata(ids)
    sectors = pd.Series(
        [normalize_sector(metadata.get(sid, {}).get("sector", "UNCLASSIFIED")) for sid in ids]
    ).value_counts(normalize=True)
    portfolio = {k: round(float(v), 6) for k, v in sectors.items()}
    benchmark = benchmark_sector_weights()
    tolerance = 5.0
    sector_rows = compare_sectors(portfolio, benchmark, tolerance)
    tickers = [metadata.get(sid, {}).get("ticker") for sid in ids]
    tickers = [t for t in tickers if t]
    report = {
        "schema": "manual_exposure_report/v1",
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "as_of_date": str(selected["as_of_date"].iloc[0]),
        "holdout_id": dec002["holdout_dataset"]["id"],
        "holdout_snapshot_hash": dec002["holdout_dataset"]["snapshot_hash"],
        "top_n_rule": rule,
        "selected_count": int(len(selected)),
        "sector_exposure": {
            "status": "computed",
            "portfolio_source": "clean.ticker_profile.sector",
            "benchmark_source": "SPY sector weights via yfinance funds_data (SPX proxy)",
            "tolerance_rel_pct": tolerance,
            "rows": sector_rows,
            "breach_count": sum(1 for row in sector_rows if row["breach"]),
        },
        "market_cap_exposure": (
            {"status": "skipped_by_flag"}
            if args.skip_market_cap
            else market_cap_block(tickers)
        ),
        "factor_exposures": {
            "status": "blocked_missing_inputs",
            "portfolio_proxies_available": [
                "price_to_book",
                "earnings_yield",
                "momentum_252d",
                "momentum_63d",
                "gross_margin",
                "fcf_margin",
                "data_quality_score",
            ],
            "benchmark": "blocked_missing_spx_factor_exposures",
        },
        "promotion_claim": False,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(
        f"sector_breaches={report['sector_exposure']['breach_count']} "
        f"market_cap={report['market_cap_exposure']['status']} promotion_claim=false"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
