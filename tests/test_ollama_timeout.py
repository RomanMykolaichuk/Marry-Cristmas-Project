"""Provider timeout and configuration tests without live model traffic."""
import asyncio
from urllib.error import URLError
import pytest
from app import providers


@pytest.mark.parametrize("failure,expected", [
    (TimeoutError("private details"), "120 seconds"),
    (URLError(TimeoutError("private details")), "120 seconds"),
    (URLError(ConnectionRefusedError("private details")), "Cannot connect to Ollama"),
])
def test_ollama_network_error_is_specific_and_redacted(monkeypatch, failure, expected):
    monkeypatch.setattr(providers, "settings", lambda: {})
    class FakeOpener:
        def open(self, request, timeout):
            assert timeout == 120
            raise failure
    monkeypatch.setattr(providers, "build_opener", lambda *a: FakeOpener())
    with pytest.raises(providers.ProviderError, match=expected) as exc:
        providers.post_json("http://127.0.0.1:11434/api/chat", {}, {})
    assert "private details" not in str(exc.value)


def test_groq_keeps_existing_timeout(monkeypatch):
    class FakeOpener:
        def open(self, request, timeout):
            assert timeout == 45
            raise TimeoutError()
    monkeypatch.setattr(providers, "build_opener", lambda *a: FakeOpener())
    with pytest.raises(providers.ProviderError, match="Groq response timed out"):
        providers.post_json("https://api.groq.com/openai/v1/chat/completions", {}, {})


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
    def post(url, headers, payload):
        assert "think" not in payload
        return {"message": {"content": "test"}}
    monkeypatch.setattr(providers, "post_json", post)
    asyncio.run(providers.complete("ollama", [], []))
