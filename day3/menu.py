"""Fixed VS Code actions for the Day 3 instructor. Setup works without the MCP SDK."""
import argparse
import csv
import io
import os
import subprocess
import sys

from day3 import LAB, ROOT
from day3.lab import DATA, checkpoints
from day3.server import prepare_lab

VENV = ROOT / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
AGENT = {
    "direct": ("direct", "d"),
    **{prefix + key: (provider, key)
       for provider, prefix in (("ollama", "o"), ("groq", "g")) for key in "03412"},
}
LAB_ACTIONS = {
    "cp0_calc": ("CP0", "functions"), "cp0_test": ("CP0", "probe"),
    "cp1_list": ("CP1", "describe_tools"), "cp1_calls": ("CP1", "calls"), "cp1_test": ("CP1", "probe"),
    "cp2_list": ("CP2", "describe_tools"), "cp2_calc": ("CP2", "functions"), "cp2_test": ("CP2", "probe"),
    "r21_test": ("R21", "probe"),
    "cp3_list": ("CP3", "describe_tools"), "cp3_calls": ("CP3", "calls"), "cp3_test": ("CP3", "probe"),
    "cp4_list": ("CP4", "describe_tools"), "cp4_calls": ("CP4", "calls"), "cp4_test": ("CP4", "probe"),
}
TOOLS = ("check", "tests", "pull", "show", "plain")


def setup():
    if sys.version_info[:2] != (3, 12):
        raise ValueError("Use Python 3.12 and the Python Launcher on Windows.")
    # Make CP0 and the files for comparison available even if installation fails.
    prepare_lab(LAB)
    print("Ready under build/day3: CP0, CP1, CP2, CP3, CP4 and R21.", flush=True)

    # httpx requires this optional transport at import time on SOCKS networks.
    if any(key.lower() in ("all_proxy", "http_proxy", "https_proxy")
           and value.strip().lower().startswith(("socks5://", "socks5h://"))
           for key, value in os.environ.items()):
        if not (ROOT / ".venv").exists():
            subprocess.check_call([sys.executable, "-m", "venv", str(ROOT / ".venv")], cwd=ROOT)
        if VENV.is_file():
            subprocess.check_call([str(VENV), "-m", "pip", "install", "socksio==1.0.0"], cwd=ROOT)
    return subprocess.call([sys.executable, "scripts/setup_and_start.py", "--check-only"], cwd=ROOT)


def check_data(root):
    """Compare complete CSVs, without writing files or printing unexpected records."""
    failures = 0
    for name, files in checkpoints():
        path = root / name / DATA
        if not path.is_file():
            print(f"{name}: MISSING. Run D3 0 Setup.")
            failures += 1
            continue
        expected = list(csv.reader(io.StringIO(files[DATA].decode("utf-8-sig"))))
        with path.open(encoding="utf-8-sig", newline="") as stream:
            actual = list(csv.reader(stream))
        if actual == expected:
            print(f"{name}: OK (ID 1 post-test {expected[1][-1]})")
        else:
            failures += 1
            print(f"{name}: CHECK {name}/{DATA}")
            for i in range(max(len(actual), len(expected))):
                if actual[i:i+1] != expected[i:i+1]:
                    wanted = ",".join(expected[i]) if i < len(expected) else "end of file"
                    print(f"  line {i+1}: expected {wanted}")
    if not failures:
        print("PASS: all six data files match their starting versions.")
    return int(bool(failures))


def agent_args(action):
    from day3.agent import QUESTION, PROMPTS

    provider, key = AGENT[action]
    args = ["-m", "day3.agent", provider]
    if provider == "direct":
        return args
    if provider == "groq":
        args.append("--send-synthetic")
    args += ["--ask", QUESTION if key == "0" else PROMPTS[key]]
    if key == "0":
        args.append("--no-tools")
    return args


def run_lab(action):
    folder, program = LAB_ACTIONS[action]
    source = LAB / folder / (program + ".py")
    if program == "calls":
        return subprocess.call([str(VENV), "-m", "day3.show_calls", folder], cwd=ROOT)
    print(f"{folder} / {program}.py", flush=True)
    if program != "probe":
        return subprocess.call([str(VENV), str(source)], cwd=ROOT)
    result = subprocess.run([str(VENV), str(source)], cwd=ROOT, capture_output=True,
                            encoding="utf-8", errors="replace")
    print(result.stdout.strip())
    if result.returncode:
        print(result.stderr)
        print(f"FAIL: {folder} probe. Inspect the error above.")
        if folder == "R21" and "records: expected" in result.stderr:
            print("Mismatch in records. Check ID 1 against R21/expected.json.")
    return result.returncode


def invoke(action):
    if action == "setup":
        return setup()
    if action == "check":
        return check_data(LAB)
    if action in ("pull", "show"):
        return subprocess.call(["ollama", action, "llama3.2:3b"], cwd=ROOT)
    if action == "plain":
        source = LAB / "CP0/functions.py"
        if not source.is_file():
            prepare_lab(LAB)
        return subprocess.call([sys.executable, str(source)], cwd=ROOT)
    if not VENV.is_file():
        raise ValueError("Choose Terminal > Run Task > D3 0 Setup first.")
    if action == "tests":
        return subprocess.call([str(VENV), "-m", "pytest", "-q", "tests/test_day3_agent.py"], cwd=ROOT)
    if action in AGENT:
        return subprocess.call([str(VENV), *agent_args(action)], cwd=ROOT)
    return run_lab(action)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["setup", *AGENT, *LAB_ACTIONS, *TOOLS])
    try:
        raise SystemExit(invoke(parser.parse_args().action))
    except FileNotFoundError as exc:
        raise SystemExit(f"Missing program or file: {exc.filename}") from None
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        raise SystemExit(str(exc)) from None
