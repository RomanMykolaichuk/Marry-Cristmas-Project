"""Optional native HTTP adapters. No extra dependency or secret in the browser."""
import asyncio
import json
import os
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, build_opener, HTTPRedirectHandler, ProxyHandler

ROOT = Path(__file__).resolve().parents[1]
KEYS = {"OLLAMA_MODEL", "OLLAMA_BASE_URL", "OLLAMA_TIMEOUT_SECONDS", "OLLAMA_THINK", "GROQ_API_KEY", "GROQ_MODEL"}
MAX_RESPONSE = 1_000_000
GROQ_TIMEOUT = 45


def ollama_timeout():
    try:
        value = int(settings().get("OLLAMA_TIMEOUT_SECONDS", "120"))
        if not 15 <= value <= 180:
            raise ValueError
        return value
    except ValueError:
        raise ProviderError("OLLAMA_TIMEOUT_SECONDS must be an integer from 15 to 180.") from None


def ollama_think():
    value = settings().get("OLLAMA_THINK", "false").strip().lower()
    if value not in ("false", "true", "default"):
        raise ProviderError("OLLAMA_THINK must be false, true or default.")
    return None if value == "default" else value == "true"


class ProviderError(Exception):
    """Safe, user-facing error without request headers or response bodies."""


def settings():
    values = {}
    path = ROOT / ".env"
    if path.is_file():
        try:
            for line in path.read_text(encoding="utf-8-sig").splitlines():
                key, sep, value = line.strip().partition("=")
                if sep and key.strip() in KEYS:
                    value = value.strip()
                    if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
                        value = value[1:-1]
                    values[key.strip()] = value
        except (OSError, UnicodeError):
            raise ProviderError("Cannot read the local .env configuration.") from None
    values.update({key: os.environ[key] for key in KEYS if key in os.environ})
    return values


def configuration(provider):
    cfg = settings()
    if provider == "ollama":
        model = cfg.get("OLLAMA_MODEL", "").strip()
        base = cfg.get("OLLAMA_BASE_URL", "http://127.0.0.1:11434").rstrip("/")
        if base not in ("http://127.0.0.1:11434", "http://localhost:11434"):
            raise ProviderError("Ollama must use the local default port 11434.")
        if not model:
            raise ProviderError("Set OLLAMA_MODEL in the local .env file.")
        ollama_timeout()
        ollama_think()
        return model, base + "/api/chat", {}
    if provider == "groq":
        model, key = cfg.get("GROQ_MODEL", "").strip(), cfg.get("GROQ_API_KEY", "").strip()
        if not model or not key:
            raise ProviderError("Set GROQ_MODEL and GROQ_API_KEY in the local .env file.")
        return model, "https://api.groq.com/openai/v1/chat/completions", {"Authorization": "Bearer " + key}
    raise ProviderError("Unknown model provider.")


def availability():
    result = {}
    for name in ("ollama", "groq"):
        try:
            model, _, _ = configuration(name)
            result[name] = {"configured": True, "model": model}
        except ProviderError as exc:
            result[name] = {"configured": False, "note": str(exc)}
    return result


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def groq_http_error(exc):
    """Only expose known provider codes, never raw remote messages or headers."""
    code = None
    try:
        raw = exc.read(16385)
        if len(raw) <= 16384:
            data = json.loads(raw)
            error = data.get("error", {}) if isinstance(data, dict) else {}
            if isinstance(error, dict):
                code = error.get("code")
    except (OSError, ValueError, TypeError):
        pass
    known = {
        "model_permission_blocked_org": "The organisation blocks this model. Ask its administrator to enable it.",
        "model_permission_blocked_project": "The project blocks this model. Check the project model permissions.",
        "model_terms_required": "Review and accept the required model terms in Groq Console if authorised.",
        "permissions_error": "Check the organisation and project model permissions.",
        "model_not_found": "Check the configured model ID.",
        "model_decommissioned": "Choose a currently supported model.",
    }
    if isinstance(code, str) and code in known:
        return f"Groq HTTP {exc.code} ({code}): {known[code]}"
    if exc.code == 403:
        return "Groq HTTP 403 Forbidden: check organisation/project model permissions, service access and model terms. The exact cause is not verified."
    if exc.code == 401:
        return "Groq HTTP 401: check the API key for the selected project."
    if exc.code == 404:
        return "Groq HTTP 404: check the model ID or endpoint."
    if exc.code == 429:
        return "Groq HTTP 429: rate limit or quota reached."
    return f"Groq request failed (HTTP {exc.code})."


