"""Serve the generated CP4 server on loopback and show the requests it receives."""

import json
import os
import runpy
import secrets
import socket
import sys
from tempfile import NamedTemporaryFile

from day3 import HOST, LAB, PORT, TOKEN_FILE, URL
from day3.lab import checkpoints


def prepare_lab(root):
    """Create missing examples. Preserve edits and refuse a modified live server."""
    for folder, files in checkpoints():
        for name, data in files.items():
            path = root / folder / name
            path.parent.mkdir(parents=True, exist_ok=True)
            if not path.exists():
                with path.open("xb") as stream:
                    stream.write(data)
            elif folder == "CP4" and name.endswith(".py") and path.read_bytes() != data:
                raise ValueError(f"CP4/{name} differs from the starter. Move your CP4 folder "
                                 "aside and restart for a fresh reference.")


async def show_request(ctx, call_next):
    """Observe the SDK's actual dispatch without changing tool definitions."""
    if ctx.method == "tools/list":
        print("[MCP] tools/list", flush=True)
    elif ctx.method == "tools/call":
        params = ctx.params or {}
        print("[MCP] tools/call", json.dumps({k: params.get(k) for k in ("name", "arguments")}),
              flush=True)
    reply = await call_next(ctx)
    if ctx.method == "tools/call":
        print("[CP4] REJECTED" if reply.get("isError") else "[CP4] " + json.dumps(reply.get("structuredContent")),
              flush=True)
    return reply


def load_cp4(folder):
    # CP4 imports sibling modules. Run it as a module so its stdio main guard stays off.
    sys.path.insert(0, str(folder))
    try:
        namespace = runpy.run_path(str(folder / "server.py"))
    finally:
        sys.path.pop(0)
    server = namespace["mcp"]
    server.middleware.append(show_request)
    return server


def main():
    import uvicorn
    from hub.server import create_app

    with socket.socket() as sock:
        try:
            sock.bind((HOST, PORT))
        except OSError:
            raise SystemExit(f"Cannot bind {URL}. Check whether the Day 3 server is already running.")
        prepare_lab(LAB)
        server = load_cp4(LAB / "CP4")
        token = secrets.token_urlsafe(32)
        app = create_app(token, port=PORT, tool_server=server)
        config = uvicorn.Config(app, host=HOST, port=PORT, access_log=False, log_level="warning",
                                proxy_headers=False, timeout_graceful_shutdown=5)
        # The local agent reads this short-lived bearer token without displaying it.
        TOKEN_FILE.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        with NamedTemporaryFile(dir=TOKEN_FILE.parent, delete=False) as temp:
            temp.write(token.encode("ascii"))
        os.replace(temp.name, TOKEN_FILE)
        try:
            print(f"Research Data Analyst | CP4 | {URL} | local only, 120 minutes", flush=True)
            print("Live data: build/day3/CP4/data/research_data.csv", flush=True)
            print("Start the agent with D3 2 Agent. Use Terminal > Terminate Task or Ctrl+C to stop.", flush=True)
            uvicorn.Server(config).run(sockets=[sock])
        finally:
            TOKEN_FILE.unlink(missing_ok=True)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        raise SystemExit(f"Cannot prepare Day 3: {exc}") from None
