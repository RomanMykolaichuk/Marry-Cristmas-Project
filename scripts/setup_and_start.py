"""Install the locked environment, verify it and start the local web host."""
import argparse
import os
import platform
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def run(*args):
    subprocess.run([str(arg) for arg in args], cwd=ROOT, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-only", action="store_true", help="Install and verify without starting the web host.")
    args = parser.parse_args()
    system = platform.system()
    if sys.version_info[:2] != (3, 12):
        print("ERROR: Start this script with Python 3.12.", file=sys.stderr)
        return 1
    if system not in ("Windows", "Linux"):
        print("ERROR: This route supports Windows and Ubuntu.", file=sys.stderr)
        return 1
    lock = ROOT / "locks" / ("windows-py312.txt" if system == "Windows" else "ubuntu-py312.txt")
    venv = ROOT / ".venv"
    python = venv / ("Scripts/python.exe" if system == "Windows" else "bin/python")
    try:
        if not python.is_file():
            if venv.exists():
                print("ERROR: Existing .venv is incomplete. Rename it for recovery and retry.", file=sys.stderr)
                return 1
            print("Creating project virtual environment...", flush=True)
            run(sys.executable, "-m", "venv", venv)
        run(python, "-c", "import sys; assert sys.version_info[:2] == (3,12), 'Python 3.12 required'")
        print("Installing locked dependencies in:", python, flush=True)
        run(python, "-m", "pip", "install", "-r", lock)
        run(python, ROOT / "scripts/preflight.py")
        run(python, "-m", "scripts.smoke_mcp")
        if args.check_only:
            return 0
        print("Open http://127.0.0.1:8000. Press Ctrl+C to stop.", flush=True)
        run(python, "-m", "uvicorn", "app.main:app", "--host", "127.0.0.1", "--port", "8000")
        return 0
    except (subprocess.CalledProcessError, OSError) as exc:
        print("Setup or launch failed. Review the failing command and message above.", file=sys.stderr)
        print("Check Python 3.12, installation permissions, package index access and the project .venv.", file=sys.stderr)
        return exc.returncode if isinstance(exc, subprocess.CalledProcessError) and exc.returncode > 0 else 1
    except KeyboardInterrupt:
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
