"""Official SDK client for the instructor's dedicated workshop endpoint."""
from contextlib import asynccontextmanager
from urllib.parse import urlsplit

import httpx2
from mcp import Client
from mcp.client.streamable_http import streamable_http_client

from hub.server import validate_token, validate_public_host

LOCAL_URL = "http://127.0.0.1:8765/mcp"
EXPECTED_TOOLS = {"get_group_data", "calculate_learning_gain", "compare_groups"}


def validate_url(url):
    parts = urlsplit(url)
    if parts.path != "/mcp" or parts.query or parts.fragment or parts.username or parts.password:
        raise ValueError("Use the exact MCP endpoint ending in /mcp, without credentials or query.")
    if parts.scheme == "http" and parts.hostname in {"localhost", "127.0.0.1"} and parts.port:
        return url
    if parts.scheme == "https" and parts.hostname and parts.port in (None, 443):
        validate_public_host(parts.hostname)
        return url
    raise ValueError("Use loopback HTTP or the approved HTTPS dev tunnel endpoint.")


@asynccontextmanager
async def connect(url, token):
    validate_url(url)
    validate_token(token)
    async with httpx2.AsyncClient(headers={"Authorization": "Bearer " + token},
                                  timeout=httpx2.Timeout(20.0, read=20.0),
                                  trust_env=False, follow_redirects=False) as http:
        transport = streamable_http_client(url, http_client=http)
        async with Client(transport) as client:
            yield client


async def check_client(url, token):
    """Perform real discovery and five tool requests, not a simulation."""
    async with connect(url, token) as client:
        tools = await client.list_tools()
        if {t.name for t in tools.tools} != EXPECTED_TOOLS:
            raise RuntimeError("Unexpected tool catalogue.")
        comparison = await client.call_tool("compare_groups", {"group_a":"A","group_b":"B"})
        if comparison.is_error:
            raise RuntimeError("Comparison failed.")
        result = comparison.structured_content
        if not result or (result.get("mean_gain_a"), result.get("mean_gain_b"), result.get("difference")) != (22.0,7.8,14.2):
            raise RuntimeError("Unexpected reference comparison.")
        gain = await client.call_tool("calculate_learning_gain", {"group":"B"})
        if gain.is_error or (gain.structured_content or {}).get("mean_gain") != 7.8:
            raise RuntimeError("Unexpected gain.")
        invalid = await client.call_tool("get_group_data", {"group":"C"})
        if not invalid.is_error:
            raise RuntimeError("Invalid input was not rejected.")
        recovery = await client.call_tool("get_group_data", {"group":"A"})
        if recovery.is_error or (recovery.structured_content or {}).get("count") != 5:
            raise RuntimeError("Recovery failed.")
        unknown = await client.call_tool("not_a_tool", {})
        if not unknown.is_error:
            raise RuntimeError("Unknown tool was not rejected.")
        return {"discovered":3,"gain_a":22.0,"gain_b":7.8,"difference":14.2,
                "invalid_group_rejected":True,"recovery_count":5,"unknown_tool_rejected":True}
