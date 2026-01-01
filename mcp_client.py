from mcp.client.session import ClientSession
from mcp.client.stdio import stdio_client
from mcp.client.server_config import ServerConfig   # ✅ CORRECT IMPORT


async def call_add(a: int, b: int) -> int:
    server = ServerConfig(
        command="uv",
        args=["run", "python", "mcp_server.py"],
    )

    async with stdio_client(server) as transport:
        async with ClientSession(transport) as session:
            return await session.call_tool(
                name="add",
                arguments={"a": a, "b": b},
            )
