"""Tests for the G3 holdout evaluation and cost/benchmark scripts (synthetic data only)."""

import copy
import json
import stat
import sys
from argparse import Namespace
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import evaluate_rule_scoring_v1 as ev  # noqa: E402
import generate_cost_benchmark_evidence as cb  # noqa: E402

from src.crispdm import g3_holdout as g3  # noqa: E402

DEC002 = json.loads(ev.DEC002.read_text())
DEC003_PATH = ev.DEC003
DEC004_PATH = cb.DEC004


def make_holdout(root: Path, *, benchmark=True, nan=False) -> Path:
    rng = np.random.default_rng(7)
    rows = []
    for d in pd.date_range("2025-01-31", periods=6, freq="ME"):
        bench = float(rng.normal(0.01, 0.02))
        for i in range(20):
            score = float(rng.uniform(0, 100))
            row = {
                "security_id": f"S{i:03d}",
                "as_of_date": d.date().isoformat(),
                "composite_score": score,
                "forward_return": 0.0005 * score + float(rng.normal(0, 0.02)),
                "price": 50.0 + i,
            }
            if benchmark:
                row["benchmark_return"] = bench
            rows.append(row)
    df = pd.DataFrame(rows)
    if nan:
        df.loc[0, "forward_return"] = np.nan
    d = root / "holdout"
    d.mkdir()
    df.to_csv(d / "holdout.csv", index=False)
    return d


