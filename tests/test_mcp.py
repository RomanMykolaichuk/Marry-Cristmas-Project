"""Test actual standard input/output (stdio) subprocess protocol calls."""
import asyncio

import pytest

from reference.client import create_client
from scripts.smoke_mcp import main


def test_real_protocol_smoke():
    asyncio.run(main())


def test_protocol_errors_and_recovery():
    async def check():
        async with asyncio.timeout(30):
            async with create_client() as client:
                for args in ({"group": "C"}, {"group": "../private"}):
                    result = await client.call_tool("get_group_data", args)
                    assert result.is_error
                    assert any("Choose A or B" in getattr(block, "text", "") for block in result.content)
                same = await client.call_tool("compare_groups", {"group_a": "A", "group_b": "A"})
                assert same.is_error
                unknown = await client.call_tool("read_file", {"path": "anything"})
                assert unknown.is_error
                valid = await client.call_tool("calculate_learning_gain", {"group": "B"})
                assert not valid.is_error
                assert valid.structured_content["mean_gain"] == pytest.approx(7.8)
    asyncio.run(check())


def test_discovery_schema():
    async def check():
        async with asyncio.timeout(30):
            async with create_client() as client:
                listed = await client.list_tools()
                by_name = {tool.name: tool for tool in listed.tools}
                assert set(by_name) == {"get_group_data", "calculate_learning_gain", "compare_groups"}
                assert set(by_name["compare_groups"].input_schema["required"]) == {"group_a", "group_b"}
                for tool in by_name.values():
                    assert tool.description
                    assert tool.output_schema is not None
                    assert tool.output_schema["type"] == "object"
                    assert "path" not in tool.input_schema["properties"]
    asyncio.run(check())
