import json

from scripts import check_governance_readiness as readiness


def test_real_audit_completes_without_approvals():
    report = readiness.run()
    assert report["schema"] == "governance_readiness_audit/v1"
    assert report["audit_status"] == "completed"
    assert report["promotion_claim"] is False
    assert report["approval_actions"] == []
    assert isinstance(report["blockers"], list)
    assert len(report["records"]) == len(readiness.RECORDS)
    assert set(report["automated_gates"]) == set(readiness.AUTOMATED_GATES)


def test_decision_artifact_hashes_match_referenced_files():
    gaps = readiness.check_gaps()
    assert gaps["A3_self_hash_mismatches"] == []
    assert gaps["A3_clarification_available"] is True


def test_build_blockers_flags_owner_gaps():
    records = {name: {"status": "approved"} for name in readiness.RECORDS}
    gaps = {
        "A1_access_policy_exists": False,
        "A1_access_policy_approved": False,
        "A2_cost_package_exists": False,
        "A2_cost_package_complete": False,
        "A3_self_hash_mismatches": ["DEC-002"],
        "A4_snapshot_hash_pending": True,
        "A5_holdout_dir_exists": False,
        "A6_stale_record_templates": [],
        "evaluation_scripts_exist": True,
    }
    staging = {
        "host_resolved": False,
        "tools": {"psql": True, "pg_dump": True, "pg_restore": True},
        "backup_restore_evidence_found": False,
    }
    execution = {"preflight": "fail"}
    blockers = readiness.build_blockers(records, {}, {}, gaps, staging, execution)
    assert any("A1" in item for item in blockers)
    assert any("A3" in item for item in blockers)
    assert any("A4" in item for item in blockers)
    assert any("E:" in item for item in blockers)
    assert any("G3" in item for item in blockers)
    assert any("DEC-002" in item for item in blockers)


def test_build_blockers_clean_inputs():
    records = {name: {"status": "approved"} for name in readiness.RECORDS}
    gaps = {
        "A1_access_policy_exists": True,
        "A1_access_policy_approved": True,
        "A2_cost_package_exists": True,
        "A2_cost_package_complete": True,
        "A3_self_hash_mismatches": [],
        "A4_snapshot_hash_pending": False,
        "A5_holdout_dir_exists": True,
        "A6_stale_record_templates": [],
        "evaluation_scripts_exist": True,
    }
    staging = {
        "host_resolved": True,
        "tools": {"psql": True, "pg_dump": True, "pg_restore": True},
        "backup_restore_evidence_found": True,
    }
    hashes = {"V0110": {"match": True}}
    gates = {"evidence_closeout": {"passed": True, "exit_code": 0}}
    execution = {"preflight": "pass"}
    assert readiness.build_blockers(records, hashes, gates, gaps, staging, execution) == []


def test_main_writes_factual_report_without_claims(tmp_path, monkeypatch):
    report = {
        "schema": "governance_readiness_audit/v1",
        "promotion_claim": False,
        "approval_actions": [],
        "blockers": ["A1: missing"],
        "automated_failures": [],
        "audit_status": "completed",
        "gate_status": "blocked",
    }
    monkeypatch.setattr(readiness, "run", lambda: report)
    out = tmp_path / "nested" / "report.json"
    assert readiness.main(["--out", str(out)]) == 0
    written = json.loads(out.read_text(encoding="utf-8"))
    assert written == report
    assert written["promotion_claim"] is False


def test_main_fails_on_automated_failure(monkeypatch):
    report = {
        "promotion_claim": False,
        "approval_actions": [],
        "blockers": [],
        "automated_failures": ["hash:V0110"],
        "audit_status": "failed",
        "gate_status": "ready_for_owner_execution",
    }
    monkeypatch.setattr(readiness, "run", lambda: report)
    assert readiness.main([]) == 1
