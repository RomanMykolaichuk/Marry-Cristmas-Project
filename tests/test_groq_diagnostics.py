import asyncio
import groq
import httpx
import pytest
from app import providers, main
from fastapi.testclient import TestClient


@pytest.mark.parametrize("code,text", [
    ("model_permission_blocked_org", "organisation blocks"),
    ("model_permission_blocked_project", "project blocks"),
    ("model_terms_required", "model terms"),
    ("unexpected-secret-value", "exact cause is not verified"),
])
def test_groq_denial_redacted(monkeypatch, code, text):
    def handler(request):
        return httpx.Response(403, json={"error":{"code": code, "message":"private-secret"}})
    monkeypatch.setattr(providers, "groq_client", lambda key: groq.Groq(
        api_key="dummy", max_retries=0, base_url="https://api.groq.com/openai/v1",
        http_client=httpx.Client(transport=httpx.MockTransport(handler), trust_env=False)))
    with pytest.raises(providers.ProviderError) as exc:
        providers.groq_request({"Authorization":"Bearer dummy"}, {"model":"test","messages":[{"role":"user","content":"test"}]})
    assert "HTTP 403" in str(exc.value)
    assert text in str(exc.value)
    assert "private-secret" not in str(exc.value)
    assert "unexpected-secret-value" not in str(exc.value)


def test_catalogue_check(monkeypatch):
    monkeypatch.setattr(providers, "configuration", lambda p: ("example", "unused", {"Authorization": "Bearer private"}))
    def fake(headers, payload):
        assert payload is None
        return {"data": [{"id": "example"}]}
    monkeypatch.setattr(providers, "groq_request", fake)
    with TestClient(main.app, base_url="http://127.0.0.1:8000") as client:
        result = client.post("/api/providers/groq/check", json={})
        assert result.json()["listed"]
        assert "does not prove" in result.json()["note"]
        assert "private" not in result.text


def test_catalogue_missing_model(monkeypatch):
    monkeypatch.setattr(providers, "configuration", lambda p: ("example", "unused", {}))
    monkeypatch.setattr(providers, "groq_request", lambda *a: {"data": []})
    result = asyncio.run(providers.check_groq())
    assert result["ok"] and not result["listed"]
