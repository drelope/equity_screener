from __future__ import annotations

from datetime import date
from typing import Any

from pydantic import BaseModel, Field

from ....crispdm.output_store import OutputStoreError
from ....crispdm.provider_adapters import collect_provider_snapshots
from ....crispdm.run_output_service import (
    read_run_outputs,
    run_provider_integration,
    validate_output_kinds,
)
from ..base import Tool
from ..registry import ToolRegistry

DEFAULT_OUTPUT_ROOT = "artifacts/run_outputs"


class SnapshotArgs(BaseModel):
    run_id: str = Field(min_length=1)
    as_of: str = Field(min_length=1)


class PlanArgs(SnapshotArgs):
    output_root: str = DEFAULT_OUTPUT_ROOT
    output_kinds: list[str] | None = None


class WriteArgs(PlanArgs):
    acknowledge_isolated_write: bool = False


class ReadArgs(BaseModel):
    run_id: str = Field(min_length=1)
    output_root: str = DEFAULT_OUTPUT_ROOT
    output_kinds: list[str] | None = None


def _normalized_as_of(as_of: str) -> str:
    return date.fromisoformat(as_of).isoformat()


def _kinds(values: list[str] | None) -> list[str]:
    try:
        return validate_output_kinds(values)
    except ValueError as exc:
        raise ValueError(str(exc)) from exc


class ProviderIntegrationTools:
    @staticmethod
    def snapshots(run_id: str, as_of: str) -> dict[str, Any]:
        stamp = _normalized_as_of(as_of)
        return {
            "schema": "provider_integration_snapshots_tool/v1",
            "run_id": run_id,
            "as_of": stamp,
            "providers": collect_provider_snapshots(run_id, stamp),
        }

    @staticmethod
    def plan(
        run_id: str,
        as_of: str,
        output_root: str = DEFAULT_OUTPUT_ROOT,
        output_kinds: list[str] | None = None,
    ) -> dict[str, Any]:
        return run_provider_integration(
            run_id=run_id,
            as_of=_normalized_as_of(as_of),
            root=output_root,
            write=False,
            output_kinds=_kinds(output_kinds),
        )

    @staticmethod
    def write(
        run_id: str,
        as_of: str,
        output_root: str = DEFAULT_OUTPUT_ROOT,
        output_kinds: list[str] | None = None,
        acknowledge_isolated_write: bool = False,
    ) -> dict[str, Any]:
        if not acknowledge_isolated_write:
            raise ValueError("acknowledge_isolated_write must be true")
        return run_provider_integration(
            run_id=run_id,
            as_of=_normalized_as_of(as_of),
            root=output_root,
            write=True,
            output_kinds=_kinds(output_kinds),
        )

    @staticmethod
    def read(
        run_id: str,
        output_root: str = DEFAULT_OUTPUT_ROOT,
        output_kinds: list[str] | None = None,
    ) -> dict[str, Any]:
        try:
            return read_run_outputs(
                root=output_root,
                run_id=run_id,
                output_kinds=_kinds(output_kinds),
            )
        except OutputStoreError as exc:
            raise ValueError(str(exc)) from exc


def register_run_output_tools(registry: ToolRegistry) -> None:
    registry.register(
        Tool(
            name="provider_integration.snapshots",
            description="Collect deterministic offline snapshots for all named providers",
            func=ProviderIntegrationTools.snapshots,
            input_schema=SnapshotArgs,
            risk="read",
            scopes={"data-refresh-operations"},
            requires_confirmation=False,
            side_effects=False,
        )
    )
    registry.register(
        Tool(
            name="provider_integration.plan",
            description="Plan isolated run-keyed outputs without writing files",
            func=ProviderIntegrationTools.plan,
            input_schema=PlanArgs,
            risk="read",
            scopes={"data-refresh-operations"},
            requires_confirmation=False,
            side_effects=False,
        )
    )
    registry.register(
        Tool(
            name="provider_integration.write",
            description="Write isolated run-keyed score, report, and AI analysis outputs",
            func=ProviderIntegrationTools.write,
            input_schema=WriteArgs,
            risk="write",
            scopes={"data-refresh-operations"},
            requires_confirmation=True,
            side_effects=True,
        )
    )
    registry.register(
        Tool(
            name="run_outputs.read",
            description="Read stored run-keyed outputs",
            func=ProviderIntegrationTools.read,
            input_schema=ReadArgs,
            risk="read",
            scopes={"data-refresh-operations"},
            requires_confirmation=False,
            side_effects=False,
        )
    )
