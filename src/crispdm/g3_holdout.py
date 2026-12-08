"""G3 holdout evaluation and cost/benchmark helpers (DRAFT, non-promotion).

Implements the mechanical parts of DEC-002 (frozen holdout integrity), DEC-003
(policy reference) and DEC-004 (cost/benchmark methodology) for G3 evidence.

Fail-closed by design: every unspecified methodology choice is a required
argument with no default, and every unmet precondition is returned as a named
blocker. Nothing here decides acceptance or promotion: DEC-003 defines no
numeric model-performance threshold, so the verdict is always
``not_determinable`` and ``promotion_claim`` is always ``False``.

Assumed holdout layout (PROPOSED, pending owner confirmation, see the G3
spec-gap register): ``<holdout_dir>/holdout.csv`` with columns
``security_id, as_of_date, composite_score, forward_return, price`` and,
optionally, ``benchmark_return`` and ``sector``.
"""

from __future__ import annotations

import hashlib
import json
import math
import stat
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

PENDING_HASH_MARKERS = ("pending", "PENDING")
REQUIRED_COLUMNS = ("security_id", "as_of_date", "composite_score", "forward_return", "price")
HOLDOUT_FILE = "holdout.csv"
TRADING_DAYS = 252
TOP_N_RULE_ID = "top-n-derivation-v1"


def derive_top_n(long_count: int) -> dict:
    """Versioned, deterministic top_n rule: use the documented long-book size."""
    if not isinstance(long_count, int) or long_count < 1:
        raise ValueError("long_count must be a positive integer")
    return {
        "rule_id": TOP_N_RULE_ID,
        "top_n": long_count,
        "inputs": {"long_count": long_count},
    }


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def compute_directory_hash(directory: Path) -> str:
    """Deterministic ``sha256:<hex>`` over sorted relative paths + file hashes."""
    h = hashlib.sha256()
    files = sorted(p for p in directory.rglob("*") if p.is_file())
    for p in files:
        rel = p.relative_to(directory).as_posix()
        h.update(f"{rel}\0{sha256_file(p)}\n".encode())
    return "sha256:" + h.hexdigest()


def canonical_hash(obj: Any) -> str:
    blob = json.dumps(obj, sort_keys=True, separators=(",", ":"), default=str).encode()
    return "sha256:" + hashlib.sha256(blob).hexdigest()


def _is_pending(value: Any) -> bool:
    return not isinstance(value, str) or any(m in value for m in PENDING_HASH_MARKERS)


def verify_holdout(record: dict, directory: Path) -> dict:
    """Check the frozen holdout against the DEC-002 record. Returns blockers."""
    blockers: list[str] = []
    ds = record.get("holdout_dataset", {})
    expected = ds.get("snapshot_hash")
    result: dict[str, Any] = {
        "holdout_id": ds.get("id"),
        "directory": str(directory),
        "expected_snapshot_hash": expected,
        "computed_snapshot_hash": None,
        "read_only_enforced": None,
        "blockers": blockers,
    }
    if record.get("status") != "approved":
        blockers.append("dec002_not_approved")
    if _is_pending(expected):
        blockers.append("dec002_snapshot_hash_pending")
    if not directory.is_dir():
        blockers.append("holdout_directory_missing")
        return result
    if not (directory / HOLDOUT_FILE).is_file():
        blockers.append("holdout_csv_missing")
    computed = compute_directory_hash(directory)
    result["computed_snapshot_hash"] = computed
    if not _is_pending(expected) and computed != expected:
        blockers.append("snapshot_hash_mismatch")
    writable = [
        p.as_posix()
        for p in directory.rglob("*")
        if p.is_file() and p.stat().st_mode & (stat.S_IWUSR | stat.S_IWGRP | stat.S_IWOTH)
    ]
    result["read_only_enforced"] = not writable
    if writable:
        blockers.append("holdout_files_writable")
    return result


def load_holdout(directory: Path) -> pd.DataFrame:
    return load_holdout_file(directory / HOLDOUT_FILE)


def load_holdout_file(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"holdout.csv missing columns: {missing}")
    core = list(REQUIRED_COLUMNS)
    if (
        df[core].isna().any().any()
        or not np.isfinite(df[["composite_score", "forward_return", "price"]]).all().all()
    ):
        raise ValueError("holdout.csv has null/non-finite values in required columns")
    if (df["price"] <= 0).any():
        raise ValueError("holdout.csv has non-positive prices")
    if df.duplicated(["security_id", "as_of_date"]).any():
        raise ValueError("holdout.csv has duplicate (security_id, as_of_date)")
    return df.sort_values(["as_of_date", "security_id"]).reset_index(drop=True)


def _winsorize_series(s: pd.Series, lower_q: float = 0.01, upper_q: float = 0.99) -> pd.Series:
    lo, hi = s.quantile(lower_q), s.quantile(upper_q)
    return s.clip(lower=lo, upper=hi)


