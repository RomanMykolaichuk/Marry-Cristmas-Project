"""Adversarial model replies; no real provider traffic."""
import asyncio
import pytest
from app import model_chat, providers


@pytest.fixture(autouse=True)
def configured(monkeypatch):
    monkeypatch.setattr(providers, "configuration", lambda provider: ("test-model", "unused", {}))


def call(name="get_group_data", args=None, identifier="one"):
    return {"id": identifier, "function": {"name": name, "arguments": {"group": "A"} if args is None else args}}


@pytest.mark.parametrize("reply", [
    {"tool_calls": [call(), {"function": {"name": "x", "arguments": "{broken"}}}]},
    {"tool_calls": [call(), call(identifier="one")]},
    {"tool_calls": [call(args=[])]},
    {"tool_calls": {}},
    {"tool_calls": False},
])
def test_malformed_batches_no_dispatch(monkeypatch, reply):
    async def complete(*args):
        return "test-model", reply
    monkeypatch.setattr(providers, "complete", complete)
    result = asyncio.run(model_chat.run_chat("groq", "Test", True))
    assert not result["ok"]
    assert result["evidence_status"] in ("rejected", "provider_error")
    assert not any(e.startswith("MCP tools/call:") for e in result["trace"]["events"])


def test_model_call_limit(monkeypatch):
    async def complete(*args):
        return "test-model", {"tool_calls": [call(identifier=str(i)) for i in range(7)]}
    monkeypatch.setattr(providers, "complete", complete)
    result = asyncio.run(model_chat.run_chat("groq", "Test", True))
    assert result["evidence_status"] == "limit_reached"
    assert result["calls"] == []


def test_baseline_rejects_unsolicited_call(monkeypatch):
    async def complete(*args):
        return "test-model", {"tool_calls": [call()]}
    monkeypatch.setattr(providers, "complete", complete)
    result = asyncio.run(model_chat.run_chat("ollama", "Test", False))
    assert result["evidence_status"] == "rejected"
    assert result["calls"] == []


def test_timeout_redacted(monkeypatch):
    async def complete(*args):
        raise TimeoutError("private error")
    monkeypatch.setattr(providers, "complete", complete)
    result = asyncio.run(model_chat.run_chat("ollama", "Test", False))
    assert result["evidence_status"] == "timeout"
    assert "private error" not in str(result)


def test_invalid_schema_and_group(monkeypatch):
    async def complete(provider, messages, tools):
        if messages[-1]["role"] == "tool":
            return "test-model", {"content": "No valid result."}
        return "test-model", {"tool_calls": [call(args={}, identifier="missing"),
                                               call(args={"group": "C"}, identifier="invalid")]}
    monkeypatch.setattr(providers, "complete", complete)
    result = asyncio.run(model_chat.run_chat("groq", "Test", True))
    assert result["evidence_status"] == "tool_errors"
    assert [c["status"] for c in result["calls"]] == ["rejected", "tool_error"]
