from scripts import build_holdout_candidate as candidate


def test_projected_snapshot_hash_is_deterministic(tmp_path):
    csv_path = tmp_path / "holdout.csv"
    csv_path.write_text("security_id,as_of_date,composite_score,forward_return,price\n")
    first = candidate.projected_snapshot_hash(csv_path)
    second = candidate.projected_snapshot_hash(csv_path)
    assert first == second
    assert first.startswith("sha256:")


def test_projected_snapshot_hash_changes_with_content(tmp_path):
    csv_path = tmp_path / "holdout.csv"
    csv_path.write_text("security_id,as_of_date,composite_score,forward_return,price\n")
    before = candidate.projected_snapshot_hash(csv_path)
    csv_path.write_text(
        "security_id,as_of_date,composite_score,forward_return,price\n"
        "abc,2025-10-31,0.5,0.01,10.0\n"
    )
    assert candidate.projected_snapshot_hash(csv_path) != before


def test_database_url_prefers_environment(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "postgresql://example.invalid/db")
    assert candidate.database_url() == "postgresql://example.invalid/db"


def test_database_url_falls_back_to_env_file(tmp_path, monkeypatch):
    monkeypatch.delenv("DATABASE_URL", raising=False)
    (tmp_path / ".env").write_text("DATABASE_URL=postgresql://fallback.invalid/db\n")
    monkeypatch.setattr(candidate, "ROOT", tmp_path)
    assert candidate.database_url() == "postgresql://fallback.invalid/db"


def test_query_binds_as_of_and_required_columns():
    assert ":as_of" in candidate.QUERY
    for column in ("composite_score", "forward_return", "price", "security_id"):
        assert column in candidate.QUERY