def evaluate_scores(df: pd.DataFrame) -> dict:
    """Descriptive ranking metrics only; no pass/fail threshold exists in DEC-003."""
    rows = []
    for as_of, g in df.groupby("as_of_date", sort=True):
        if len(g) < 5 or g["composite_score"].nunique() < 2 or g["forward_return"].nunique() < 2:
            continue
        ic = g["composite_score"].rank().corr(g["forward_return"].rank())
        q = max(len(g) // 5, 1)
        s = g.sort_values(["composite_score", "security_id"], ascending=[False, True])
        top = s.head(q)["forward_return"]
        bot = s.tail(q)["forward_return"]
        spread_raw = top.mean() - bot.mean()
        median_spread = top.median() - bot.median()
        wr = _winsorize_series(g["forward_return"])
        top_w = s.head(q).assign(_wr=wr.loc[s.head(q).index])["_wr"]
        bot_w = s.tail(q).assign(_wr=wr.loc[s.tail(q).index])["_wr"]
        winsorized_spread = top_w.mean() - bot_w.mean()
        rows.append(
            (
                str(as_of),
                float(ic),
                float(spread_raw),
                len(g),
                float(median_spread),
                float(winsorized_spread),
            )
        )
    if not rows:
        return {"periods_evaluated": 0, "status": "insufficient_data"}
    ics = np.array([r[1] for r in rows])
    spreads_raw = np.array([r[2] for r in rows])
    median_spreads = np.array([r[4] for r in rows])
    winsorized_spreads = np.array([r[5] for r in rows])
    return {
        "status": "computed",
        "periods_evaluated": len(rows),
        "rows_evaluated": int(sum(r[3] for r in rows)),
        "mean_rank_ic": round(float(ics.mean()), 10),
        "ic_hit_rate": round(float((ics > 0).mean()), 10),
        # Gated spread metric (DEC-003 spread robustness amendment, approved 2026-12-07).
        "mean_top_minus_bottom_quintile_return": round(float(winsorized_spreads.mean()), 10),
        "spread_metric_id": "SPREAD-ROBUSTNESS-WINSOR-P1P99-V1",
        "spread_metric_policy_ref": "docs/speckit-recovery/08-implementation-validation/dec-003-spread-robustness-policy-v1.0.0.json",
        "mean_top_minus_bottom_quintile_return_raw": round(float(spreads_raw.mean()), 10),
        "median_top_minus_bottom_quintile_return": round(float(median_spreads.mean()), 10),
        "winsorized_mean_top_minus_bottom_quintile_return_p1_p99": round(
            float(winsorized_spreads.mean()), 10
        ),
        "spread_robustness_note": "Gated spread uses winsorized p1/p99 mean (SPREAD-ROBUSTNESS-WINSOR-P1P99-V1). Raw/median retained for diagnostics only.",
        "per_period": [
            {
                "as_of_date": r[0],
                "rank_ic": round(r[1], 10),
                "quintile_spread": round(r[5], 10),
                "quintile_spread_raw": round(r[2], 10),
                "quintile_spread_median": round(r[4], 10),
                "quintile_spread_winsorized_p1_p99": round(r[5], 10),
            }
            for r in rows
        ],
    }


def run_twice_equivalent(fn, *args) -> tuple[Any, dict]:
    """DEC-003 check 5 (mechanical part): two executions, identical canonical hash."""
    a, b = fn(*args), fn(*args)
    ha, hb = canonical_hash(a), canonical_hash(b)
    return a, {"run1_hash": ha, "run2_hash": hb, "equivalent": ha == hb}


# ---- DEC-004 cost / benchmark -------------------------------------------------


def cost_components_bps(cost_model: dict, price: pd.Series) -> pd.DataFrame:
    """Per-name round-turn cost in bps from DEC-004 assumptions.

    Components are summed (conservative). DEC-004 lists market impact and
    temporary/permanent impact separately without saying whether they overlap;
    this is logged in the spec-gap register.
    """
    t = cost_model["trading_cost_assumptions"]
    s = cost_model["slippage_assumptions"]
    sp = cost_model["spread_assumptions"]
    half_spread_bps = sp["half_spread_cost_per_round_turn"]["value"] / 100.0 / price * 1e4
    out = pd.DataFrame(index=price.index)
    out["market_impact"] = float(t["market_impact"]["value"])
    out["latency"] = float(t["latency_cost"]["value"])
    out["temporary_impact"] = float(s["temporary_impact"]["value"])
    out["permanent_impact"] = float(s["permanent_impact"]["value"])
    out["half_spread"] = half_spread_bps
    out["commission"] = 0.0 if float(t["commissions"]["value"]) == 0.0 else math.nan
    out["total_bps"] = out.sum(axis=1)
    return out


def _max_drawdown(period_returns: pd.Series) -> float:
    wealth = (1.0 + period_returns).cumprod()
    peak = wealth.cummax()
    return float(((wealth - peak) / peak).min())


def build_economics(
    df: pd.DataFrame,
    dec004: dict,
    *,
    top_n: int,
    window_days: int,
    fed_funds_rate: float,
    leverage: float,
) -> dict:
    """Gross/net period tables + summary metrics. Raises on NaN/partial output."""
    cm = dec004["cost_model"]
    fin = cm["financing_assumptions"]["financing_rate"]
    fin_rate = fed_funds_rate + fin["spread_bps"] / 1e4
    has_bench = "benchmark_return" in df.columns and df["benchmark_return"].notna().all()
    comp = cost_components_bps(cm, df["price"])
    df = df.assign(cost_bps=comp["total_bps"])
    periods = []
    for as_of, g in df.groupby("as_of_date", sort=True):
        if len(g) < top_n:
            raise ValueError(f"{as_of}: fewer than top_n={top_n} names")
        sel = g.sort_values(["composite_score", "security_id"], ascending=[False, True]).head(top_n)
        gross_raw = float(sel["forward_return"].mean())
        wr = _winsorize_series(g["forward_return"])
        gross = float(wr.loc[sel.index].mean())
        # Conservative: full portfolio turnover every period (one round-turn per name).
        trade_cost = float(sel["cost_bps"].mean()) / 1e4
        financing = leverage * fin_rate * window_days / TRADING_DAYS
        row = {
            "as_of_date": str(as_of),
            "n_selected": int(len(sel)),
            "portfolio_gross": gross,
            "portfolio_gross_raw": gross_raw,
            "trading_cost": trade_cost,
            "financing_cost": financing,
            "portfolio_net": gross - trade_cost - financing,
            "portfolio_net_raw": gross_raw - trade_cost - financing,
        }
        if has_bench:
            b = g["benchmark_return"].unique()
            if len(b) != 1:
                raise ValueError(f"{as_of}: inconsistent benchmark_return")
            row["benchmark_gross"] = float(b[0])
            # DEC-004: benchmark carries the same trading/financing costs.
            row["benchmark_net"] = float(b[0]) - trade_cost - financing
        periods.append(row)
    tbl = pd.DataFrame(periods)
    if tbl.isna().any().any():
        raise ValueError("NaN in economics table")
    rf = fed_funds_rate * window_days / TRADING_DAYS
    summary: dict[str, Any] = {
        "periods": len(tbl),
        "mean_gross": float(tbl["portfolio_gross"].mean()),
        "mean_net": float(tbl["portfolio_net"].mean()),
        "mean_gross_raw": float(tbl["portfolio_gross_raw"].mean()),
        "mean_net_raw": float(tbl["portfolio_net_raw"].mean()),
        "max_drawdown_net": _max_drawdown(tbl["portfolio_net"]),
        "sharpe_net_per_period": _ratio(tbl["portfolio_net"] - rf),
        "benchmark_status": "computed" if has_bench else "blocked_missing_benchmark_return",
        "spread_metric_id": "SPREAD-ROBUSTNESS-WINSOR-P1P99-V1",
        "spread_metric_policy_ref": "docs/speckit-recovery/08-implementation-validation/dec-003-spread-robustness-policy-v1.0.0.json",
    }
    if has_bench:
        active = tbl["portfolio_net"] - tbl["benchmark_net"]
        active_raw = tbl["portfolio_net_raw"] - tbl["benchmark_net"]
        summary["return_spread_net_mean"] = float(active.mean())
        summary["return_spread_net_mean_raw"] = float(active_raw.mean())
        summary["information_ratio_per_period"] = _ratio(active)
        summary["consistency_pct_outperforming"] = float((active > 0).mean() * 100)
    periods_per_year = TRADING_DAYS / max(window_days, 1)
    summary["annualisation"] = {
        "periods_per_year": periods_per_year,
        "method": "sqrt(periods_per_year)",
    }
    if summary["sharpe_net_per_period"] is not None:
        summary["sharpe_net_annualized"] = summary["sharpe_net_per_period"] * math.sqrt(
            periods_per_year
        )
    if summary.get("information_ratio_per_period") is not None:
        summary["information_ratio_annualized"] = summary[
            "information_ratio_per_period"
        ] * math.sqrt(periods_per_year)
    return {"table": tbl, "summary": summary, "financing_rate_used": fin_rate}


def _ratio(s: pd.Series) -> float | None:
    sd = float(s.std(ddof=1)) if len(s) > 1 else 0.0
    return None if sd == 0.0 else float(s.mean() / sd)


def exposure_match_report(df: pd.DataFrame) -> dict:
    """DEC-004 exposure match needs benchmark sector/mcap/factor weights.

    The holdout layout carries none of those, so this is reported as blocked
    rather than approximated.
    """
    needed = [
        "sector",
        "benchmark_sector_weight",
        "market_cap",
        "factor_value",
        "factor_growth",
        "factor_momentum",
        "factor_quality",
    ]
    missing = [c for c in needed if c not in df.columns]
    return {
        "status": "blocked_missing_inputs" if missing else "inputs_present_not_implemented",
        "missing_inputs": missing,
        "tolerances": {"sector_pct_rel": 5, "market_cap_pct_rel": 2, "factor_pct_rel": 3},
    }
