"""Minimal MCP server exposing two simple tools over stdio."""

from mcp.server import MCPServer

mcp = MCPServer("MinimalBlock6Server")


@mcp.tool()
def greet(name: str) -> str:
    """Return a greeting message for the given name."""
    return f"Hello, {name}!"


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two integers and return the result."""
    return a + b


if __name__ == "__main__":
    mcp.run()
