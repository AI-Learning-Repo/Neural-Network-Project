# Phase 05 — Intelligent Orchestration

## Goal

Build a Travel Concierge using Deep Agents to coordinate tools, internal subagents and remote A2A agents.

## Your tasks

1. Create the Travel Concierge using Deep Agents.
2. Create tools to discover and communicate with the four A2A agents.
3. Allow the Travel Concierge to select agents based on their skills.
4. Create at least one internal subagent with a useful responsibility.
5. Use direct Python tools to check costs, dates and budgets.
6. Validate tool inputs, agent responses and service endpoints.
7. Set limits on retries, model calls and agent calls.
8. Record tool calls, agent selections and subagent delegation.

## Design choices

Your group decides:

- Which LLM and model provider to use.
- What responsibilities to give the internal subagent.
- Which tools each agent can use.
- How the Travel Concierge selects and coordinates agents.

For example, an internal subagent could review the itinerary and check whether it matches the user's interests.

Remember the difference between:

| Mechanism | Purpose |
|---|---|
| Direct tool | Performs a specific operation, such as calculating costs. |
| Internal subagent | Performs a task delegated by the main agent. |
| Remote A2A agent | Provides a specialist service through A2A. |

A Python function alone is not an internal subagent. Use Deep Agents to give a task to an internal subagent and receive its result.

Only allow connections to known A2A endpoints. Do not allow the LLM to choose arbitrary URLs.

## Checkpoint

You should be able to demonstrate that:

- The Travel Concierge discovers and selects suitable A2A agents.
- Direct tools perform calculations and checks correctly.
- An internal subagent receives a task and returns useful results.
- The Travel Concierge uses the returned information.
- Tool calls and agent interactions can be inspected.
- Errors are handled safely.

## Resources

Use the coordinator template, model factory and Deep Agents examples from earlier course activities.

Develop your own prompts, tools and coordination strategy.