def freeze(directory: Path, tmp: Path) -> Path:
    for p in directory.rglob("*"):
        if p.is_file():
            p.chmod(stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
    rec = copy.deepcopy(DEC002)
    rec["holdout_dataset"]["snapshot_hash"] = g3.compute_directory_hash(directory)
    path = tmp / "dec002.json"
    path.write_text(json.dumps(rec))
    return path


@pytest.fixture
def frozen(tmp_path):
    d = make_holdout(tmp_path)
    return d, freeze(d, tmp_path)


def test_real_repo_state_has_frozen_hash_and_rejects_missing_dir(tmp_path):
    rec = ev.run(ev.DEC002, DEC003_PATH, tmp_path / "nope", tmp_path / "o")
    assert rec["status"] == "blocked"
    assert "dec002_snapshot_hash_pending" not in rec["blockers"]
    assert "holdout_directory_missing" in rec["blockers"]
    assert rec["promotion_claim"] is False


def test_evaluation_completes_and_is_reproducible(frozen, tmp_path):
    d, dec002 = frozen
    rec = ev.run(dec002, DEC003_PATH, d, tmp_path / "o")
    assert rec["status"] == "complete", rec["blockers"]
    assert rec["reproducibility"]["equivalent"] is True
    assert rec["metrics"]["mean_rank_ic"] > 0
    assert rec["metrics"]["spread_metric_id"] == "SPREAD-ROBUSTNESS-WINSOR-P1P99-V1"
    assert (
        rec["metrics"]["mean_top_minus_bottom_quintile_return"]
        == rec["metrics"]["winsorized_mean_top_minus_bottom_quintile_return_p1_p99"]
    )
    assert rec["metrics"]["mean_top_minus_bottom_quintile_return_raw"] is not None
    assert rec["metrics"]["median_top_minus_bottom_quintile_return"] is not None
    assert rec["acceptance_verdict"] == "not_determinable"
    assert rec["promotion_claim"] is False


def test_winsorized_spread_limits_penny_outlier(frozen, tmp_path):
    d, dec002 = frozen
    csv = d / "holdout.csv"
    df = pd.read_csv(csv)
    df.loc[df.index[-1], "forward_return"] = 1000.0
    csv.chmod(0o644)
    df.to_csv(csv, index=False)
    rec2 = json.loads(dec002.read_text())
    rec2["holdout_dataset"]["snapshot_hash"] = g3.compute_directory_hash(d)
    dec002.write_text(json.dumps(rec2))
    for p in d.rglob("*"):
        if p.is_file():
            p.chmod(0o444)
    rec = ev.run(dec002, DEC003_PATH, d, tmp_path / "o")
    assert rec["status"] == "complete", rec["blockers"]
    m = rec["metrics"]
    assert (
        m["mean_top_minus_bottom_quintile_return_raw"] > m["mean_top_minus_bottom_quintile_return"]
    )
    assert (
        m["mean_top_minus_bottom_quintile_return"]
        == m["winsorized_mean_top_minus_bottom_quintile_return_p1_p99"]
    )


def test_hash_mismatch_blocks(frozen, tmp_path):
    d, dec002 = frozen
    f = d / "holdout.csv"
    f.chmod(0o644)
    f.write_text(f.read_text() + "\n")
    f.chmod(0o444)
    rec = ev.run(dec002, DEC003_PATH, d, tmp_path / "o")
    assert "snapshot_hash_mismatch" in rec["blockers"]
    assert "metrics" not in rec


def test_writable_holdout_blocks(tmp_path):
    d = make_holdout(tmp_path)
    rec_path = freeze(d, tmp_path)
    (d / "holdout.csv").chmod(0o644)
    rec = json.loads(rec_path.read_text())
    rec["holdout_dataset"]["snapshot_hash"] = g3.compute_directory_hash(d)
    rec_path.write_text(json.dumps(rec))
    out = ev.run(rec_path, DEC003_PATH, d, tmp_path / "o")
    assert "holdout_files_writable" in out["blockers"]


def test_holdout_id_mismatch_blocks(frozen, tmp_path):
    d, dec002 = frozen
    rec = json.loads(dec002.read_text())
    rec["holdout_dataset"]["id"] = "OTHER"
    dec002.write_text(json.dumps(rec))
    assert "holdout_id_mismatch" in ev.run(dec002, DEC003_PATH, d, tmp_path / "o")["blockers"]


def test_null_values_rejected(tmp_path):
    d = make_holdout(tmp_path, nan=True)
    with pytest.raises(ValueError, match="null"):
        g3.load_holdout(d)


def cost_args(frozen, tmp_path, **kw):
    d, dec002 = frozen
    base = dict(
        dec002=dec002,
        dec004=DEC004_PATH,
        holdout_dir=d,
        out=tmp_path / "c",
        top_n=5,
        window_days=21,
        fed_funds_rate=0.0533,
        leverage=0.0,
    )
    base.update(kw)
    return Namespace(**base)


def test_cost_evidence_net_below_gross_and_manual_exposure(frozen, tmp_path):
    rec = cb.run(cost_args(frozen, tmp_path))
    out = tmp_path / "c"
    gross = pd.read_csv(out / "gross-return-analysis-v1.csv")
    net = pd.read_csv(out / "net-return-analysis-v1.csv")
    assert not gross.isna().any().any() and not net.isna().any().any()
    assert (net["portfolio_net"] < net["portfolio_gross"]).all()
    assert rec["summary"]["benchmark_status"] == "computed"
    assert rec["summary"]["annualisation"] == {
        "periods_per_year": 12.0,
        "method": "sqrt(periods_per_year)",
    }
    assert rec["summary"]["spread_metric_id"] == "SPREAD-ROBUSTNESS-WINSOR-P1P99-V1"
    assert "return_spread_net_mean_raw" in rec["summary"]
    assert rec["status"] == "complete" and rec["blockers"] == []
    assert rec["exposure_match"]["status"] == "manual_monthly_report_required"
    assert rec["exposure_match"]["automated_matching"] is False
    assert rec["promotion_claim"] is False


def test_exposure_match_never_reports_automated_success(frozen, tmp_path, monkeypatch):
    monkeypatch.setattr(
        g3,
        "exposure_match_report",
        lambda df: {"status": "inputs_present_not_implemented", "missing_inputs": []},
    )
    rec = cb.run(cost_args(frozen, tmp_path))
    assert rec["exposure_match"]["status"] == "manual_monthly_report_required"
    assert rec["exposure_match"]["automated_matching"] is False
    assert "exposure_match_blocked" not in rec["blockers"]


def test_leverage_adds_financing_cost(frozen, tmp_path):
    rec = cb.run(cost_args(frozen, tmp_path, leverage=1.0))
    net = pd.read_csv(tmp_path / "c" / "net-return-analysis-v1.csv")
    assert (net["financing_cost"] > 0).all()
    assert rec["parameters"]["leverage"] == 1.0


def test_missing_benchmark_blocks(tmp_path):
    d = make_holdout(tmp_path, benchmark=False)
    dec002 = freeze(d, tmp_path)
    rec = cb.run(
        Namespace(
            dec002=dec002,
            dec004=DEC004_PATH,
            holdout_dir=d,
            out=tmp_path / "c",
            top_n=5,
            window_days=21,
            fed_funds_rate=0.05,
            leverage=0.0,
        )
    )
    assert "benchmark_not_computed" in rec["blockers"]


def test_top_n_larger_than_universe_raises(frozen, tmp_path):
    with pytest.raises(ValueError, match="fewer than top_n"):
        cb.run(cost_args(frozen, tmp_path, top_n=500))


def test_cost_cli_requires_methodology_args(tmp_path, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["x", "--out", str(tmp_path)])
    with pytest.raises(SystemExit):
        cb.main()


# ---- freeze_holdout ----------------------------------------------------------
import freeze_holdout as fh  # noqa: E402


def _source(tmp_path, **kw):
    d = make_holdout(tmp_path, **kw)
    return d / "holdout.csv"


def test_freeze_dry_run_changes_nothing(tmp_path, monkeypatch):
    src = _source(tmp_path)
    dest, rep = tmp_path / "frozen", tmp_path / "r.json"
    monkeypatch.setattr(
        sys, "argv", ["x", "--source", str(src), "--dest", str(dest), "--report", str(rep)]
    )
    assert fh.main() == 0
    assert not dest.exists()
    r = json.loads(rep.read_text())
    assert (
        r["mode"] == "dry_run" and r["plan"]["record_count"] == 120 and r["dec002_edited"] is False
    )


def test_freeze_execute_is_readonly_and_verifies(tmp_path, monkeypatch):
    src = _source(tmp_path)
    dest, rep = tmp_path / "frozen", tmp_path / "r.json"
    monkeypatch.setattr(
        sys,
        "argv",
        ["x", "--source", str(src), "--dest", str(dest), "--report", str(rep), "--execute"],
    )
    try:
        assert fh.main() == 0
        snap = json.loads(rep.read_text())["frozen"]["snapshot_hash"]
        rec = copy.deepcopy(DEC002)
        rec["holdout_dataset"]["snapshot_hash"] = snap
        assert g3.verify_holdout(rec, dest)["blockers"] == []
        # a second execute must refuse to overwrite
        assert fh.main() == 2
    finally:
        dest.chmod(0o755)


def test_freeze_rejects_invalid_source_and_report_inside_dest(tmp_path, monkeypatch):
    src = _source(tmp_path, nan=True)
    dest = tmp_path / "frozen"
    monkeypatch.setattr(
        sys,
        "argv",
        ["x", "--source", str(src), "--dest", str(dest), "--report", str(tmp_path / "r.json")],
    )
    assert fh.main() == 2
    monkeypatch.setattr(
        sys,
        "argv",
        ["x", "--source", str(src), "--dest", str(dest), "--report", str(dest / "r.json")],
    )
    assert fh.main() == 2
