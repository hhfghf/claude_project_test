import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    params = StdioServerParameters(command="python3.10", args=["server.py"])

    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            print("可用工具:")
            for t in tools.tools:
                print(f"  - {t.name}: {t.description}")

            r1 = await session.call_tool("get_weather", {"city": "北京"})
            print("\nget_weather 结果:", r1.content[0].text)

            r2 = await session.call_tool("calculate", {"expression": "2+3*4"})
            print("calculate 结果:", r2.content[0].text)


if __name__ == "__main__":
    asyncio.run(main())
