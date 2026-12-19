"""Register only the tools for this checkpoint."""
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from fresh_imports import refresh_project_modules
refresh_project_modules()
import functions
from schemas import GroupData, LearningGain

mcp = MCPServer("Research Data Analyst")

@mcp.tool(structured_output=True)
def get_group_data(group: str) -> GroupData:
    """Retrieve synthetic records with a gain in points for each pair."""
    try:
        return functions.get_group_data(group)
    except ValueError as error:
        raise ToolError(str(error)) from None


@mcp.tool(structured_output=True)
def calculate_learning_gain(group: str) -> LearningGain:
    """Return the sum and mean of paired score gains in points."""
    try:
        return functions.calculate_learning_gain(group)
    except ValueError as error:
        raise ToolError(str(error)) from None


if __name__ == "__main__":
    mcp.run(transport="stdio")
