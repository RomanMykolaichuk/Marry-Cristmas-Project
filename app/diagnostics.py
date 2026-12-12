"""Read-only reference diagnostics; no external services or secrets."""
import asyncio
from reference import research
from reference.client import create_client
from app import providers

EXPECTED = {"calculate_learning_gain", "compare_groups", "get_group_data"}


def row(name, status, detail):
    return {"check": name, "status": status, "detail": detail}


async def reference_checks():
    checks = []
    try:
        records = research.load_records()
        valid = len(records) == 10 and all(sum(r["group"] == g for r in records) == 5 for g in ("A", "B"))
        checks.append(row("Synthetic dataset", "PASS" if valid else "FAIL",
                          "Ten records, two groups." if valid else "Reference dataset differs from the expected fixture."))
    except Exception:
        checks.append(row("Synthetic dataset", "FAIL", "Dataset missing or invalid."))
    checks.append(row("MCP discovery", "NOT CHECKED", "Discovery did not complete."))
    checks.append(row("Reference calculation", "NOT CHECKED", "Calculation did not complete."))
    checks.append(row("Invalid input and recovery", "NOT CHECKED", "Recovery did not complete."))
    try:
        async with asyncio.timeout(30):
            async with create_client() as client:
                listed = await client.list_tools()
                names = {tool.name for tool in listed.tools}
                valid = names == EXPECTED
                checks[1] = row("MCP discovery", "PASS" if valid else "FAIL",
                                "Three real tools discovered." if valid else "Unexpected reference tool set.")
                if valid:
                    result = await client.call_tool("compare_groups", {"group_a": "A", "group_b": "B"})
                    values = result.structured_content or {}
                    valid = not result.is_error and all(values.get(k) == v for k, v in
                        {"mean_gain_a": 22.0, "mean_gain_b": 7.8, "difference": 14.2}.items())
                    checks[2] = row("Reference calculation", "PASS" if valid else "FAIL",
                                    "A=22.0, B=7.8, difference=14.2." if valid else "Unexpected MCP result.")
                    bad = await client.call_tool("get_group_data", {"group": "C"})
                    good = await client.call_tool("get_group_data", {"group": "A"})
                    valid = bad.is_error and not good.is_error and (good.structured_content or {}).get("count") == 5
                    checks[3] = row("Invalid input and recovery", "PASS" if valid else "FAIL",
                                    "C rejected; subsequent A returned five records." if valid else "Rejection or recovery failed.")
    except Exception:
        # Preserve completed checks; never copy raw exception messages into a shareable report.
        for i in range(1, 4):
            if checks[i]["status"] == "NOT CHECKED":
                checks[i] = row(checks[i]["check"], "FAIL", "Local MCP session failed or timed out.")
                break
        else:
            checks.append(row("MCP session close", "FAIL", "Local session did not close cleanly."))
    config = providers.availability()
    return {"core_status": "PASS" if all(c["status"] == "PASS" for c in checks) else "FAIL",
            "checks": checks, "providers": {p: {"configured": info["configured"],
            "live_status": "NOT CHECKED"} for p, info in config.items()},
            "note": "Reference-only diagnostic; no model requests or credentials. Browser usability and live providers require separate checks."}
