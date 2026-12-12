"""Verify the complete platform lock without model access or credentials."""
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
    lock = ROOT / "locks" / ("windows-py312.txt" if platform.system() == "Windows" else "ubuntu-py312.txt")
    print(f"Interpreter: {sys.executable}")
    print(f"Dependency lock: {lock.name}")
    for line in lock.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        package, expected = line.split("==", 1)
        try:
            installed = importlib.metadata.version(package)
            if installed != expected:
                failures.append(f"{package}: expected {expected}, installed {installed}")
        except importlib.metadata.PackageNotFoundError:
            failures.append(f"Missing package: {package}")
    try:
        for module in ("fastapi", "uvicorn", "jsonschema"):
            importlib.import_module(module)
        getattr(importlib.import_module("mcp"), "Client")
        getattr(importlib.import_module("mcp.server"), "MCPServer")
    except (ImportError, AttributeError) as error:
        failures.append(f"Runtime import check failed: {error}")
    if subprocess.run([sys.executable, "-m", "pip", "check"], check=False).returncode:
        failures.append("Dependency check failed.")
    if failures:
        print("Run the setup-and-start script to install the locked libraries.")
        print("\n".join(f"FAIL: {item}" for item in failures))
        return 1
    print("PASS: platform lock, imports and dependency consistency.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
