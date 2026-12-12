"""Actual SDK request serialization over mock HTTP; no live service or key."""
import asyncio
import json
import httpx
import groq
import pytest
from app import providers, model_chat


def configure(monkeypatch, handler):
    monkeypatch.setattr(providers, "settings", lambda: {"GROQ_MODEL": "openai/gpt-oss-20b", "GROQ_API_KEY": "dummy"})
    factory = providers.groq_client
    monkeypatch.setattr(providers, "groq_client", lambda key: factory(key, transport=httpx.MockTransport(handler)))


def test_sdk_payload_and_catalogue(monkeypatch):
    requests = []
    def handle(request):
        assert request.headers["Authorization"] == "Bearer dummy"
        assert request.url.host == "api.groq.com"
        if request.url.path == "/openai/v1/models":
            return httpx.Response(200, json={"object":"list","data":[{"id":"openai/gpt-oss-20b","object":"model","created":0,"owned_by":"openai"}]})
        assert request.url.path == "/openai/v1/chat/completions"
        assert request.method == "POST"
        payload = json.loads(request.content)
        requests.append(payload)
        return httpx.Response(200, json={"id":"test","object":"chat.completion","created":0,
            "model":"openai/gpt-oss-20b","choices":[{"index":0,"finish_reason":"stop","message":{"role":"assistant","content":"OK"}}]})
    configure(monkeypatch, handle)
    assert asyncio.run(providers.check_groq())["listed"]
    assert asyncio.run(providers.complete("groq", [{"role":"user","content":"Test"}], []))[1]["content"] == "OK"
    tool = {"type":"function","function":{"name":"get_group_data","parameters":{"type":"object","properties":{}}}}
    asyncio.run(providers.complete("groq", [{"role":"user","content":"Test"}], [tool]))
    assert requests[0]["reasoning_effort"] == "low"
    assert requests[0]["max_completion_tokens"] == 4096
    assert requests[0]["include_reasoning"] is False
    assert "tools" not in requests[0] and "tool_choice" not in requests[0]
    assert requests[1]["tools"] == [tool] and requests[1]["tool_choice"] == "auto"


def test_sdk_bad_request_redacts_body(monkeypatch):
    def handle(request):
        return httpx.Response(400, json={"error":{"type":"invalid_request_error","param":"messages","message":"private-secret"}})
    configure(monkeypatch, handle)
    with pytest.raises(providers.ProviderError) as exc:
        asyncio.run(providers.complete("groq", [{"role":"user","content":"Test"}], []))
    assert "HTTP 400" in str(exc.value)
    assert "parameter: messages" in str(exc.value)
    assert "private-secret" not in str(exc.value)


def test_baseline_explicitly_disallows_tools(monkeypatch):
    monkeypatch.setattr(providers,"configuration",lambda p:("model","unused",{}))
    async def complete(provider, messages, tools):
        assert "No tools or dataset" in messages[0]["content"]
        assert tools == []
        return "model", {"content":"No data."}
    monkeypatch.setattr(providers,"complete",complete)
    assert asyncio.run(model_chat.run_chat("groq","Compare A and B",False))["evidence_status"] == "no_tool_call"
