from __future__ import annotations

from fastapi.testclient import TestClient

from api.main import app


def _client(monkeypatch, root, *, writes_enabled: bool) -> TestClient:
    monkeypatch.setenv("API_KEY", "provider-integration-key")
    monkeypatch.setenv("RUN_OUTPUT_ROOT", str(root))
    monkeypatch.setenv("API_RUN_OUTPUT_WRITES_ENABLED", "true" if writes_enabled else "false")
    return TestClient(app)


def _headers() -> dict[str, str]:
    return {"X-API-Key": "provider-integration-key"}


def test_provider_integration_write_is_disabled_by_default(monkeypatch, tmp_path):
    client = _client(monkeypatch, tmp_path, writes_enabled=False)

    response = client.post(
        "/runs/api-disabled/provider-integration",
        headers=_headers(),
        json={"as_of": "2026-11-29", "acknowledge_isolated_write": True},
    )

    assert response.status_code == 403
    assert response.json()["detail"] == "Isolated run-output writes are disabled"


def test_provider_integration_write_requires_explicit_acknowledgement(monkeypatch, tmp_path):
    client = _client(monkeypatch, tmp_path, writes_enabled=True)

    response = client.post(
        "/runs/api-no-ack/provider-integration",
        headers=_headers(),
        json={"as_of": "2026-11-29"},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "acknowledge_isolated_write must be true"


def test_provider_integration_write_and_read_round_trip(monkeypatch, tmp_path):
    client = _client(monkeypatch, tmp_path, writes_enabled=True)

    written = client.post(
        "/runs/api-round-trip/provider-integration",
        headers=_headers(),
        json={"as_of": "2026-11-29", "acknowledge_isolated_write": True},
    )
    assert written.status_code == 200
    assert all(ref["written"] for ref in written.json()["refs"].values())

    bundle = client.get("/runs/api-round-trip/outputs", headers=_headers())
    assert bundle.status_code == 200
    assert set(bundle.json()["payloads"]) == {"score", "report", "ai_analysis"}

    score = client.get("/runs/api-round-trip/outputs/score", headers=_headers())
    assert score.status_code == 200
    assert score.json()["payload"]["run_id"] == "api-round-trip"
    assert score.json()["ref"]["content_hash"] == written.json()["refs"]["score"]["content_hash"]


def test_run_outputs_are_scoped_by_run_id(monkeypatch, tmp_path):
    client = _client(monkeypatch, tmp_path, writes_enabled=True)

    response = client.get("/runs/missing-run/outputs", headers=_headers())

    assert response.status_code == 404
