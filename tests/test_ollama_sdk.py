"""Exercise official SDK serialization and actual MCP subprocess dispatch."""
import asyncio
import json
import httpx
import ollama
from app import providers, model_chat


def configure(monkeypatch, handler):
    monkeypatch.setattr(providers, "settings", lambda: {"OLLAMA_MODEL":"test-model"})
    monkeypatch.setattr(providers, "ollama_client", lambda host, timeout: ollama.Client(
        host=host, timeout=timeout, trust_env=False, transport=httpx.MockTransport(handler)))


def test_sdk_without_tools(monkeypatch):
    def handle(request):
        assert request.url.path == "/api/chat"
        data = json.loads(request.content)
        assert data["model"] == "test-model"
        assert not data.get("tools")
        assert data["think"] is False
        assert data["keep_alive"] == "30m"
        assert data["options"]["num_predict"] == 512
        return httpx.Response(200,json={"model":"test-model","message":{"role":"assistant","content":"No data."},"done":True})
    configure(monkeypatch,handle)
    result = asyncio.run(model_chat.run_chat("ollama","Compare A and B",False))
    assert result["evidence_status"] == "no_tool_call"
    assert result["calls"] == []


def test_sdk_tool_roundtrip_with_real_mcp(monkeypatch):
    requests = []
    def handle(request):
        data = json.loads(request.content)
        requests.append(data)
        if len(requests) == 1:
            assert {t["function"]["name"] for t in data["tools"]} == model_chat.ALLOWED
            return httpx.Response(200,json={"model":"test-model","message":{"role":"assistant","content":"",
                "tool_calls":[{"function":{"name":"compare_groups","arguments":{"group_a":"A","group_b":"B"}}}]},"done":True})
        msg = data["messages"][-1]
        assert msg["role"] == "tool"
        assert msg["tool_name"] == "compare_groups"
        assert json.loads(msg["content"])["difference"] == 14.2
        return httpx.Response(200,json={"model":"test-model","message":{"role":"assistant","content":"A exceeds B by 14.2 points."},"done":True})
    configure(monkeypatch,handle)
    result = asyncio.run(model_chat.run_chat("ollama","Compare A and B",True))
    assert result["evidence_status"] == "tool_backed", result
    assert result["calls"][0]["result"]["difference"] == 14.2
    assert len(requests) == 2
