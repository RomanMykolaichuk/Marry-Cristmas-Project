"""Exercise the real reference server without a model or network service."""
import asyncio
import json
import math

from reference.client import create_client


async def main() -> None:
    async with asyncio.timeout(30):
        async with create_client() as client:
            tools = await client.list_tools()
            names = sorted(tool.name for tool in tools.tools)
            print("Discovered:", ", ".join(names))
            assert names == ["calculate_learning_gain", "compare_groups", "get_group_data"]
            requests = [
                ("get_group_data", {"group": "A"}, "count", 5),
                ("calculate_learning_gain", {"group": "A"}, "mean_gain", 22.0),
                ("calculate_learning_gain", {"group": "B"}, "mean_gain", 7.8),
                ("compare_groups", {"group_a": "A", "group_b": "B"}, "difference", 14.2),
            ]
            for tool, args, field, expected in requests:
                result = await client.call_tool(tool, args)
                assert not result.is_error, result.content
                assert math.isclose(result.structured_content[field], expected, abs_tol=1e-9)
                print(tool, json.dumps(result.structured_content, ensure_ascii=False))
            invalid = await client.call_tool("get_group_data", {"group": "C"})
            assert invalid.is_error, "Invalid group must be rejected."
            print("Invalid group: correctly rejected")
    print("PASS: real stdio protocol, discovery, four valid calls and one rejected call.")


if __name__ == "__main__":
    asyncio.run(main())
