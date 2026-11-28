"""Deterministic local/CI warehouse fixture data for the Streamlit UI suite."""

from __future__ import annotations

import csv
import json
import math
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from uuid import NAMESPACE_URL, uuid5

from sqlalchemy import text
from sqlalchemy.engine import Engine

AS_OF_DATE = date(2026, 11, 1)
FORMED_DATE = date(2026, 10, 1)
STALE_FEATURE_DATE = AS_OF_DATE - timedelta(days=5)
PAST_DIVIDEND_DATE = date(2026, 10, 31)
TS = datetime(2026, 11, 2, 12, 0, tzinfo=timezone.utc)
AAPL_CIK = "0000320193"
KO_CIK = "0000021344"
MS_CIK = "0000066740"
ABR_CIK = "0001253986"
SECONLY_CIK = "9000000997"
NODIV_CIK = "9000000998"
LONG_NAMES = {
    "KO-PA": (
        "The Coca-Cola Company 7.500% Series A Cumulative Perpetual Preferred Stock, "
        "represented by depositary shares each representing a 1/1000th interest in a share"
    ),
}


def _uid(ticker: str, cik: str, security_type: str, dividend: bool) -> str:
    return str(
        uuid5(
            NAMESPACE_URL,
            f"dividend-equity:{ticker.upper()}:{cik}:{security_type}:{dividend}",
        )
    )


def _close_price(security_index: int, day_index: int) -> float:
    base = 50.0 + security_index * 2.5
    factor = 1.0 + 0.0015 * day_index + 0.004 * math.sin((day_index + security_index) / 4.0)
    return round(base * factor, 2)


