from __future__ import annotations

from typing import Any

from .output_store import read_output, store_output
from .provider_adapters import collect_provider_snapshots

OUTPUT_KINDS = ("score", "report", "ai_analysis")


def validate_output_kinds(output_kinds: list[str] | tuple[str, ...] | None) -> list[str]:
    kinds = list(OUTPUT_KINDS if output_kinds is None else output_kinds)
    if not kinds:
        raise ValueError("output_kinds must not be empty")
    invalid = [kind for kind in kinds if kind not in OUTPUT_KINDS]
    if invalid:
        raise ValueError(f"unsupported output_kind(s): {', '.join(sorted(invalid))}")
    return kinds


def build_integration_outputs(run_id: str, as_of: str) -> dict[str, dict[str, Any]]:
    snapshots = collect_provider_snapshots(run_id, as_of)
    stamp = str(as_of)
    score = int(snapshots[0]["fingerprint"][:8], 16) % 10_000 / 100
    return {
        "score": {
            "schema": "provider_integration_score/v1",
            "run_id": run_id,
            "as_of": stamp,
            "providers": snapshots,
            "scores": [{"entity_id": "PORTFOLIO", "score": score}],
            "promotion_claim": False,
        },
        "report": {
            "schema": "provider_integration_report/v1",
            "run_id": run_id,
            "as_of": stamp,
            "sections": [
                {
                    "title": snapshot["provider"],
                    "body": f"Offline fixture for {snapshot['provider']}: {snapshot['fingerprint']}",
                }
                for snapshot in snapshots
            ],
            "promotion_claim": False,
        },
        "ai_analysis": {
            "schema": "provider_integration_ai_analysis/v1",
            "run_id": run_id,
            "as_of": stamp,
            "model": "offline-fixture",
            "summary": "Deterministic offline provider integration completed without external calls.",
            "citations": [
                {"provider": snapshot["provider"], "fingerprint": snapshot["fingerprint"]}
                for snapshot in snapshots
            ],
            "promotion_claim": False,
        },
    }


def run_provider_integration(
    *,
    run_id: str,
    as_of: str,
    root: str,
    write: bool = False,
    output_kinds: list[str] | tuple[str, ...] | None = None,
) -> dict[str, Any]:
    kinds = validate_output_kinds(output_kinds)
    payloads = build_integration_outputs(run_id, as_of)
    refs = {
        kind: store_output(
            payloads[kind],
            root=root,
            run_id=run_id,
            output_kind=kind,
            entity_type="run",
            entity_id=run_id,
            write=write,
        )
        for kind in kinds
    }
    return {
        "schema": "provider_integration_run/v1",
        "run_id": run_id,
        "as_of": str(as_of),
        "provider_mode": "deterministic_offline_adapter",
        "external_calls": 0,
        "write": write,
        "refs": refs,
        "promotion_claim": False,
    }


def read_run_outputs(
    *,
    root: str,
    run_id: str,
    output_kinds: list[str] | tuple[str, ...] | None = None,
) -> dict[str, Any]:
    kinds = validate_output_kinds(output_kinds)
    payloads: dict[str, Any] = {}
    refs: dict[str, Any] = {}
    for kind in kinds:
        payloads[kind], refs[kind] = read_output(root, run_id, kind)
    return {
        "schema": "provider_integration_outputs/v1",
        "run_id": run_id,
        "output_kinds": kinds,
        "payloads": payloads,
        "refs": refs,
    }
