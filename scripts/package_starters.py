"""Build deterministic, standalone participant recovery archives (no secrets)."""
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "starters"
CASES = json.loads((SOURCE / "cases.json").read_text(encoding="utf-8"))
STAGES = ("ready", "one-tool", "two-tools", "ai-demo", "final-template")


def archive_names():
    return [f"downloads/starters/{case}-cp{i}-{stage}.zip"
            for case in CASES for i, stage in enumerate(STAGES)]


def online_paths():
    names = archive_names()
    return set(names + [name + ".sha256" for name in names])


def content(case, stage):
    spec = CASES[case]
    tools = spec["tools"]
    active = tools[:min(stage, 3)]
    checks = active if stage else tools
    result = {
        "functions.py": (SOURCE / case / "functions.py").read_bytes(),
        "schemas.py": (SOURCE / case / "schemas.py").read_bytes(),
        "data/" + spec["data"]: (ROOT / "web/data" / (spec["csv"] + ".csv")).read_bytes(),
        "requirements.txt": b"mcp==2.3.0\n" if stage else b"# CP0: Python standard library only\n",
        "expected.json": (json.dumps({"case":case,"checkpoint":stage,"checks":checks}, indent=2)+"\n").encode(),
    }
    for name in ("probe.py", "prepare.py", ".gitignore", "AGENTS.md", "fresh_imports.py"):
        result[name] = (SOURCE / "common" / name).read_bytes()
    result["PROMPTS.md"] = (SOURCE / case / "PROMPTS.md").read_bytes()
    for name in ("windows-py312.txt", "ubuntu-py312.txt"):
        result["locks/" + name] = (ROOT / "locks" / name).read_bytes()
    if stage:
        result["describe_tools.py"] = (SOURCE / "common" / "describe_tools.py").read_bytes()
        lines = ['"""Register only the tools for this checkpoint."""',
                 "from mcp.server import MCPServer",
                 "from mcp.server.mcpserver.exceptions import ToolError",
                 "from fresh_imports import refresh_project_modules",
                 "refresh_project_modules()",
                 "import functions", "from schemas import " + ", ".join(t["schema"] for t in active),
                 "", f'mcp = MCPServer("{spec["title"]}")', ""]
        for t in active:
            lines.extend(["@mcp.tool(structured_output=True)",
                          f'def {t["name"]}({t["signature"]}) -> {t["schema"]}:',
                          f'    """{t["description"]}"""', "    try:",
                          f'        return functions.{t["name"]}({t["args"]})',
                          "    except ValueError as error:", "        raise ToolError(str(error)) from None", "", ""])
        lines += ['if __name__ == "__main__":', '    mcp.run(transport="stdio")', ""]
        result["server.py"] = "\n".join(lines).encode()
    mission = [
        "Read the CSV and predict the result of each ordinary Python function. Inspect functions.py; run the plain checks. No MCP server is present yet.",
        "Read the first decorated function in server.py. Explain the argument, schema and output. Change its description and run the real probe again.",
        "Compare the two registered tools. Explain retrieval versus processing. In a separate working copy, try registering the third function before opening CP3.",
        "Check all three real tools. Optionally use VS Code with a local stdio entry pointing to this folder's virtual-environment interpreter and server.py. A model call is optional and must be observed separately.",
        "Personalise this project for your own academic question. Change permitted data or logic, independently predict results, add or update positive and negative tests, and document your own changes."
    ][stage]
    active_text = ", ".join(t["name"] for t in active) or "None (ordinary Python only)"
    setup_text = ("CP0 runs the standard-library probe directly, without creating a virtual environment or installing anything. "
                  "Repeat with py -3.12 probe.py (Windows) or python3.12 probe.py (Ubuntu)." if stage == 0 else
                  "The script creates .venv, installs the pinned MCP package with the verified constraints, checks dependencies and runs the probe. "
                  "Repeat with .venv/Scripts/python.exe probe.py (Windows) or .venv/bin/python probe.py (Ubuntu).")
    readme = f"""# {spec['title']} — CP{stage} {STAGES[stage]}

## Why
Turn an academic question into a small read-only, verifiable tool.
{spec['limit']}

## Start here
Extract this ZIP into a new folder (never overwrite your own work). Open that folder in VS Code if desired. Python 3.12 is required. CP0 needs no packages or network after extraction; CP1–CP4 require initial dependency access. No AI account, API key, GitHub login or port forwarding is needed to run the probe.

Windows PowerShell: `py -3.12 prepare.py`
Ubuntu: `python3.12 prepare.py`

{setup_text}

## What to do
{mission}

Registered MCP tools: {active_text}.
Inspect expected.json only after predicting the valid and invalid results. CP0 verifies ordinary functions; CP1–CP4 execute actual MCP standard input/output (stdio) requests through the SDK. A passing probe is not evidence of a model call.

## Files
- data/: synthetic data; use no sensitive data.
- functions.py: ordinary Python logic.
- schemas.py: output contracts.
- server.py (CP1+): MCP registration.
- expected.json and probe.py: repeatable checks, invalid input and recovery.
- describe_tools.py (CP1+): actual discovered tool names and descriptions.
- fresh_imports.py: clears only the two local generated module caches before loading current source; rapid edits cannot silently reuse stale bytecode.

## Guided development
Read AGENTS.md and PROMPTS.md for optional AI assistance. Day 2: adapt two tools in a personal CP2 copy. Day 4: continue that copy and register the third using CP3/CP4 as separate recovery references. No AI account required. Review each change and predict tests independently.

## Personal adaptation
{spec['adapt']}
Keep the supplied checkpoint unchanged as a backup. Make your own copy. Do not change tests simply to hide an incorrect result.

## Recovery and submission
If stuck, save your personal files and extract the matching checkpoint into a separate folder. Run prepare.py. Use Essential browser exercises if setup blocks learning. Submit your own source, permitted data, test evidence and run instructions privately; exclude .venv, secrets and logs. No remote publishing is required.
"""
    result["README.md"] = readme.encode("utf-8")
    if stage == 4:
        result["PROJECT-NOTES.md"] = b"""# My academic MCP project
- Academic question and intended user:
- Public/synthetic data and fields:
- Three read-only tool names, inputs and outputs:
- Personal changes from the starter:
- Independently predicted valid result:
- Invalid input and expected rejection:
- Actual probe result and version:
- Limitation:
- Reproducible setup and test commands:
- Optional model/remote evidence (only if observed):
"""
    return result


def build_starters(output):
    output = Path(output)
    for case in CASES:
        for stage, name in enumerate(STAGES):
            path = output / f"downloads/starters/{case}-cp{stage}-{name}.zip"
            path.parent.mkdir(parents=True, exist_ok=True)
            with ZipFile(path, "w") as archive:
                for filename, data in sorted(content(case, stage).items()):
                    info = ZipInfo(filename, date_time=(2026,12,12,0,0,0))
                    info.compress_type = ZIP_DEFLATED
                    info.external_attr = 0o644 << 16
                    archive.writestr(info, data)
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            path.with_suffix(".zip.sha256").write_text(digest+"  "+path.name+"\n", encoding="ascii")