def seed_missing_ci_artifacts() -> bool:
    root = Path(__file__).resolve().parents[1]
    checkpoint_path = root / "data" / "walk_forward_checkpoint.json"
    if not checkpoint_path.exists():
        checkpoint_path.parent.mkdir(parents=True, exist_ok=True)
        checkpoint_path.write_text(
            json.dumps(
                {
                    "run_id": "fixture-ci-checkpoint",
                    "scope": "test_fixture",
                    "model_version": "logistic_regression_walk_forward_v3",
                    "feature_version": "features_v5",
                    "data_version": "sec_xbrl_v3",
                    "gate_passed": False,
                    "readiness": "no_go",
                },
                indent=2,
            ),
            encoding="utf-8",
        )

    backtest_dir = root / "artifacts" / "backtests"
    metrics_paths = sorted(backtest_dir.glob("metrics_*.json"), reverse=True)
    complete_run_exists = any(
        (path.with_name(f"daily_{path.stem.removeprefix('metrics_')}.csv").exists())
        and (path.with_name(f"periods_{path.stem.removeprefix('metrics_')}.csv").exists())
        for path in metrics_paths
    )
    if complete_run_exists:
        return True

    backtest_dir.mkdir(parents=True, exist_ok=True)
    stamp = "fixture_ci_20261102_000000"
    metrics_path = backtest_dir / f"metrics_{stamp}.json"
    daily_path = backtest_dir / f"daily_{stamp}.csv"
    periods_path = backtest_dir / f"periods_{stamp}.csv"
    metrics_path.write_text(
        json.dumps(
            {
                "annual_return": 0.1,
                "annual_volatility": 0.2,
                "average_one_way_turnover_annual": 0.5,
                "calmar": 0.5,
                "cash_periods": 0,
                "cumulative_return": 0.01,
                "held_periods": 1,
                "hit_rate": 0.5,
                "information_ratio": 0.5,
                "max_drawdown": -0.01,
                "observations": 2,
                "omega": 1.0,
                "periods": 1,
                "periods_beating_benchmark": 0.5,
                "price_filter": "fixture",
                "rejected_prints": 0,
                "risk_free_applied": True,
                "sharpe": 0.5,
                "sortino": 0.5,
                "splits_adjusted": 0,
                "unreliable_securities_excluded": 0,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    with daily_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["observation_date", "return", "benchmark", "nav", "drawdown"])
        writer.writerow(["2026-09-30", 0.001, 0.0005, 100_100_000.0, 0.0])
        writer.writerow(["2026-10-01", -0.002, 0.0002, 99_900_000.0, -0.002])
    with periods_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            [
                "formation",
                "end",
                "status",
                "period_return",
                "benchmark_return",
                "turnover",
                "long_names",
                "short_names",
                "gross",
                "net",
                "missing_days",
            ]
        )
        writer.writerow(
            [
                "2026-09-30",
                "2026-10-31",
                "held",
                -0.001,
                0.0007,
                0.25,
                15,
                8,
                1.5,
                0.5,
                0,
            ]
        )
    return True


def _security(
    ticker: str,
    cik: str,
    name: str,
    security_type: str,
    dividend: bool,
    issuer_id: int | None = None,
    coupon_rate: float | None = None,
) -> dict:
    return {
        "ticker": ticker,
        "cik": cik,
        "security_id": _uid(ticker, cik, security_type, dividend),
        "issuer_id": issuer_id,
        "security_name": LONG_NAMES.get(ticker, name),
        "security_type": security_type,
        "coupon_rate": coupon_rate,
        "dividend": dividend,
        "dividend_last_paid": None,
        "sec_data_status": "available",
        "currency": "USD",
        "active": True,
        "historical": False,
    }


def seed_empty_ui_warehouse(engine: Engine) -> bool:
    if engine.url.host not in {"localhost", "127.0.0.1", "::1"}:
        return False

    issuer_rows = [
        {"issuer_id": 1, "cik": AAPL_CIK, "issuer_name": "Apple Inc."},
        {"issuer_id": 2, "cik": KO_CIK, "issuer_name": "The Coca-Cola Company"},
        {"issuer_id": 3, "cik": MS_CIK, "issuer_name": "Microsoft Corporation"},
        {"issuer_id": 4, "cik": SECONLY_CIK, "issuer_name": "SEC Only Issuer"},
        {"issuer_id": 5, "cik": NODIV_CIK, "issuer_name": "Non Dividend Issuer"},
        {
            "issuer_id": 6,
            "cik": ABR_CIK,
            "issuer_name": "Arbor Realty Trust, Inc.",
        },
    ]

    scored_names = [f"UI{i:03d}" for i in range(1, 25)]
    securities = [
        _security("AAPL", AAPL_CIK, "Apple Inc. Common Stock", "common_stock", True, 1),
        _security("KO", KO_CIK, "The Coca-Cola Company Common Stock", "common_stock", True, 2),
        _security(
            "KO-PA",
            KO_CIK,
            "The Coca-Cola Company Preferred Series A",
            "preferred stock",
            True,
            2,
            7.5,
        ),
        _security(
            "MS-PB",
            MS_CIK,
            "Microsoft Corporation Preferred Series B",
            "preferred stock",
            True,
            3,
            6.0,
        ),
        _security(
            "SECONLY",
            SECONLY_CIK,
            "SEC XBRL Factor Filing Common Stock",
            "common_stock",
            True,
            4,
        ),
        _security("NODIV", NODIV_CIK, "No Dividend Common Stock", "common_stock", False, 5),
        _security(
            "ABR",
            ABR_CIK,
            "Arbor Realty Trust, Inc. Common Stock",
            "common_stock",
            True,
            6,
        ),
        _security(
            "ABR-A",
            ABR_CIK,
            "Arbor Realty Trust, Inc. 6.00% Series A Preferred Stock",
            "preferred stock",
            True,
            6,
            6.0,
        ),
        _security(
            "ABR-B",
            ABR_CIK,
            "Arbor Realty Trust, Inc. 6.25% Series B Preferred Stock",
            "preferred stock",
            True,
            6,
            6.25,
        ),
        _security(
            "ABR-C",
            ABR_CIK,
            "Arbor Realty Trust, Inc. 6.50% Series C Preferred Stock",
            "preferred stock",
            True,
            6,
            6.5,
        ),
    ]
    securities.extend(
        _security(
            ticker,
            f"{9000000000 + i:010d}",
            f"Synthetic Common Issuer {i:03d}",
            "common_stock",
            True,
        )
        for i, ticker in enumerate(scored_names, start=1)
    )
    securities.extend(
        _security(
            f"FILL{i:03d}",
            f"{9000001000 + i:010d}",
            f"Synthetic Filler Common Stock {i:03d}",
            "common_stock",
            True,
        )
        for i in range(1, 471)
    )
    by_ticker = {row["ticker"]: row for row in securities}
    by_ticker["AAPL"]["dividend_last_paid"] = PAST_DIVIDEND_DATE

    with engine.begin() as conn:
        existing = conn.execute(text("SELECT count(*) FROM reference.securities")).scalar()
        if existing:
            return False

        conn.execute(
            text(
                "INSERT INTO raw.company_ticker (ticker, cik, title, raw_payload, retrieved_at) "
                "VALUES (:ticker, :cik, :title, CAST(:raw_payload AS jsonb), :retrieved_at)"
                " ON CONFLICT (ticker) DO NOTHING"
            ),
            [
                {
                    "ticker": row["ticker"],
                    "cik": row["cik"],
                    "title": row["security_name"],
                    "raw_payload": json.dumps(
                        {
                            "ticker": row["ticker"],
                            "cik": row["cik"],
                            "title": row["security_name"],
                        }
                    ),
                    "retrieved_at": TS,
                }
                for row in securities
            ],
        )
        conn.execute(
            text(
                "INSERT INTO reference.issuers (issuer_id, cik, issuer_name) "
                "VALUES (:issuer_id, :cik, :issuer_name) "
                "ON CONFLICT (cik) DO NOTHING"
            ),
            issuer_rows,
        )
        conn.execute(
            text(
                "SELECT setval(pg_get_serial_sequence('reference.issuers', 'issuer_id'), "
                "(SELECT max(issuer_id) FROM reference.issuers))"
            )
        )
        conn.execute(
            text(
                "INSERT INTO reference.securities ("
                " ticker, cik, security_id, issuer_id, security_name, security_type,"
                " coupon_rate, dividend, dividend_last_paid, sec_data_status, currency,"
                " active, historical"
                ") VALUES ("
                " :ticker, :cik, CAST(:security_id AS uuid), :issuer_id, :security_name,"
                " :security_type, :coupon_rate, :dividend, :dividend_last_paid,"
                " :sec_data_status, :currency, :active, :historical"
                ") ON CONFLICT (security_id) DO NOTHING"
            ),
            securities,
        )
        conn.execute(
            text(
                "INSERT INTO audit.quarantined_values ("
                " table_schema, table_name, column_name, row_key, cik, ticker,"
                " observed_value, reason, rule, detected_at, resolved_at, resolution_note"
                ") VALUES ("
                " :table_schema, :table_name, :column_name, :row_key, :cik, :ticker,"
                " :observed_value, :reason, :rule, :detected_at, :resolved_at, :resolution_note"
                ") ON CONFLICT (table_schema, table_name, column_name, row_key, observed_value)"
                " DO NOTHING"
            ),
            [
                {
                    "table_schema": "reference",
                    "table_name": "securities",
                    "column_name": "dividend_last_paid",
                    "row_key": by_ticker["AAPL"]["security_id"],
                    "cik": AAPL_CIK,
                    "ticker": "AAPL",
                    "observed_value": PAST_DIVIDEND_DATE.isoformat(),
                    "reason": (
                        "fixture preserves a historically quarantined dividend date "
                        "after resolution so the audit trail remains queryable"
                    ),
                    "rule": "dividend_last_paid > now()::date",
                    "detected_at": TS,
                    "resolved_at": TS,
                    "resolution_note": "fixture date set to a settled payment date",
                }
            ],
        )

        dates = [AS_OF_DATE - timedelta(days=offset) for offset in range(31, -1, -1)]
        market_rows = []
        for security_index, ticker in enumerate(["AAPL", *scored_names]):
            sid = by_ticker[ticker]["security_id"]
            for day_index, observation_date in enumerate(dates):
                close = _close_price(security_index, day_index)
                market_rows.append(
                    {
                        "security_id": sid,
                        "observation_date": observation_date,
                        "open": close,
                        "high": round(close * 1.002, 2),
                        "low": round(close * 0.998, 2),
                        "close": close,
                        "adjusted_close": close,
                        "volume": 1_000_000 + security_index * 1_000 + day_index,
                        "provider": "TEST",
                        "retrieved_at": TS,
                    }
                )
        conn.execute(
            text(
                "INSERT INTO raw.market_data ("
                " security_id, observation_date, open, high, low, close, adjusted_close,"
                " volume, provider, retrieved_at"
                ") VALUES ("
                " CAST(:security_id AS uuid), :observation_date, :open, :high, :low,"
                " :close, :adjusted_close, :volume, :provider, :retrieved_at"
                ") ON CONFLICT DO NOTHING"
            ),
            market_rows,
        )

        dividend_rows = [
            {
                "security_id": by_ticker["AAPL"]["security_id"],
                "ex_dividend_date": date(2026, 10, 15),
                "declaration_date": date(2026, 10, 2),
                "record_date": date(2026, 10, 17),
                "payment_date": date(2026, 10, 31),
                "amount": 0.25,
                "adjusted_amount": 0.25,
                "frequency": "Quarterly",
                "currency": "USD",
                "provider": "OPENBB",
                "feed": "fmp",
                "concept": None,
                "retrieved_at": TS,
            },
            {
                "security_id": by_ticker["AAPL"]["security_id"],
                "ex_dividend_date": date(2026, 9, 30),
                "declaration_date": None,
                "record_date": None,
                "payment_date": None,
                "amount": 0.25,
                "adjusted_amount": 0.25,
                "frequency": "Quarterly",
                "currency": "USD",
                "provider": "SEC_XBRL",
                "feed": "sec",
                "concept": "CommonStockDividendsPerShareDeclared",
                "retrieved_at": TS,
            },
            {
                "security_id": by_ticker["KO-PA"]["security_id"],
                "ex_dividend_date": date(2026, 10, 20),
                "declaration_date": date(2026, 10, 1),
                "record_date": date(2026, 10, 30),
                "payment_date": date(2026, 11, 2),
                "amount": 3.42,
                "adjusted_amount": 3.42,
                "frequency": "Quarterly",
                "currency": "USD",
                "provider": "OPENBB",
                "feed": "yfinance",
                "concept": None,
                "retrieved_at": TS,
            },
            {
                "security_id": by_ticker["SECONLY"]["security_id"],
                "ex_dividend_date": date(2026, 9, 30),
                "declaration_date": None,
                "record_date": None,
                "payment_date": None,
                "amount": 0.3,
                "adjusted_amount": 0.3,
                "frequency": "Quarterly",
                "currency": "USD",
                "provider": "SEC_XBRL",
                "feed": "sec",
                "concept": "CommonStockDividendsPerShareDeclared",
                "retrieved_at": TS,
            },
        ]
        conn.execute(
            text(
                "INSERT INTO raw.dividend_data ("
                " security_id, ex_dividend_date, declaration_date, record_date, payment_date,"
                " amount, adjusted_amount, frequency, currency, provider, feed, concept,"
                " retrieved_at"
                ") VALUES ("
                " CAST(:security_id AS uuid), :ex_dividend_date, :declaration_date,"
                " :record_date, :payment_date, :amount, :adjusted_amount, :frequency,"
                " :currency, :provider, :feed, :concept, :retrieved_at"
                ") ON CONFLICT DO NOTHING"
            ),
            dividend_rows,
        )

        feature_tickers = ["AAPL", *scored_names, "KO-PA", "MS-PB"]
        feature_rows = []
        score_rows = []
        for rank, ticker in enumerate(feature_tickers):
            sid = by_ticker[ticker]["security_id"]
            is_preferred = by_ticker[ticker]["security_type"] == "preferred stock"
            dividend_yield = (
                0.0684
                if ticker == "KO-PA"
                else 0.052
                if ticker == "MS-PB"
                else 0.035 - rank * 0.0004
            )
            if ticker == "AAPL":
                dividend_yield = 0.025
            current_price = (
                round(3.42 / 0.0684, 2)
                if ticker == "KO-PA"
                else 48.0
                if ticker == "MS-PB"
                else _close_price(rank, len(dates) - 1)
            )
            feature_rows.append(
                {
                    "security_id": sid,
                    "as_of_date": AS_OF_DATE,
                    "current_price": current_price,
                    "annualized_dividend": round(current_price * dividend_yield, 4),
                    "dividend_yield": dividend_yield,
                    "dividend_growth": 0.02,
                    "earnings_payout": 0.35,
                    "fcf_payout": 0.4,
                    "dividend_coverage": 2.8,
                    "debt_to_ebitda": 1.4,
                    "interest_coverage": 5.2,
                    "volatility_252d": 0.18,
                    "momentum_252d": 0.08,
                    "momentum_63d": 0.03,
                    "data_quality_score": 0.95,
                    "target_sustainable_dividend": 1,
                    "gross_margin": None if is_preferred else 0.42 - rank * 0.002,
                    "operating_margin": None if is_preferred else 0.26 - rank * 0.002,
                    "net_margin": None if is_preferred else 0.2 - rank * 0.002,
                    "fcf_margin": None if is_preferred else 0.16 - rank * 0.002,
                    "ocf_margin": None if is_preferred else 0.22 - rank * 0.002,
                    "cash_conversion": None if is_preferred else 1.2,
                    "capex_intensity": None if is_preferred else 0.04,
                    "fcf_growth": None if is_preferred else 0.03,
                    "net_debt": None if is_preferred else 1000.0 + rank,
                    "net_debt_to_ebitda": None if is_preferred else 1.1,
                    "current_ratio": None if is_preferred else 1.5,
                    "debt_to_equity": None if is_preferred else 0.6,
                    "pe_ratio": None if is_preferred else 18.0 - rank * 0.1,
                    "earnings_yield": None if is_preferred else 0.055,
                    "fcf_yield": None if is_preferred else 0.06 - rank * 0.0005,
                    "price_to_book": None if is_preferred else 3.2 - rank * 0.02,
                }
            )
            composite = 0.99 - rank * 0.01
            for as_of_date in (FORMED_DATE, AS_OF_DATE):
                score_rows.append(
                    {
                        "security_id": sid,
                        "as_of_date": as_of_date,
                        "dividend_income_score": 0.9,
                        "sustainability_score": 0.9,
                        "legal_rights_score": 0.9,
                        "appreciation_score": 0.9,
                        "risk_score": 0.9,
                        "valuation_score": 0.9,
                        "composite_score": round(composite, 4),
                        "score_coverage": 0.95,
                    }
                )
        stale_feature = dict(feature_rows[0])
        stale_feature.update(
            {
                "security_id": by_ticker["NODIV"]["security_id"],
                "as_of_date": STALE_FEATURE_DATE,
                "current_price": 10.0,
                "annualized_dividend": 0.0,
                "dividend_yield": 0.0,
                "dividend_growth": 0.0,
                "earnings_payout": 0.0,
                "fcf_payout": 0.0,
                "dividend_coverage": 0.0,
                "debt_to_ebitda": 0.0,
                "interest_coverage": 0.0,
                "volatility_252d": 0.0,
                "momentum_252d": 0.0,
                "momentum_63d": 0.0,
                "data_quality_score": 0.5,
                "target_sustainable_dividend": 1,
                "gross_margin": None,
                "operating_margin": None,
                "net_margin": None,
                "fcf_margin": None,
                "ocf_margin": None,
                "cash_conversion": None,
                "capex_intensity": None,
                "fcf_growth": None,
                "net_debt": None,
                "net_debt_to_ebitda": None,
                "current_ratio": None,
                "debt_to_equity": None,
                "pe_ratio": None,
                "earnings_yield": None,
                "fcf_yield": None,
                "price_to_book": None,
            }
        )
        feature_rows.append(stale_feature)
        conn.execute(
            text(
                "INSERT INTO model.features ("
                " security_id, as_of_date, current_price, annualized_dividend, dividend_yield,"
                " dividend_growth, earnings_payout, fcf_payout, dividend_coverage,"
                " debt_to_ebitda, interest_coverage, volatility_252d, momentum_252d,"
                " momentum_63d, data_quality_score, target_sustainable_dividend, gross_margin,"
                " operating_margin, net_margin, fcf_margin, ocf_margin, cash_conversion,"
                " capex_intensity, fcf_growth, net_debt, net_debt_to_ebitda, current_ratio,"
                " debt_to_equity, pe_ratio, earnings_yield, fcf_yield, price_to_book"
                ") VALUES ("
                " CAST(:security_id AS uuid), :as_of_date, :current_price,"
                " :annualized_dividend, :dividend_yield, :dividend_growth, :earnings_payout,"
                " :fcf_payout, :dividend_coverage, :debt_to_ebitda, :interest_coverage,"
                " :volatility_252d, :momentum_252d, :momentum_63d, :data_quality_score,"
                " :target_sustainable_dividend, :gross_margin, :operating_margin, :net_margin,"
                " :fcf_margin, :ocf_margin, :cash_conversion, :capex_intensity, :fcf_growth,"
                " :net_debt, :net_debt_to_ebitda, :current_ratio, :debt_to_equity, :pe_ratio,"
                " :earnings_yield, :fcf_yield, :price_to_book"
                ") ON CONFLICT DO NOTHING"
            ),
            feature_rows,
        )
        conn.execute(
            text(
                "INSERT INTO model.scores ("
                " security_id, as_of_date, dividend_income_score, sustainability_score,"
                " legal_rights_score, appreciation_score, risk_score, valuation_score,"
                " composite_score, score_coverage"
                ") VALUES ("
                " CAST(:security_id AS uuid), :as_of_date, :dividend_income_score,"
                " :sustainability_score, :legal_rights_score, :appreciation_score, :risk_score,"
                " :valuation_score, :composite_score, :score_coverage"
                ") ON CONFLICT DO NOTHING"
            ),
            score_rows,
        )

        prediction_rows = []
        prediction_runs = [
            (
                _uid("PREDICTION", "OLD", "model", True),
                TS - timedelta(days=1),
                "fixture-old",
            ),
            (_uid("PREDICTION", "NEW", "model", True), TS, "fixture-new"),
        ]
        for rank, (run_id, created_at, model_version) in enumerate(prediction_runs):
            for ticker in feature_tickers:
                sid = by_ticker[ticker]["security_id"]
                probability = round(0.9 - rank * 0.01, 4)
                for as_of_date in (FORMED_DATE, AS_OF_DATE):
                    prediction_rows.append(
                        {
                            "run_id": run_id,
                            "security_id": sid,
                            "as_of_date": as_of_date,
                            "probability": probability,
                            "predicted_class": 1,
                            "precision_threshold": 0.5,
                            "model_version": model_version,
                            "feature_version": "fixture-v1",
                            "data_version": "fixture-v1",
                            "created_at": created_at,
                        }
                    )
        conn.execute(
            text(
                "INSERT INTO model.predictions ("
                " run_id, security_id, as_of_date, probability, predicted_class,"
                " precision_threshold, model_version, feature_version, data_version, created_at"
                ") VALUES ("
                " CAST(:run_id AS uuid), CAST(:security_id AS uuid), :as_of_date,"
                " :probability, :predicted_class, :precision_threshold, :model_version,"
                " :feature_version, :data_version, :created_at"
                ") ON CONFLICT (run_id, security_id, as_of_date) DO NOTHING"
            ),
            prediction_rows,
        )

        conn.execute(
            text(
                "INSERT INTO raw.ticker_profile ("
                " security_id, ticker, provider, sector, industry, security_type, raw_payload,"
                " retrieved_at"
                ") VALUES ("
                " CAST(:security_id AS uuid), :ticker, :provider, :sector, :industry,"
                " :security_type, CAST(:raw_payload AS jsonb), :retrieved_at"
                ") ON CONFLICT DO NOTHING"
            ),
            [
                {
                    "security_id": by_ticker["AAPL"]["security_id"],
                    "ticker": "AAPL",
                    "provider": "OPENBB_YFINANCE",
                    "sector": "Technology",
                    "industry": "Consumer Electronics",
                    "security_type": "common_stock",
                    "raw_payload": '{"openbb": {"long_description": "Apple designs consumer devices."}}',
                    "retrieved_at": TS,
                },
                {
                    "security_id": by_ticker["KO-PA"]["security_id"],
                    "ticker": "KO-PA",
                    "provider": "OPENBB_YFINANCE",
                    "sector": "Consumer Staples",
                    "industry": "Beverages",
                    "security_type": "preferred stock",
                    "raw_payload": (
                        '{"openbb": {"long_description": "' + LONG_NAMES["KO-PA"] + '"}}'
                    ),
                    "retrieved_at": TS,
                },
            ],
        )
        conn.execute(
            text(
                "INSERT INTO clean.ticker_profile ("
                " cik, ticker, issuer_id, security_id, source_security_ids, profile_count,"
                " provider_sources, issuer_name, security_name, security_type, active, dividend,"
                " sector, industry, coupon_type, coupon_rate, fixed_period_end, floating_spread,"
                " metadata_conflicts, source_profiles, cleaned_at"
                ") VALUES ("
                " :cik, :ticker, :issuer_id, CAST(:security_id AS uuid),"
                " ARRAY[CAST(:security_id AS uuid)], :profile_count,"
                " ARRAY['OPENBB_YFINANCE']::text[], :issuer_name, :security_name,"
                " :security_type, :active, :dividend, :sector, :industry, :coupon_type,"
                " :coupon_rate, :fixed_period_end, :floating_spread,"
                " CAST(:metadata_conflicts AS jsonb), CAST(:source_profiles AS jsonb), :cleaned_at"
                ") ON CONFLICT DO NOTHING"
            ),
            [
                {
                    "cik": KO_CIK,
                    "ticker": "KO-PA",
                    "issuer_id": 2,
                    "security_id": by_ticker["KO-PA"]["security_id"],
                    "profile_count": 1,
                    "issuer_name": "The Coca-Cola Company",
                    "security_name": LONG_NAMES["KO-PA"],
                    "security_type": "preferred stock",
                    "active": True,
                    "dividend": True,
                    "sector": "Consumer Staples",
                    "industry": "Beverages",
                    "coupon_type": "fixed-to-floating",
                    "coupon_rate": 7.5,
                    "fixed_period_end": date(2031, 3, 31),
                    "floating_spread": 0.005,
                    "metadata_conflicts": "{}",
                    "source_profiles": "[]",
                    "cleaned_at": TS,
                }
            ],
        )

        profile_rows = []
        for ticker, profile_id, cik, issuer, sector, industry in [
            ("AAPL", 1, AAPL_CIK, "Apple Inc.", "Technology", "Consumer Electronics"),
            ("KO", 2, KO_CIK, "The Coca-Cola Company", "Consumer Staples", "Beverages"),
            ("KO-PA", 3, KO_CIK, "The Coca-Cola Company", "Consumer Staples", "Beverages"),
            ("MS-PB", 4, MS_CIK, "Microsoft Corporation", "Technology", "Software"),
            ("ABR", 5, ABR_CIK, "Arbor Realty Trust, Inc.", "Real Estate", "Mortgage REIT"),
            (
                "ABR-A",
                6,
                ABR_CIK,
                "Arbor Realty Trust, Inc.",
                "Real Estate",
                "Mortgage REIT",
            ),
            (
                "ABR-B",
                7,
                ABR_CIK,
                "Arbor Realty Trust, Inc.",
                "Real Estate",
                "Mortgage REIT",
            ),
            (
                "ABR-C",
                8,
                ABR_CIK,
                "Arbor Realty Trust, Inc.",
                "Real Estate",
                "Mortgage REIT",
            ),
        ]:
            profile_rows.append(
                {
                    "profile_id": profile_id,
                    "symbol": ticker,
                    "parent_name": issuer,
                    "reference_security_id": by_ticker[ticker]["security_id"],
                    "source_profile_security_id": by_ticker[ticker]["security_id"]
                    if ticker in {"AAPL", "KO-PA"}
                    else None,
                    "source_provider": "OPENBB_YFINANCE",
                    "source_retrieved_at": TS,
                    "name": by_ticker[ticker]["security_name"],
                    "long_name": by_ticker[ticker]["security_name"],
                    "sector": sector,
                    "industry": industry,
                    "employees": 10000 + profile_id,
                    "city": "New York",
                    "state": "NY",
                    "country": "US",
                    "website": "https://example.test",
                    "exchange": "NYSE",
                    "market_cap": 1_000_000_000 + profile_id,
                    "current_price": (
                        25.0
                        if ticker == "KO-PA"
                        else 48.0
                        if ticker == "MS-PB"
                        else 23.5
                        if ticker == "ABR"
                        else 25.0
                        if ticker.startswith("ABR-")
                        else 190.0
                    ),
                    "dividend_rate": 3.42 if ticker == "KO-PA" else 1.0,
                    "dividend_yield": 13.68 if ticker == "KO-PA" else 0.025,
                    "ex_dividend_date": date(2026, 10, 20)
                    if ticker == "KO-PA"
                    else date(2026, 10, 15),
                    "source_payload": "{}",
                    "cik": cik,
                    "loaded_at": TS,
                }
            )
        for index, ticker in enumerate(scored_names, start=1):
            profile_rows.append(
                {
                    "profile_id": 100 + index,
                    "symbol": ticker,
                    "parent_name": f"Synthetic Common Issuer {index:03d}",
                    "reference_security_id": by_ticker[ticker]["security_id"],
                    "source_profile_security_id": None,
                    "source_provider": "OPENBB_YFINANCE",
                    "source_retrieved_at": TS,
                    "name": by_ticker[ticker]["security_name"],
                    "long_name": by_ticker[ticker]["security_name"],
                    "sector": ("Technology", "Financials", "Industrials")[index % 3],
                    "industry": "Synthetic Industry",
                    "employees": 1000 + index,
                    "city": "Chicago",
                    "state": "IL",
                    "country": "US",
                    "website": "https://example.test",
                    "exchange": "NYSE",
                    "market_cap": 10_000_000 + index,
                    "current_price": _close_price(index, len(dates) - 1),
                    "dividend_rate": 1.0,
                    "dividend_yield": 0.03,
                    "ex_dividend_date": date(2026, 10, 15),
                    "source_payload": "{}",
                    "cik": by_ticker[ticker]["cik"],
                    "loaded_at": TS,
                }
            )
        profile_columns = (
            "profile_id, symbol, parent_name, reference_security_id,"
            " source_profile_security_id, source_provider, source_retrieved_at, name,"
            " long_name, sector, industry, employees, city, state, country, website,"
            " exchange, market_cap, current_price, dividend_rate, dividend_yield,"
            " ex_dividend_date, source_payload, cik, loaded_at"
        )
        profile_values = (
            ":profile_id, :symbol, :parent_name, CAST(:reference_security_id AS uuid),"
            " CAST(:source_profile_security_id AS uuid), :source_provider,"
            " :source_retrieved_at, :name, :long_name, :sector, :industry, :employees,"
            " :city, :state, :country, :website, :exchange, :market_cap, :current_price,"
            " :dividend_rate, :dividend_yield, :ex_dividend_date,"
            " CAST(:source_payload AS jsonb), :cik, :loaded_at"
        )
        conn.execute(
            text(
                f"INSERT INTO clean.company_profile ({profile_columns}) "
                f"VALUES ({profile_values}) ON CONFLICT (symbol, parent_name) DO NOTHING"
            ),
            profile_rows,
        )
        conn.execute(
            text(
                "SELECT setval(pg_get_serial_sequence('clean.company_profile', 'profile_id'), "
                "(SELECT max(profile_id) FROM clean.company_profile))"
            )
        )
        conn.execute(
            text(
                "INSERT INTO clean.corporate_action ("
                " profile_id, action_no, symbol, security_id, event_type, effective_date,"
                " amount, header, message, source_retrieved_at, source_payload, loaded_at"
                ") VALUES ("
                " :profile_id, :action_no, :symbol, CAST(:security_id AS uuid), :event_type,"
                " :effective_date, :amount, :header, :message, :source_retrieved_at,"
                " CAST(:source_payload AS jsonb), :loaded_at"
                ") ON CONFLICT (profile_id, action_no) DO NOTHING"
            ),
            [
                {
                    "profile_id": 3,
                    "action_no": 1,
                    "symbol": "KO-PA",
                    "security_id": by_ticker["KO-PA"]["security_id"],
                    "event_type": "DIVIDEND",
                    "effective_date": date(2026, 10, 20),
                    "amount": 3.42,
                    "header": "Quarterly dividend announcement",
                    "message": "Series A quarterly dividend declared.",
                    "source_retrieved_at": TS,
                    "source_payload": "{}",
                    "loaded_at": TS,
                }
            ],
        )

    return True
