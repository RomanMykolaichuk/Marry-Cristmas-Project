"""Actual loopback HTTP, independent SDK clients, and access boundary regressions."""
import asyncio
import socket
import threading
import time

import httpx
import pytest
import uvicorn
from hub import server
from hub.client import validate_url
from scripts.probe_hub import probe

TOKEN = "a" * 43


@pytest.fixture(scope="module")
def live_hub():
    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    app = server.create_app(TOKEN, port=port)
    host = uvicorn.Server(uvicorn.Config(app, log_level="error", access_log=False,
                                       proxy_headers=False, timeout_graceful_shutdown=3))
    thread = threading.Thread(target=host.run, kwargs={"sockets":[sock]}, daemon=True)
    thread.start()
    try:
        deadline = time.monotonic() + 10
        while not host.started and thread.is_alive() and time.monotonic() < deadline:
            time.sleep(.05)
        assert host.started
        yield f"http://127.0.0.1:{port}/mcp", app
    finally:
        host.should_exit = True
        thread.join(timeout=10)
        sock.close()
        assert not thread.is_alive()


def test_eight_independent_clients(live_hub):
    url, _ = live_hub
    result = asyncio.run(probe(url, TOKEN, 8))
    assert result["passed"] == 8, result
    assert all(r["difference"] == 14.2 for r in result["results"])


def test_http_boundaries(live_hub):
    url, _ = live_hub
    good = {"Authorization":"Bearer "+TOKEN}
    with httpx.Client(trust_env=False) as client:
        assert client.post(url, json={}).status_code == 401
        assert client.post(url, json={}, headers={"Authorization":"Bearer wrong"}).status_code == 401
        assert client.post(url+"?token=example", json={}, headers=good).status_code == 404
        assert client.post(url, json={}, headers={**good,"Host":"untrusted.example"}).status_code == 421
        assert client.post(url, json={}, headers={**good,"Origin":"https://untrusted.example"}).status_code == 403
        assert client.post(url, content=b"x"*17000, headers={**good,"Content-Type":"application/json"}).status_code == 413
        assert client.post(url, content="plain", headers=good).status_code == 415
        assert client.get(url.removesuffix("/mcp")+"/api/dataset", headers=good).status_code == 404
        assert client.put(url, json={}, headers=good).status_code == 405


def test_expiry_and_rate_limit(live_hub, monkeypatch):
    url, app = live_hub
    auth = {"Authorization":"Bearer "+TOKEN}
    with httpx.Client(trust_env=False) as client:
        original = app.expires
        app.expires = time.monotonic()-1
        try:
            assert client.post(url, json={}, headers=auth).status_code == 401
        finally:
            app.expires = original
        monkeypatch.setattr(server, "REQUESTS_PER_MINUTE", 0)
        assert client.post(url, json={}, headers=auth).status_code == 429


@pytest.mark.parametrize("url", ["http://external.example/mcp","https://example.com/mcp",
    "https://sample.devtunnels.ms/other","https://sample.devtunnels.ms/mcp?token=x",
    "https://name:pass@sample.devtunnels.ms/mcp"])
def test_invalid_client_urls(url):
    with pytest.raises(ValueError):
        validate_url(url)


def test_token_and_host_validation():
    with pytest.raises(ValueError):
        server.validate_token("short")
    with pytest.raises(ValueError):
        server.validate_public_host("*.devtunnels.ms")
    assert validate_url("https://sample-8765.devtunnels.ms/mcp")
