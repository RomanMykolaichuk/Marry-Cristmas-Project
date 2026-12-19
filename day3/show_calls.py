"""Instructor aid. Show real local stdio requests and responses, with no LLM."""
import argparse
import asyncio
import sys

from mcp import Client, StdioServerParameters

from day3 import LAB


async def show(cp):
    path = LAB / cp
    if not (path / "server.py").is_file():
        raise SystemExit("Run D3 0 Setup to create the checkpoint folders.")
    params = StdioServerParameters(command=sys.executable, args=["server.py"], cwd=str(path))
    if cp == "CP1":
        name = "get_group_data"
        requests = [({"group": g}, g == "C") for g in ("A", "C", "A")]
        fields = ("group", "count")
    else:
        name = "compare_groups"
        requests = [({"group_a": a, "group_b": b}, a == b)
                    for a, b in (("A", "B"), ("A", "A"), ("A", "B"), ("B", "A"))]
        fields = ("mean_gain_a", "mean_gain_b", "difference", "unit")
    print(f"REAL MCP | {cp} | temporary stdio server | no model")
    async with asyncio.timeout(45), Client(params) as client:
        print("tools/list:", ", ".join(t.name for t in (await client.list_tools()).tools))
        for args, reject in requests:
            print("tools/call:", name, args, flush=True)
            result = await client.call_tool(name, args)
            if result.is_error:
                print("  REJECTED", " ".join(getattr(b, "text", "") for b in result.content)[:180])
            else:
                print("  RETURNED", {key: result.structured_content[key] for key in fields})
            if bool(result.is_error) != reject:
                raise SystemExit("Unexpected result. Check this input and the server.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkpoint", choices=["CP1", "CP3", "CP4"])
    asyncio.run(show(parser.parse_args().checkpoint))
