"""Print a shareable local diagnostic report. No installation or provider requests."""
import argparse
import json
import platform
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def stage(args, timeout):
    try:
        result = subprocess.run(args, cwd=ROOT, capture_output=True, timeout=timeout, check=False)
        return {"status": "PASS" if result.returncode == 0 else "FAIL", "exit_code": result.returncode}
    except subprocess.TimeoutExpired:
        return {"status": "FAIL", "reason": "Timed out"}
    except OSError:
        return {"status": "FAIL", "reason": "Could not start process"}


def revision():
    try:
        result = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
                                text=True, timeout=5, check=False)
        value = result.stdout.strip()
        return value if result.returncode == 0 and len(value) == 40 and all(c in "0123456789abcdef" for c in value) else "NOT RECORDED"
    except (OSError, subprocess.TimeoutExpired):
        return "NOT RECORDED"


def diagnose():
    report = {"format": "mcp-reference-diagnostic-v1", "platform": platform.system(),
              "python": platform.python_version(), "commit": revision(),
              "checks": {}, "providers": {"ollama": "NOT CHECKED", "groq": "NOT CHECKED"},
              "note": "No raw logs, environment values, prompts, keys or local paths. Run setup/preflight locally for details."}
    checks = report["checks"]
    checks["python_312"] = {"status": "PASS" if sys.version_info[:2] == (3, 12) else "FAIL"}
    checks["locked_environment"] = stage([sys.executable, str(ROOT / "scripts/preflight.py")], 45)
    if all(c["status"] == "PASS" for c in checks.values()):
        checks["real_mcp_smoke"] = stage([sys.executable, "-m", "scripts.smoke_mcp"], 45)
    else:
        checks["real_mcp_smoke"] = {"status": "NOT CHECKED"}
    report["core_status"] = "PASS" if all(c["status"] == "PASS" for c in checks.values()) else "FAIL"
    return report


def main():
    argparse.ArgumentParser(description=__doc__).parse_args()
    report = diagnose()
    print(json.dumps(report, indent=2))
    return 0 if report["core_status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
