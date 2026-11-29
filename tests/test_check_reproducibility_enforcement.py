from scripts.check_reproducibility_enforcement import (
    PROJECT_ROOT,
    check_ci,
    check_docker,
    check_lock_files,
    check_manifest_capture,
    run,
)


def test_real_repo_produces_approved_enforcement_report(capsys):
    from scripts.check_reproducibility_enforcement import main

    rc = main([])
    out = capsys.readouterr().out
    assert rc == 0
    assert "status=pass_local_enforcement" in out
    assert "enforcement_claim=true" in out


def test_require_enforced_passes_with_approval_and_parity():
    report = run(PROJECT_ROOT, require_enforced=True)
    assert report["status"] == "pass_enforced"
    assert report["dec008_approved"] is True
    assert report["parity_status"] == "pass_local_parity"
    assert report["enforcement_claim"] is True
    assert report["promotion_claim"] is False


def test_ci_gap_detection():
    compliant = "pip install -r requirements.lock.txt\ncheck_reproducibility_locks.py"
    assert check_ci(compliant) == []
    found = check_ci("pip install -r requirements.txt\ncheck_reproducibility_locks.py")
    assert "CI does not install from requirements.lock.txt" in found
    assert "CI still installs unpinned requirements.txt" in found
    assert check_ci("pip install -r requirements.lock.txt") == [
        "CI does not run the lock-file scaffolding check"
    ]


def test_docker_gap_detection():
    gaps = check_docker("pip install -r requirements.lock.txt")
    assert gaps == []
    text = "pip install -r requirements.txt\nRUN pip install --ignore-installed pillow"
    found = check_docker(text)
    assert "Dockerfile still installs unpinned requirements.txt" in found
    assert "Dockerfile has an unpinned pillow override" in found


def test_manifest_capture_detection():
    compliant = """
        get_dependency_lock_hashes
        lock_strategy_version
        platform_python
        platform_system
    """
    assert check_manifest_capture(compliant) == []
    found = check_manifest_capture("pass")
    assert "run manifests do not capture dependency lock hashes" in found
    assert "run manifests do not capture lock strategy version" in found
    assert "run manifests do not capture platform identity" in found


def test_approval_record_gaps_are_reported():
    from scripts.check_reproducibility_enforcement import check_policy

    assert (
        check_policy(
            "Approved as proposed\ndrelope / project owner\n2026-11-28\n"
            "https://github.com/drelope/equity_screener/actions/runs/46196055241\n"
            "ddf3817433d3241763322849b551274d397be74f\n"
            "exact pins plus lock-file SHA-256\n"
            "Owner-approved lock amendment\n"
            "224 entries each\n"
            "fd08d6360a27a976ca57451d25db557b75c7ee484d5a75fd86abd9e296e8c8fa\n"
            "2026-11-29\n"
            "No promotion claim",
        )
        == []
    )
    gaps = check_policy("approval pending\nexact pins plus lock-file SHA-256")
    assert any("missing Approved as proposed" in gap for gap in gaps)


def test_missing_lock_files_reported(tmp_path):
    errors, counts = check_lock_files(tmp_path)
    assert any("missing lock file" in err for err in errors)
    assert counts == {}
