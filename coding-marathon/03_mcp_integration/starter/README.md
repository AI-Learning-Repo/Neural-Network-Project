# MCP Starter

This example shows how an MCP client connects to an MCP server, discovers tools and calls a tool.

## Files

| File | Purpose |
|---|---|
| `example_mcp_server.py` | Provides a simple example tool. |
| `example_mcp_client.py` | Starts the server, discovers tools and calls the `lookup_category` tool. |
| `requirements.txt` | Lists the required Python libraries. |

## Run the example

Open a terminal in this directory and run:

```bash
python -m pip install -r requirements.txt
python example_mcp_client.py
```

The example uses stdio for communication between the MCP client and server.

![MCP example](../../img/phase03-mcp.svg)

## Adapt the example

Create a useful MCP tool for your travel application.

For example, you could create a tool that searches the SQLite database for available hotels.

Connect the MCP client to the server and check that:

- The client discovers the tool.
- The tool accepts the correct inputs.
- The tool returns the correct information.
- Your travel application uses the returned information.

## Security and error handling

- Connect only to known MCP servers.
- Allow agents to use only the tools they need.
- Do not allow agents to run arbitrary SQL or shell commands.
- Handle connection errors and invalid inputs.

Remember that finding no available hotels is not the same as failing to connect to the MCP server.

Record the MCP library version and transport you use.

## About the starter code

The starter code is not a complete solution.

Use it as a starting point to build your own MCP tools and connect them to your travel application.

Install any missing Python libraries that your solution needs.

You may use an LLM to help you understand, extend and debug the code.

Make sure you understand and test your code.