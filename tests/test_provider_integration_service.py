from __future__ import annotations

import pytest

from src.crispdm.output_store import OutputConflictError, read_output
from src.crispdm.provider_adapters import PROVIDERS, collect_provider_snapshots
from src.crispdm.run_output_service import (
    OUTPUT_KINDS,
    read_run_outputs,
    run_provider_integration,
    validate_output_kinds,
)

RUN_ID = "provider-integration-test"
AS_OF = "2026-11-29"


def test_collect_provider_snapshots_covers_all_named_providers():
    snapshots = collect_provider_snapshots(RUN_ID, AS_OF)

    assert tuple(snapshot["provider"] for snapshot in snapshots) == PROVIDERS
    assert all(snapshot["mode"] == "deterministic_offline_adapter" for snapshot in snapshots)
    assert all(snapshot["live_integration"] is False for snapshot in snapshots)
    assert all(snapshot["run_id"] == RUN_ID for snapshot in snapshots)


def test_run_provider_integration_is_deterministic_and_dry_run_by_default(tmp_path):
    first = run_provider_integration(run_id=RUN_ID, as_of=AS_OF, root=str(tmp_path), write=False)
    second = run_provider_integration(run_id=RUN_ID, as_of=AS_OF, root=str(tmp_path), write=False)

    assert first == second
    assert first["external_calls"] == 0
    assert first["promotion_claim"] is False
    assert set(first["refs"]) == set(OUTPUT_KINDS)
    assert all(ref["would_write"] for ref in first["refs"].values())
    assert not (tmp_path / RUN_ID).exists()


def test_run_provider_integration_writes_reads_and_is_idempotent(tmp_path):
    written = run_provider_integration(run_id=RUN_ID, as_of=AS_OF, root=str(tmp_path), write=True)

    assert all(ref["written"] for ref in written["refs"].values())
    bundle = read_run_outputs(root=str(tmp_path), run_id=RUN_ID)
    assert set(bundle["payloads"]) == set(OUTPUT_KINDS)
    assert all(bundle["payloads"][kind]["promotion_claim"] is False for kind in OUTPUT_KINDS)

    score_payload, ref = read_output(str(tmp_path), RUN_ID, "score")
    assert score_payload["run_id"] == RUN_ID
    assert ref["content_hash"] == written["refs"]["score"]["content_hash"]

    rerun = run_provider_integration(run_id=RUN_ID, as_of=AS_OF, root=str(tmp_path), write=True)
    assert all(ref["existed"] and not ref["written"] for ref in rerun["refs"].values())


def test_run_provider_integration_rejects_conflicting_existing_output(tmp_path):
    from src.crispdm.output_store import store_output

    store_output(
        {"different": True},
        root=str(tmp_path),
        run_id=RUN_ID,
        output_kind="score",
        write=True,
    )

    with pytest.raises(OutputConflictError):
        run_provider_integration(run_id=RUN_ID, as_of=AS_OF, root=str(tmp_path), write=True)


def test_validate_output_kinds_rejects_unknown_and_empty():
    with pytest.raises(ValueError, match="unsupported output_kind"):
        validate_output_kinds(["score", "unknown"])
    with pytest.raises(ValueError, match="must not be empty"):
        validate_output_kinds([])
