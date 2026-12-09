"""Local web host. All successful tool results originate from real MCP calls."""
import asyncio
import logging
from pathlib import Path
from time import perf_counter
from uuid import uuid4

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, Field
from starlette.middleware.trustedhost import TrustedHostMiddleware

from reference.client import create_client

STATIC = Path(__file__).resolve().parent / "static"
TIMEOUT = 20
MAX_BODY = 8192
logger = logging.getLogger(__name__)
app = FastAPI(title="Academic Research Toolbox", docs_url=None, redoc_url=None,
              openapi_url=None)
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1", "localhost"])


@app.middleware("http")
async def local_boundary(request: Request, call_next):
    if request.method == "POST":
        origin = request.headers.get("origin")
        if origin and origin != str(request.base_url).rstrip("/"):
            return JSONResponse({"detail": "Cross-origin requests are not allowed."}, 403)
        if request.headers.get("content-type", "").split(";")[0].strip().lower() != "application/json":
            return JSONResponse({"detail": "Send application/json."}, 415)
        # Bound the request before parsing JSON, including streamed requests.
        size = 0
        chunks = []
        async for chunk in request.stream():
            size += len(chunk)
            if size > MAX_BODY:
                return JSONResponse({"detail": "Request is too large."}, 413)
            chunks.append(chunk)
        body = b"".join(chunks)
        sent = False

        async def receive():
            nonlocal sent
            if not sent:
                sent = True
                return {"type": "http.request", "body": body, "more_body": False}
            return await request.receive()

        request = Request(request.scope, receive)
    response = await call_next(request)
    response.headers["Cache-Control"] = "no-store"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; script-src 'self'; style-src 'self'; "
        "connect-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'"
    )
    return response


class ToolRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str = Field(min_length=1, max_length=100, pattern=r"^[a-zA-Z0-9_-]+$")
    arguments: dict = Field(default_factory=dict, max_length=12)


def describe(tool):
    return {"name": tool.name, "description": tool.description or "",
            "input_schema": tool.input_schema, "output_schema": tool.output_schema}


def trace(start, identifier, events, status):
    return {"id": identifier, "transport": "stdio", "mode": "real_mcp",
            "status": status, "elapsed_ms": round((perf_counter() - start) * 1000),
            "events": events}


def error_message(result):
    return " ".join(str(getattr(item, "text", "")) for item in result.content)[:1000] or "Tool rejected the request."


def failure(start, identifier, events, exc):
    logger.warning("MCP request %s failed (%s)", identifier, type(exc).__name__)
    status = 504 if isinstance(exc, TimeoutError) else 503
    message = "MCP request timed out." if status == 504 else "MCP server unavailable or returned an invalid response."
    return JSONResponse({"ok": False, "error": message,
                         "trace": trace(start, identifier, events, "connection_error")}, status)


@app.get("/")
async def index():
    return FileResponse(STATIC / "index.html")


@app.get("/api/health")
async def health():
    return {"status": "web_host_ready", "mode": "direct", "model_required": False,
            "note": "Use Discover tools to verify the real MCP connection."}


@app.get("/api/tools")
async def list_tools():
    start, identifier = perf_counter(), str(uuid4())
    events = ["Opening local MCP session"]
    try:
        async with asyncio.timeout(TIMEOUT):
            async with create_client() as client:
                events.append("MCP session initialized")
                listed = await client.list_tools()
                events.append("tools/list returned " + str(len(listed.tools)) + " tools")
                tools = [describe(tool) for tool in listed.tools]
        events.append("MCP session closed")
        return {"ok": True, "tools": tools, "trace": trace(start, identifier, events, "success")}
    except Exception as exc:
        return failure(start, identifier, events, exc)


@app.post("/api/tools/call")
async def call_tool(body: ToolRequest):
    start, identifier = perf_counter(), str(uuid4())
    events = ["Opening local MCP session"]
    try:
        async with asyncio.timeout(TIMEOUT):
            async with create_client() as client:
                events.append("MCP session initialized")
                listed = await client.list_tools()
                allowed = {tool.name: tool for tool in listed.tools}
                events.append("tools/list completed")
                if body.name not in allowed:
                    return JSONResponse({"ok": False, "error": "Unknown tool.",
                        "trace": trace(start, identifier, events, "rejected")}, 404)
                # Validate against discovered input schema before dispatching.
                from jsonschema import Draft202012Validator
                errors = list(Draft202012Validator(allowed[body.name].input_schema).iter_errors(body.arguments))
                if errors:
                    return JSONResponse({"ok": False, "error": "Arguments do not match the tool schema.",
                        "trace": trace(start, identifier, events, "rejected")}, 422)
                events.append("tools/call: " + body.name)
                result = await client.call_tool(body.name, body.arguments)
                events.append("Tool returned an error" if result.is_error else "Tool returned a result")
                if result.is_error:
                    payload, code = {"ok": False, "error": error_message(result)}, 422
                elif result.structured_content is None:
                    payload, code = {"ok": False, "error": "Missing structured MCP result."}, 502
                else:
                    payload, code = {"ok": True, "result": result.structured_content}, 200
        events.append("MCP session closed")
        payload.update({"tool": body.name, "arguments": body.arguments,
                        "trace": trace(start, identifier, events, "success" if code == 200 else "tool_error")})
        return JSONResponse(payload, code)
    except Exception as exc:
        return failure(start, identifier, events, exc)


app.mount("/static", StaticFiles(directory=STATIC), name="static")
