import asyncio
import json

from fastapi.testclient import TestClient
from app import diagnostics, main, providers
from scripts import diagnose


def test_real_diagnostics():
    with TestClient(main.app, base_url="http://127.0.0.1:8000") as client:
        report = client.get("/api/diagnostics").json()
        assert report["core_status"] == "PASS"
        assert len(report["checks"]) == 4
        assert all(row["status"] == "PASS" for row in report["checks"])
        assert all(p["live_status"] == "NOT CHECKED" for p in report["providers"].values())


def test_diagnostics_failure_is_redacted(monkeypatch):
    def broken():
        raise OSError("secret path and credential")
    monkeypatch.setattr(diagnostics, "create_client", broken)
    monkeypatch.setattr(providers, "settings", lambda: {"GROQ_API_KEY": "secret-key", "GROQ_MODEL": "test"})
    report = asyncio.run(diagnostics.reference_checks())
    assert report["core_status"] == "FAIL"
    assert report["checks"][1]["status"] == "FAIL"
    assert report["checks"][2]["status"] == "NOT CHECKED"
    assert "secret" not in json.dumps(report).lower().replace("secrets", "")
    assert report["providers"]["groq"]["configured"]


def test_cli_does_not_run_smoke_after_environment_failure(monkeypatch):
    stages = []
    def failed(args, timeout):
        stages.append(args)
        return {"status": "FAIL", "exit_code": 1}
    monkeypatch.setattr(diagnose, "stage", failed)
    monkeypatch.setattr(diagnose, "revision", lambda: "NOT RECORDED")
    report = diagnose.diagnose()
    assert report["core_status"] == "FAIL"
    assert report["checks"]["real_mcp_smoke"]["status"] == "NOT CHECKED"
    assert len(stages) == 1
