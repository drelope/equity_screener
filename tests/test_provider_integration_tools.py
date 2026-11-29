from __future__ import annotations

import pytest

from src.agent.tools.executor import ToolExecutionError, ToolExecutor
from src.agent.tools.library import build_registry

TOOL_NAMES = {
    "files.read",
    "provider_integration.snapshots",
    "provider_integration.plan",
    "provider_integration.write",
    "run_outputs.read",
}


def test_registry_registers_provider_integration_tools():
    registry = build_registry()

    assert TOOL_NAMES.issubset({tool.name for tool in registry.list_all()})

    write_tool = registry.get("provider_integration.write")
    assert write_tool is not None
    assert write_tool.risk == "write"
    assert write_tool.requires_confirmation is True
    assert write_tool.side_effects is True

    read_tool = registry.get("run_outputs.read")
    assert read_tool is not None
    assert read_tool.risk == "read"
    assert read_tool.side_effects is False


def test_provider_integration_plan_does_not_write(tmp_path):
    registry = build_registry()
    tool = registry.get("provider_integration.plan")
    assert tool is not None

    result = ToolExecutor().execute(
        tool,
        {
            "run_id": "tool-plan",
            "as_of": "2026-11-29",
            "output_root": str(tmp_path),
        },
    )

    assert result["write"] is False
    assert all(ref["would_write"] for ref in result["refs"].values())
    assert not (tmp_path / "tool-plan").exists()


def test_provider_integration_write_requires_confirmation(tmp_path):
    registry = build_registry()
    tool = registry.get("provider_integration.write")
    assert tool is not None

    args = {
        "run_id": "tool-write",
        "as_of": "2026-11-29",
        "output_root": str(tmp_path),
        "acknowledge_isolated_write": True,
    }
    with pytest.raises(ToolExecutionError, match="requires confirmation"):
        ToolExecutor().execute(tool, args)

    result = ToolExecutor().execute(tool, args, confirm=True)
    assert result["write"] is True
    assert (tmp_path / "tool-write" / "score.json").is_file()

    read_tool = registry.get("run_outputs.read")
    assert read_tool is not None
    bundle = ToolExecutor().execute(
        read_tool,
        {"run_id": "tool-write", "output_root": str(tmp_path)},
    )
    assert set(bundle["payloads"]) == {"score", "report", "ai_analysis"}
