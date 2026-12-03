# Starter example: not a complete solution. Adapt and extend it.
# Install required or missing Python libraries and test before use.
import asyncio, sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    server = StdioServerParameters(command=sys.executable, args=[str(Path(__file__).with_name('example_mcp_server.py'))])
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            print(await session.list_tools())
            result = await session.call_tool('lookup_category', {'category':'museum'})
            print(result)
            if result.isError:
                raise RuntimeError('Tool failed')

if __name__ == '__main__':
    asyncio.run(main())
