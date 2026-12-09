"""Real local MCP client, reusable by the Sprint S3 web application."""
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters

ROOT = Path(__file__).resolve().parents[1]


def create_client() -> Client:
    """Launch the reference server using the client's current interpreter."""
    return Client(StdioServerParameters(
        command=sys.executable,
        args=["-m", "reference.server"],
        cwd=str(ROOT),
    ))