def post_json(url, headers, payload):
    # None represents a read-only GET (model catalogue).
    request = Request(url, data=None if payload is None else json.dumps(payload).encode("utf-8"),
                      headers={"Content-Type": "application/json", "Accept": "application/json",
                               "User-Agent": "MCP-Academic-Toolbox/1.0", **headers},
                      method="GET" if payload is None else "POST")
    # No redirects, no implicit proxy, and never expose remote error bodies.
    opener = build_opener(ProxyHandler({}), NoRedirect())
    local = url.startswith(("http://127.0.0.1:11434/", "http://localhost:11434/"))
    timeout = ollama_timeout() if local else GROQ_TIMEOUT
    try:
        with opener.open(request, timeout=timeout) as response:
            raw = response.read(MAX_RESPONSE + 1)
        if len(raw) > MAX_RESPONSE:
            raise ProviderError("Provider response exceeded the size limit.")
        data = json.loads(raw)
        if not isinstance(data, dict):
            raise ProviderError("Provider returned an invalid response.")
        return data
    except HTTPError as exc:
        if url.startswith("https://api.groq.com/"):
            raise ProviderError(groq_http_error(exc)) from None
        messages = {401: "Provider authentication failed.", 403: "Provider access denied.",
                    404: "Model or provider endpoint not found.", 429: "Provider rate limit or quota reached."}
        raise ProviderError(messages.get(exc.code, f"Provider request failed (HTTP {exc.code}).")) from None
    except (URLError, TimeoutError, OSError) as exc:
        reason = exc.reason if isinstance(exc, URLError) else exc
        if isinstance(reason, TimeoutError):
            message = f"Ollama did not respond within {timeout} seconds. Warm the model or choose a smaller one." if local else "Groq response timed out."
        else:
            message = "Cannot connect to Ollama on port 11434. Check /api/version and the running service." if local else "Cannot connect to Groq. Check the network."
        raise ProviderError(message) from None
    except (ValueError, UnicodeError):
        raise ProviderError("Provider returned invalid JSON.") from None


async def complete(provider, messages, tools):
    model, url, headers = configuration(provider)
    payload = {"model": model, "messages": messages, "stream": False}
    if tools:
        payload["tools"] = tools
    if provider == "ollama":
        payload["options"] = {"temperature": 0.2, "num_predict": 512}
        payload["keep_alive"] = "30m"
        think = ollama_think()
        if think is not None:
            payload["think"] = think
    else:
        payload.update({"temperature": 0.2, "max_completion_tokens": 1024})
        if tools:
            payload["tool_choice"] = "auto"
    data = await asyncio.to_thread(post_json, url, headers, payload)
    try:
        message = data["message"] if provider == "ollama" else data["choices"][0]["message"]
        if not isinstance(message, dict):
            raise TypeError
        return model, message
    except (KeyError, IndexError, TypeError):
        raise ProviderError("Provider returned no valid assistant message.") from None


async def check_groq():
    """Explicit, read-only catalogue request; does not prove chat permission."""
    try:
        model, _, headers = configuration("groq")
        data = await asyncio.to_thread(post_json, "https://api.groq.com/openai/v1/models", headers, None)
        entries = data.get("data")
        if not isinstance(entries, list):
            raise ProviderError("Groq returned an invalid model catalogue.")
        listed = any(isinstance(item, dict) and item.get("id") == model for item in entries)
        return {"ok": True, "model": model, "listed": listed,
                "note": "Catalogue reachable. Model listing does not prove completion or tool-call permission." if listed else
                        "Catalogue reachable, but the configured model is not listed. Check the model ID and project permissions."}
    except ProviderError as exc:
        return {"ok": False, "note": str(exc)}
