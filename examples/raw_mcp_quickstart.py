"""Connect to the Dynamic Feed keyless remote MCP server and call one tool.

Tested live against https://dynamicfeed.ai/mcp (server "Dynamic Feed", 91 tools).
No API key, no auth, no local install of the server.

    pip install "mcp>=1.28"
    python examples/raw_mcp_quickstart.py
"""
import asyncio

from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

URL = "https://dynamicfeed.ai/mcp"  # keyless


async def main():
    async with streamablehttp_client(URL) as (read, write, _get_session_id):
        async with ClientSession(read, write) as session:
            info = await session.initialize()
            print("connected to:", info.serverInfo.name, info.serverInfo.version)

            tools = await session.list_tools()
            print(f"{len(tools.tools)} tools, e.g.:", [t.name for t in tools.tools][:5])

            result = await session.call_tool("current_weather", arguments={"city": "Sydney"})
            for block in result.content:
                if block.type == "text":
                    print(block.text)  # Ed25519-signed, provenance-stamped JSON


if __name__ == "__main__":
    asyncio.run(main())
