from __future__ import annotations

import hashlib
from typing import Any

PROVIDERS = (
    "openbb",
    "tradingview",
    "sec_edgar",
    "fred",
    "news",
    "credit_rating",
)


def _fingerprint(run_id: str, as_of: str, provider: str) -> str:
    return hashlib.sha256(f"{run_id}|{as_of}|{provider}".encode("utf-8")).hexdigest()[:16]


def _snapshot(run_id: str, as_of: str, provider: str, payload: dict[str, Any]) -> dict[str, Any]:
    return {
        "provider": provider,
        "mode": "deterministic_offline_adapter",
        "live_integration": False,
        "run_id": run_id,
        "as_of": as_of,
        "fingerprint": _fingerprint(run_id, as_of, provider),
        "payload": payload,
    }


def collect_provider_snapshots(run_id: str, as_of: str) -> list[dict[str, Any]]:
    stamp = str(as_of)
    payloads: dict[str, dict[str, Any]] = {
        "openbb": {
            "provider": "fmp",
            "trailing_dividend_yield": 0.0312,
            "price_history_points": 252,
        },
        "tradingview": {
            "symbol": "PORTFOLIO",
            "screen_rank": 42,
            "signal": "neutral",
        },
        "sec_edgar": {
            "cik": "0001776073",
            "filing_count": 4,
            "latest_form": "10-Q",
        },
        "fred": {
            "series": ["DGS10", "CPIAUCSL"],
            "observation_count": 24,
            "vintage": stamp,
        },
        "news": {
            "headline_count": 8,
            "sentiment": 0.12,
            "topics": ["earnings", "dividends"],
        },
        "credit_rating": {
            "agency": "fixture",
            "rating": "A-",
            "outlook": "stable",
        },
    }
    return [_snapshot(run_id, stamp, provider, dict(payloads[provider])) for provider in PROVIDERS]
