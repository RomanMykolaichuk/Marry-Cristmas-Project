import asyncio
import io
import json
from urllib.error import HTTPError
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
    class Opener:
        def open(self, request, timeout):
            raise HTTPError(request.full_url, 403, "Forbidden", {}, io.BytesIO(
                json.dumps({"error": {"code": code, "message": "private-secret"}}).encode()))
    monkeypatch.setattr(providers, "build_opener", lambda *a: Opener())
    with pytest.raises(providers.ProviderError) as exc:
        providers.post_json("https://api.groq.com/openai/v1/chat/completions", {}, {})
    assert "HTTP 403" in str(exc.value)
    assert text in str(exc.value)
    assert "private-secret" not in str(exc.value)
    assert "unexpected-secret-value" not in str(exc.value)


def test_catalogue_check(monkeypatch):
    monkeypatch.setattr(providers, "configuration", lambda p: ("example", "unused", {"Authorization": "Bearer private"}))
    def fake(url, headers, payload):
        assert url == "https://api.groq.com/openai/v1/models"
        assert payload is None
        return {"data": [{"id": "example"}]}
    monkeypatch.setattr(providers, "post_json", fake)
    with TestClient(main.app, base_url="http://127.0.0.1:8000") as client:
        result = client.post("/api/providers/groq/check", json={})
        assert result.json()["listed"]
        assert "does not prove" in result.json()["note"]
        assert "private" not in result.text


def test_catalogue_missing_model(monkeypatch):
    monkeypatch.setattr(providers, "configuration", lambda p: ("example", "unused", {}))
    monkeypatch.setattr(providers, "post_json", lambda *a: {"data": []})
    result = asyncio.run(providers.check_groq())
    assert result["ok"] and not result["listed"]
