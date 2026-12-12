"""Temporary authenticated Streamable HTTP workshop service, loopback only."""
import argparse
import asyncio
from collections import deque
import hmac
import os
import re
import secrets
from time import monotonic

import uvicorn
from starlette.responses import JSONResponse
from mcp.server.transport_security import TransportSecuritySettings

from reference.server import mcp
from reference.research import load_records

PORT = 8765
MAX_BODY = 16384
MAX_INFLIGHT = 16
REQUESTS_PER_MINUTE = 240
TOKEN_PATTERN = re.compile(r"[A-Za-z0-9_-]{32,128}")
TUNNEL_PATTERN = re.compile(r"[a-z0-9](?:[a-z0-9.-]{0,180}[a-z0-9])?\.devtunnels\.ms")


def validate_token(token):
    if not isinstance(token, str) or not TOKEN_PATTERN.fullmatch(token):
        raise ValueError("Use a random URL-safe token of 32–128 characters.")
    return token


def validate_public_host(host):
    if host and not TUNNEL_PATTERN.fullmatch(host):
        raise ValueError("Enter only the exact approved devtunnels.ms hostname, without scheme or path.")
    return host


class HubBoundary:
    """Authenticate each request; no cookies, query tokens, CORS or anonymous MCP."""
    def __init__(self, app, token, hosts, origins, minutes=120):
        self.app = app
        self.expected = ("Bearer " + validate_token(token)).encode("ascii")
        self.hosts = set(hosts)
        self.origins = set(origins)
        self.expires = monotonic() + 60 * minutes
        self.recent = deque()
        self.inflight = 0

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            if scope["type"] == "websocket":
                return await send({"type": "websocket.close", "code": 1008})
            return await self.app(scope, receive, send)

        async def deny(status, message, headers=None):
            return await JSONResponse({"error": message}, status_code=status,
                                      headers={"Cache-Control": "no-store", **(headers or {})})(scope, receive, send)

        if scope["path"] != "/mcp" or scope.get("query_string"):
            return await deny(404, "Endpoint not found.")
        headers = scope.get("headers", [])
        def values(name):
            return [v for k, v in headers if k == name]
        host = values(b"host")
        if len(host) != 1 or host[0].decode("latin1") not in self.hosts:
            return await deny(421, "Host not allowed.")
        origin = values(b"origin")
        if origin and (len(origin) != 1 or origin[0].decode("latin1") not in self.origins):
            return await deny(403, "Origin not allowed.")
        auth = values(b"authorization")
        if len(auth) != 1 or not hmac.compare_digest(auth[0], self.expected) or monotonic() >= self.expires:
            return await deny(401, "Workshop access denied or expired.", {"WWW-Authenticate": "Bearer"})
        if scope["method"] not in {"GET", "POST", "DELETE"}:
            return await deny(405, "Method not allowed.", {"Allow": "GET, POST, DELETE"})
        now = monotonic()
        while self.recent and now - self.recent[0] >= 60:
            self.recent.popleft()
        if len(self.recent) >= REQUESTS_PER_MINUTE or self.inflight >= MAX_INFLIGHT:
            return await deny(429, "Workshop request limit reached. Retry shortly.", {"Retry-After": "5"})
        self.recent.append(now)
        self.inflight += 1
        try:
            if scope["method"] == "POST":
                content_type = values(b"content-type")
                if len(content_type) != 1 or content_type[0].split(b";")[0].strip().lower() != b"application/json":
                    return await deny(415, "Send application/json.")
                body = bytearray()
                try:
                    async with asyncio.timeout(10):
                        while True:
                            message = await receive()
                            if message["type"] == "http.disconnect":
                                return
                            body.extend(message.get("body", b""))
                            if len(body) > MAX_BODY:
                                return await deny(413, "Request is too large.")
                            if not message.get("more_body"):
                                break
                except TimeoutError:
                    return await deny(408, "Request body timed out.")
                original_receive = receive
                delivered = False
                async def replay():
                    nonlocal delivered
                    if not delivered:
                        delivered = True
                        return {"type": "http.request", "body": bytes(body), "more_body": False}
                    return await original_receive()
                receive = replay

            async def secure_send(message):
                if message["type"] == "http.response.start":
                    from starlette.datastructures import MutableHeaders
                    response_headers = MutableHeaders(scope=message)
                    response_headers["Cache-Control"] = "no-store"
                    response_headers["X-Content-Type-Options"] = "nosniff"
                await send(message)
            return await self.app(scope, receive, secure_send)
        finally:
            self.inflight -= 1


def create_app(token, public_host=None, minutes=120, port=PORT):
    validate_token(token)
    validate_public_host(public_host)
    if not 15 <= minutes <= 240:
        raise ValueError("Access lifetime must be 15–240 minutes.")
    hosts = ["127.0.0.1", f"127.0.0.1:{port}", "localhost", f"localhost:{port}"]
    origins = [f"http://127.0.0.1:{port}", f"http://localhost:{port}"]
    if public_host:
        hosts += [public_host, public_host + ":443"]
        origins += ["https://" + public_host]
    security = TransportSecuritySettings(enable_dns_rebinding_protection=True,
                                         allowed_hosts=hosts, allowed_origins=origins)
    app = mcp.streamable_http_app(streamable_http_path="/mcp", json_response=True,
                                 stateless_http=True, max_request_body_size=MAX_BODY,
                                 transport_security=security)
    return HubBoundary(app, token, hosts, origins, minutes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--public-host", help="Exact approved devtunnels.ms hostname if the relay preserves Host.")
    parser.add_argument("--minutes", type=int, default=120, help="Access token lifetime (15–240 minutes).")
    args = parser.parse_args()
    # Token is independent of model credentials and not stored in the repository.
    token = os.environ.get("MCP_HUB_TOKEN") or secrets.token_urlsafe(32)
    try:
        load_records()
        app = create_app(token, args.public_host, args.minutes)
    except ValueError as error:
        parser.error(str(error))
    print("Instructor Academic MCP Hub: http://127.0.0.1:8765/mcp", flush=True)
    print("Read-only synthetic dataset; no model, shell, arbitrary file or write tool.", flush=True)
    if not os.environ.get("MCP_HUB_TOKEN"):
        print("Temporary workshop token (copy privately; do not screen-share): " + token, flush=True)
    else:
        print("Using MCP_HUB_TOKEN from the process environment (not displayed).", flush=True)
    print(f"Access expires in {args.minutes} minutes. Ctrl+C stops the service.", flush=True)
    uvicorn.run(app, host="127.0.0.1", port=PORT, workers=1, access_log=False,
                proxy_headers=False, limit_concurrency=64, timeout_keep_alive=5,
                timeout_graceful_shutdown=5)


if __name__ == "__main__":
    main()
