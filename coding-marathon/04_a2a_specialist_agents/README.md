# Phase 04 — A2A Specialist Agents

## Goal

Build four independent specialist agents that communicate using the A2A protocol.

## Your tasks

1. Build the Flight, Hotel, Currency and Local Tours agents.
2. Create an Agent Card for each agent.
3. Give each agent its own skills and HTTP endpoint.
4. Connect each agent to the appropriate travel functions or MCP tools.
5. Handle A2A messages, tasks and artifacts.
6. Start each agent as an independent server.
7. Test each agent using an A2A client before connecting it to the Travel Concierge.

## Design choices

Your group decides:

- Which agents use an LLM.
- Which models to use, if a specialist agent needs an LLM.
- How to organize the agent implementations.
- Which agents use direct tools or MCP tools.

For example, the Currency Agent can use ordinary Python functions, while the Local Tours Agent can use an LLM to recommend activities based on the user's interests.

All four agents must communicate through A2A, regardless of how they are implemented.

Use A2A protocol 1.0 and A2A Python SDK 1.3.1 for compatibility with the earlier course activities.

## Checkpoint

You should be able to demonstrate that:

- Each agent runs independently.
- The A2A client discovers all four agents.
- Each Agent Card describes the correct skills.
- Each agent returns correct travel information.
- Invalid requests and unavailable options are handled correctly.

## Resources

Use the A2A starter files and the agent implementations from earlier course activities.

Adapt the Burger, Pizza and Dessert agents to your travel application. You do not need to build the A2A communication layer from scratch.