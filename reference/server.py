"""Expose the reference functions via Model Context Protocol (MCP) v2."""
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

from reference import research
from reference.schemas import GroupData, LearningGain, GroupComparison

mcp = MCPServer("Academic Research Toolbox")


@mcp.tool(structured_output=True)
def get_group_data(group: str) -> GroupData:
    """Retrieve synthetic records for group A or B, including pre/post scores."""
    try:
        return research.get_group_data(group)
    except research.ResearchError as error:
        raise ToolError(str(error)) from None


@mcp.tool(structured_output=True)
def calculate_learning_gain(group: str) -> LearningGain:
    """Compute the mean paired score gain in points for group A or B."""
    try:
        return research.calculate_learning_gain(group)
    except research.ResearchError as error:
        raise ToolError(str(error)) from None


@mcp.tool(structured_output=True)
def compare_groups(group_a: str, group_b: str) -> GroupComparison:
    """Compare mean gains of distinct groups A and B; first minus second."""
    try:
        return research.compare_groups(group_a, group_b)
    except research.ResearchError as error:
        raise ToolError(str(error)) from None


if __name__ == "__main__":
    mcp.run(transport="stdio")
