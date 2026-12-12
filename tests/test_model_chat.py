"""Test provider contracts with simulated replies; MCP subprocess calls are real."""
import asyncio
import json

import pytest
from fastapi.testclient import TestClient

from app import main, model_chat, providers


@pytest.fixture
def configured(monkeypatch):
    monkeypatch.setattr(providers, "configuration", lambda provider: ("test-model", "unused", {}))


@pytest.mark.parametrize("provider", ["ollama", "groq"])
def test_model_requests_real_mcp_then_receives_result(monkeypatch, configured, provider):
    seen = []

    async def fake_complete(name, messages, tools):
        seen.append((name, json.loads(json.dumps(messages)), tools))
        if len(seen) == 1:
            assert {t["function"]["name"] for t in tools} == model_chat.ALLOWED
            args = {"group_a": "A", "group_b": "B"}
            call = {"type": "function", "function": {"name": "compare_groups",
                    "arguments": json.dumps(args) if name == "groq" else args}}
            if name == "groq":
                call["id"] = "call_1"
            return "test-model", {"role": "assistant", "content": "", "tool_calls": [call]}
        result = json.loads(messages[-1]["content"])
        assert result["difference"] == 14.2
        assert result["mean_gain_a"] == 22.0
        assert result["mean_gain_b"] == 7.8
        assert messages[-1]["tool_call_id" if name == "groq" else "tool_name"] == (
            "call_1" if name == "groq" else "compare_groups")
        return "test-model", {"content": "A: 22.0; B: 7.8; difference: 14.2."}

    monkeypatch.setattr(providers, "complete", fake_complete)
    with TestClient(main.app, base_url="http://127.0.0.1:8000") as client:
        response = client.post("/api/chat", json={"provider": provider, "prompt": "Compare A and B"})
        assert response.status_code == 200, response.text
        body = response.json()
        assert body["evidence_status"] == "tool_backed"
        assert body["calls"][0]["result"]["difference"] == 14.2
        assert "MCP tools/call: compare_groups" in body["trace"]["events"]


def test_baseline_never_opens_mcp(monkeypatch, configured):
    def forbidden():
        raise AssertionError("No-tools mode must not open MCP.")
    monkeypatch.setattr(model_chat, "create_client", forbidden)
    async def fake_complete(provider, messages, tools):
        assert tools == []
        return "test-model", {"content": "I cannot access the data."}
    monkeypatch.setattr(providers, "complete", fake_complete)
    result = asyncio.run(model_chat.run_chat("ollama", "Compare groups", False))
    assert result["evidence_status"] == "no_tool_call"
    assert result["calls"] == []


def test_unknown_model_tool_rejected(monkeypatch, configured):
    async def fake_complete(provider, messages, tools):
        if messages[-1]["role"] == "tool":
            assert "Unknown or prohibited" in messages[-1]["content"]
            return "test-model", {"content": "Cannot access that file."}
        return "test-model", {"tool_calls": [{"function": {"name": "read_file", "arguments": {"path": "secret"}}}]}
    monkeypatch.setattr(providers, "complete", fake_complete)
    result = asyncio.run(model_chat.run_chat("ollama", "Read file", True))
    assert result["evidence_status"] == "tool_errors"
    assert result["calls"][0]["status"] == "rejected"
    assert not any(e.startswith("MCP tools/call") for e in result["trace"]["events"])


def test_provider_failure_does_not_break_direct_mode(monkeypatch, configured):
    async def unavailable(*args):
        raise providers.ProviderError("Provider rate limit or quota reached.")
    monkeypatch.setattr(providers, "complete", unavailable)
    with TestClient(main.app, base_url="http://127.0.0.1:8000") as client:
        fail = client.post("/api/chat", json={"provider": "groq", "prompt": "Compare groups"})
        assert fail.status_code == 503
        assert fail.json()["evidence_status"] == "provider_error"
        direct = client.post("/api/tools/call", json={"name": "calculate_learning_gain", "arguments": {"group": "A"}})
        assert direct.status_code == 200
        assert direct.json()["result"]["mean_gain"] == 22.0


def test_provider_status_excludes_key(monkeypatch):
    monkeypatch.setattr(providers, "settings", lambda: {
        "GROQ_MODEL": "test-model", "GROQ_API_KEY": "never-expose-this", "OLLAMA_MODEL": "local-model"})
    with TestClient(main.app, base_url="http://127.0.0.1:8000") as client:
        response = client.get("/api/providers")
        assert response.json()["providers"]["groq"]["configured"]
        assert "never-expose-this" not in response.text


@pytest.mark.parametrize("provider", ["ollama", "groq"])
def test_sdk_adapter_payload(monkeypatch, provider):
    monkeypatch.setattr(providers, "configuration", lambda name: (
        "test-model", "https://example.invalid", {"Authorization": "Bearer dummy"} if name == "groq" else {}))
    monkeypatch.setattr(providers, "settings", lambda: {})
    def fake_post(url, headers, payload):
        assert payload["model"] == "test-model"
        assert payload["stream"] is False
        assert payload["tools"][0]["type"] == "function"
        if provider == "ollama":
            assert "Authorization" not in headers
            assert payload["think"] is False
            assert payload["keep_alive"] == "30m"
            assert payload["options"]["num_predict"] == 512
            return {"message": {"content": "test"}}
        assert headers["Authorization"] == "Bearer dummy"
        assert payload["tool_choice"] == "auto"
        return {"choices": [{"message": {"content": "test"}}]}
    monkeypatch.setattr(providers, "ollama_request", lambda url, payload: fake_post(url, {}, payload))
    monkeypatch.setattr(providers, "groq_request", lambda headers, payload: fake_post("https://example.invalid", headers, payload))
    _, message = asyncio.run(providers.complete(provider, [{"role": "user", "content": "test"}], [{"type": "function"}]))
    assert message["content"] == "test"
