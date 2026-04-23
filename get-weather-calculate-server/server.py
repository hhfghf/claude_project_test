import asyncio
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

app = Server("my-local-server")


@app.list_tools()
async def list_tools() -> list[Tool]:
    return [
        Tool(
            name="get_weather",
            description="获取指定城市的天气信息（模拟）",
            inputSchema={
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "城市名称"}
                },
                "required": ["city"],
            },
        ),
        Tool(
            name="calculate",
            description="执行简单数学计算",
            inputSchema={
                "type": "object",
                "properties": {
                    "expression": {"type": "string", "description": "数学表达式，如 2+3*4"}
                },
                "required": ["expression"],
            },
        ),
    ]


@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    if name == "get_weather":
        city = arguments["city"]
        result = f"{city} 今天晴，气温 22°C，湿度 60%"
        return [TextContent(type="text", text=result)]

    if name == "calculate":
        expr = arguments["expression"]
        try:
            allowed = set("0123456789+-*/(). ")
            if not set(expr) <= allowed:
                raise ValueError("包含非法字符")
            value = eval(expr, {"__builtins__": {}}, {})
            return [TextContent(type="text", text=f"{expr} = {value}")]
        except Exception as e:
            return [TextContent(type="text", text=f"计算错误: {e}")]

    return [TextContent(type="text", text=f"未知工具: {name}")]


async def main():
    async with stdio_server() as (read_stream, write_stream):
        await app.run(read_stream, write_stream, app.create_initialization_options())


if __name__ == "__main__":
    asyncio.run(main())
