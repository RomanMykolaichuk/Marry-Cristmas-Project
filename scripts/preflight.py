"""Check the local S1 environment without model access or credentials."""
import importlib
import importlib.metadata
import json
import platform
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main() -> int:
    manifest = json.loads((ROOT / "runtime-manifest.json").read_text(encoding="utf-8"))
    failures = []
    print(f"Python: {platform.python_version()} | OS: {platform.system()}")
    if sys.version_info[:2] != (3, 12):
        failures.append("Use Python 3.12.")
    for package in ("mcp", "pytest"):
        try:
            installed = importlib.metadata.version(package)
            print(f"{package}: {installed}")
            if package == "mcp" and installed != manifest["sdk"]["candidate_version"]:
                failures.append("MCP SDK version differs from runtime manifest.")
        except importlib.metadata.PackageNotFoundError:
            failures.append(f"Missing package: {package}")
    try:
        getattr(importlib.import_module("mcp"), "Client")
        getattr(importlib.import_module("mcp.server"), "MCPServer")
    except (ImportError, AttributeError) as error:
        failures.append(f"MCP v2 import check failed: {error}")
    if subprocess.run([sys.executable, "-m", "pip", "check"], check=False).returncode:
        failures.append("Dependency check failed.")
    if failures:
        print("\n".join(f"FAIL: {item}" for item in failures))
        return 1
    print("PASS: S1 environment checks. Real MCP protocol not checked until S2.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
