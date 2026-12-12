"""Local web host. Tool results originate from MCP; dataset preview reads the source CSV."""
import asyncio
import logging
from pathlib import Path
from time import perf_counter
from uuid import uuid4

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, Field
from starlette.middleware.trustedhost import TrustedHostMiddleware

from reference.client import create_client
from reference import research
from app import providers, model_chat, diagnostics
from typing import Literal

STATIC = Path(__file__).resolve().parent / "static"
TIMEOUT = 20
MAX_BODY = 8192
logger = logging.getLogger(__name__)
app = FastAPI(title="Academic Research Toolbox", docs_url=None, redoc_url=None,
              openapi_url=None)
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1", "localhost"])


class LocalBoundaryMiddleware:
    """Limit and replay JSON bodies at the ASGI boundary, without consuming them twice."""

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)
        request = Request(scope)
        if request.method == "POST":
            origin = request.headers.get("origin")
            if origin and origin != str(request.base_url).rstrip("/"):
                return await JSONResponse({"detail": "Cross-origin requests are not allowed."}, 403)(scope, receive, send)
            if request.headers.get("content-type", "").split(";")[0].strip().lower() != "application/json":
                return await JSONResponse({"detail": "Send application/json."}, 415)(scope, receive, send)
            size, chunks = 0, []
            while True:
                message = await receive()
                if message["type"] == "http.disconnect":
                    return
                chunk = message.get("body", b"")
                size += len(chunk)
                if size > MAX_BODY:
                    return await JSONResponse({"detail": "Request is too large."}, 413)(scope, receive, send)
                chunks.append(chunk)
                if not message.get("more_body", False):
                    break
            body = b"".join(chunks)
            original_receive = receive
            sent = False

            async def replay():
                nonlocal sent
                if not sent:
                    sent = True
                    return {"type": "http.request", "body": body, "more_body": False}
                return await original_receive()

            receive = replay

        async def secured_send(message):
            if message["type"] == "http.response.start":
                from starlette.datastructures import MutableHeaders
                headers = MutableHeaders(scope=message)
                headers["Cache-Control"] = "no-store"
                headers["X-Content-Type-Options"] = "nosniff"
                headers["Content-Security-Policy"] = (
                    "default-src 'self'; script-src 'self'; style-src 'self'; "
                    "connect-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'"
                )
            await send(message)

        await self.app(scope, receive, secured_send)


app.add_middleware(LocalBoundaryMiddleware)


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


@app.get("/demo")
async def demo():
    return FileResponse(STATIC / "demo.html")


@app.get("/favicon.ico", include_in_schema=False)
async def favicon():
    return RedirectResponse("/static/favicon.svg", status_code=307)


@app.get("/api/health")
async def health():
    return {"status": "web_host_ready", "mode": "direct", "model_required": False,
            "note": "Use Discover tools to verify the real MCP connection."}


@app.get("/api/dataset")
def dataset():
    """Read the fixed, validated synthetic dataset; no arbitrary file access."""
    try:
        records = research.load_records()
    except research.ResearchError:
        return JSONResponse({"ok": False, "error": "The synthetic dataset is unavailable or invalid."}, 503)
    return {"ok": True, "source": "reference/data/research_data.csv",
            "mode": "direct_dataset_preview", "count": len(records), "records": records}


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


class ChatRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    provider: Literal["ollama", "groq"]
    prompt: str = Field(min_length=1, max_length=1500)
    with_tools: bool = True


@app.get("/api/diagnostics")
async def local_diagnostics():
    return await diagnostics.reference_checks()


@app.get("/api/providers")
async def provider_status():
    return {"providers": providers.availability(),
            "note": "Configured does not mean a live connection has been verified."}


@app.post("/api/providers/groq/check")
async def check_groq():
    return await providers.check_groq()


@app.post("/api/chat")
async def chat(body: ChatRequest):
    result = await model_chat.run_chat(body.provider, body.prompt, body.with_tools)
    return JSONResponse(result, 200 if result["ok"] else 503)


app.mount("/static", StaticFiles(directory=STATIC), name="static")
