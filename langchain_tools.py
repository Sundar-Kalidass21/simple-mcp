import json
import subprocess
from langchain_core.tools import tool


@tool
def add_numbers(a: int, b: int) -> int:
    """
    Add two numbers using MCP server via MCP CLI (stdio).
    """
    cmd = [
        "uv", "run", "mcp",
        "call", "add",
        "--stdio-cmd",
        "uv run python mcp_server.py",
        "--json",
        json.dumps({"a": a, "b": b}),
    ]

    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        check=True,
    )

    return int(result.stdout.strip())
