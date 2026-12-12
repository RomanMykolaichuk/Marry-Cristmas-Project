"""Capture actual direct MCP evidence; never simulate a model response.

Run from the repository root: python -m scripts.capture_demo
Writes a local, ignored JSON file. No model requests or credentials.
"""
import asyncio
import json
from datetime import datetime, timezone
from pathlib import Path
from reference.client import create_client
from scripts.diagnose import revision

ROOT = Path(__file__).resolve().parents[1]


async def capture():
    observations = []
    passed = True
    try:
        async with asyncio.timeout(30):
            async with create_client() as client:
                listed = await client.list_tools()
                names = sorted(t.name for t in listed.tools)
                ok = names == ["calculate_learning_gain", "compare_groups", "get_group_data"]
                observations.append({"method": "tools/list", "names": names, "status": "PASS" if ok else "FAIL"})
                passed &= ok
                for name, args, field, expected in [
                    ("compare_groups", {"group_a": "A", "group_b": "B"}, "difference", 14.2),
                    ("get_group_data", {"group": "C"}, None, None),
                    ("get_group_data", {"group": "A"}, "count", 5),
                ]:
                    result = await client.call_tool(name, args)
                    actual = result.structured_content
                    ok = result.is_error if field is None else not result.is_error and (actual or {}).get(field) == expected
                    entry = {"method": "tools/call", "name": name, "arguments": args, "is_error": result.is_error,
                             "status": "PASS" if ok else "FAIL"}
                    if not result.is_error:
                        entry["structured_result"] = actual
                    else:
                        entry["error"] = "Server rejected the request."
                    observations.append(entry)
                    passed &= ok
    except Exception:
        passed = False
        observations.append({"status": "FAIL", "error": "Local MCP session failed or timed out."})
    return {"format": "mcp3-recorded-direct-v1", "origin": "recorded real local MCP stdio execution",
            "captured_at": datetime.now(timezone.utc).isoformat(), "commit": revision(),
            "status": "PASS" if passed else "FAIL", "model_execution": "NOT CHECKED", "observations": observations}


def main():
    report = asyncio.run(capture())
    directory = ROOT / "evidence.local"
    directory.mkdir(exist_ok=True)
    path = directory / "s8-direct.json"
    path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(report["status"] + ": evidence.local/s8-direct.json (actual direct execution; no model tested)")
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
