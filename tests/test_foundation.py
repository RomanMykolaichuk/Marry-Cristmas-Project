"""Verify the workshop contract and selected SDK imports."""
import importlib.metadata
import json
from pathlib import Path

from mcp import Client
from mcp.server import MCPServer

ROOT = Path(__file__).resolve().parents[1]

def test_workshop_contract():
    workshop = json.loads((ROOT / "docs/workshop.json").read_text(encoding="utf-8"))
    days = [day for day in workshop["delivery"]["days"] if day["day"]]
    assert [day["day"] for day in days] == [1, 2, 3, 4, 5]
    assert [day["minutes"] for day in days if day["mode"] == "live"] == [90, 90, 90]
    independent = [day for day in days if day["mode"] == "independent"]
    assert len(independent) == 2
    assert all((d["required_minutes_min"], d["required_minutes_max"], d["extended_minutes"]) == (35, 45, 180) for d in independent)
    assert [day["day"] for day in days if day["mode"] == "live"] == [1, 3, 5]
    assert workshop["delivery"]["core_minutes_min"] == 340
    assert workshop["delivery"]["core_minutes_max"] == 360
    assert workshop["delivery"]["extended_minutes"] == 630
    assert workshop["assessment"]["advanced"]["required_tools"] == 3
    assert workshop["assessment"]["advanced"]["real_protocol_required"]
    assert not workshop["assessment"]["essential"]["real_protocol_required"]
    assert not workshop["assessment"]["remote_access_required"]
    assert not workshop["assessment"]["llm_integration_required"]
    assert not workshop["assessment"]["paid_service_required"]

def test_sdk_version_and_imports():
    manifest = json.loads((ROOT / "runtime-manifest.json").read_text(encoding="utf-8"))
    assert importlib.metadata.version("mcp") == manifest["sdk"]["candidate_version"]
    assert callable(Client)
    assert callable(MCPServer)
