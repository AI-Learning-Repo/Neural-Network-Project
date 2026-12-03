# Phase 01 — Architecture and Design

## Goal

Design your Travel Concierge application before you start building it.

## Your tasks

1. Identify the main requirements of the travel application.
2. Define the responsibilities of the Travel Concierge and the four specialist agents.
3. Decide where to use direct tools, MCP, A2A and internal subagents.
4. Decide how the agents access and use the SQLite database.
5. Draw a block diagram showing the components and how they communicate.
6. Identify possible security risks and plan how to test your application.

## Design choices

Your group decides:

- Which agents need an LLM and which can use Python functions.
- Which LLM to use with Deep Agents.
- Whether to use one database or separate databases.
- Whether agents work sequentially or in parallel.
- Where to use MCP and internal subagents.

Use Deep Agents for the Travel Concierge. You can use ordinary Python functions for the four specialist agents. Each specialist still runs as an independent A2A service.

Use Deep Agents for the Travel Concierge and its internal subagents. You do not need to learn another agent framework.

Your application should include SQLite, direct tools, MCP, four independent A2A specialist agents and at least one internal subagent. These components are part of the project. Your group decides how to organize them, which LLM to use and where to use MCP.

You do not need to use multiple models or additional frameworks. Choose a simple architecture that meets your needs.

## Checkpoint

You should be able to demonstrate that:

- Your architecture diagram shows the main components and their connections.
- Each agent has a clear responsibility.
- You can explain your technology and model choices.
- You have identified security risks and planned your tests.

## Resources

Use the architecture diagrams, design decisions template and examples from earlier course activities.

Use an LLM to explore design alternatives and identify unnecessary complexity. Your group makes the final design decisions.