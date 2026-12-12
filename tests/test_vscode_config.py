import json
import os
from pathlib import Path
import pytest
from scripts.vscode_config import configuration, TOOLS
from hub.client import EXPECTED_TOOLS

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "web/config"


def test_portable_stdio(tmp_path):
    python = tmp_path / (".venv/Scripts/python.exe" if os.name == "nt" else ".venv/bin/python")
    python.parent.mkdir(parents=True)
    python.touch()
    entry = configuration("stdio", root=tmp_path)["mcpServers"]["academicLocal"]
    assert entry["command"] == str(python)
    assert entry["args"] == ["-m", "reference.server"]
    assert entry["cwd"] == str(tmp_path)
    assert set(entry["tools"]) == EXPECTED_TOOLS


def test_remote_does_not_embed_secret(monkeypatch):
    monkeypatch.setenv("MCP_HUB_TOKEN", "private-test-token")
    url = "https://sample-8765.devtunnels.ms/mcp"
    result = configuration("http", url=url)
    entry = result["mcpServers"]["academicHTTP"]
    assert entry["headers"]["Authorization"] == "Bearer ${MCP_HUB_TOKEN}"
    assert entry["url"] == url
    assert "private-test-token" not in json.dumps(result)
    assert set(entry["tools"]) == EXPECTED_TOOLS
    with pytest.raises(ValueError):
        configuration("http", url="https://example.com/mcp")
    with pytest.raises(ValueError):
        configuration("http", url=url+"?token=secret")


def test_templates_match_contract():
    for file in CONFIG.glob("copilot-*.json"):
        data = json.loads(file.read_text(encoding="utf-8"))
        assert set(data) == {"mcpServers"}
        entry = next(iter(data["mcpServers"].values()))
        assert entry["type"] == "http"
        assert set(entry["tools"]) == EXPECTED_TOOLS
        assert entry["headers"]["Authorization"] == "Bearer ${MCP_HUB_TOKEN}"
        assert "inputs" not in data
    legacy = json.loads((CONFIG / "local-legacy-remote.example.json").read_text(encoding="utf-8"))
    assert legacy["inputs"][0]["password"] is True
    assert legacy["servers"]["academicRemote"]["headers"]["Authorization"] == "Bearer ${input:academic-hub-token}"
    assert set(TOOLS) == EXPECTED_TOOLS
