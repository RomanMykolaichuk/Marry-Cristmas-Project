"""Print a portable Copilot server entry, never read or write credentials.

Merge the printed entry into your personal Copilot configuration manually.
No files or editor settings are modified by this command.
"""
import argparse
import json
import os
from pathlib import Path
from hub.client import validate_url

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ["get_group_data", "calculate_learning_gain", "compare_groups"]


def configuration(mode, root=ROOT, url=None):
    if mode == "stdio":
        root = Path(root).resolve()
        interpreter = root / (".venv/Scripts/python.exe" if os.name == "nt" else ".venv/bin/python")
        if not interpreter.is_file():
            raise ValueError("Project virtual environment is missing; run the existing setup first.")
        return {"mcpServers": {"academicLocal": {
            "type": "stdio", "command": str(interpreter), "args": ["-m", "reference.server"],
            "cwd": str(root), "tools": TOOLS}}}
    if mode == "http" and url:
        validate_url(url)
        return {"mcpServers": {"academicHTTP": {
            "type": "http", "url": url, "headers": {"Authorization": "Bearer ${MCP_HUB_TOKEN}"},
            "tools": TOOLS}}}
    raise ValueError("Select stdio or http with an approved endpoint.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["stdio", "http"])
    parser.add_argument("--url", help="Exact approved URL ending in /mcp; no token in URL.")
    args = parser.parse_args()
    try:
        result = configuration(args.mode, url=args.url)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
