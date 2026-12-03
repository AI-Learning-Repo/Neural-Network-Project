# Phase 03 — MCP Integration

## Goal

Use MCP to give an agent access to tools or data.

## Your tasks

1. Create an MCP server with at least one useful travel tool.
2. Connect to the server using an MCP client.
3. Use the MCP tool in your Travel Concierge application.
4. Validate tool inputs and handle errors.
5. Test the tool with valid and invalid requests.

## Design choices

Your group decides:

- Which agent uses MCP.
- Which tools the MCP server provides.
- How the tools access travel data.

For example, the Hotel Agent could use an MCP tool to search the SQLite database for available hotels.

You do not need a separate MCP server for every agent.

## Checkpoint

You should be able to demonstrate that:

- The MCP client discovers and calls a tool.
- The tool returns correct information.
- Your application uses the returned information.
- Invalid requests are handled safely.

## Resources

Use the MCP starter files and examples from earlier course activities.

Adapt the examples to your own architecture.