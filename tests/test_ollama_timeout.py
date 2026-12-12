"""Official SDK error and configuration tests; no live model traffic."""
import asyncio
import httpx
import ollama
import pytest
from app import providers


@pytest.mark.parametrize("failure,expected", [
    (httpx.ReadTimeout("private details"), "120 seconds"),
    (ConnectionError("private details"), "Cannot connect to Ollama"),
    (ollama.ResponseError("private details", 404), "model not found"),
    (ollama.ResponseError("private details", 400), "HTTP 400"),
])
def test_ollama_error_is_specific_and_redacted(monkeypatch, failure, expected):
    monkeypatch.setattr(providers, "settings", lambda: {})
    class FakeClient:
        def chat(self, **kwargs):
            raise failure
        def close(self):
            pass
    def client(host, timeout):
        assert host == "http://127.0.0.1:11434"
        assert timeout == 120
        return FakeClient()
    monkeypatch.setattr(providers, "ollama_client", client)
    with pytest.raises(providers.ProviderError, match=expected) as exc:
        providers.ollama_request("http://127.0.0.1:11434/api/chat", {})
    assert "private details" not in str(exc.value)


@pytest.mark.parametrize("value", ["0", "181", "abc"])
def test_bad_timeout_configuration(monkeypatch, value):
    monkeypatch.setattr(providers, "settings", lambda: {"OLLAMA_TIMEOUT_SECONDS": value})
    with pytest.raises(providers.ProviderError, match="15 to 180"):
        providers.ollama_timeout()


def test_optional_default_thinking_and_custom_timeout(monkeypatch):
    monkeypatch.setattr(providers, "settings", lambda: {"OLLAMA_TIMEOUT_SECONDS": "180", "OLLAMA_THINK": "default"})
    assert providers.ollama_timeout() == 180
    assert providers.ollama_think() is None
    monkeypatch.setattr(providers, "configuration", lambda p: ("test", "unused", {}))
    def request(url, payload):
        assert "think" not in payload
        return {"message": {"content": "test"}}
    monkeypatch.setattr(providers, "ollama_request", request)
    asyncio.run(providers.complete("ollama", [], []))
