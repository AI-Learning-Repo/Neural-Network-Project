# Starter example: not a complete solution. Adapt and extend it.
# Install required or missing Python libraries and test before use.
"""Generic read-only example, not a travel service."""
from mcp.server.fastmcp import FastMCP
mcp = FastMCP('reference-catalogue')

@mcp.tool()
def lookup_category(category: str) -> list[str]:
    """Look up a category in a small fixed catalogue."""
    return {'museum':['art','history'], 'sightseeing':['walking']}.get(category.casefold(), [])

if __name__ == '__main__':
    mcp.run(transport='stdio')
