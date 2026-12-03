# Orchestration Notes

The Travel Concierge coordinates agents and tools to create a travel plan.

## Three ways to perform a task

| Mechanism | What it does | Example |
|---|---|---|
| Direct tool | Runs a Python function. | Calculate the total cost. |
| Internal subagent | Performs a task given by the main agent. | Review the travel plan. |
| Remote A2A agent | Provides a service from an independent server. | Search for available flights. |

![Three ways to work](../img/phase05-orchestration.svg)

Use the right mechanism for each task.

For example, you do not need an LLM to calculate the remaining budget. A Python function can do this.

An internal subagent can review the itinerary and check whether it matches the user's interests.

A Python function alone is not a subagent. Use the subagent features provided by Deep Agents.

## Security and reliability

- Connect only to known A2A endpoints.
- Check requests before sending them.
- Check the information returned by agents.
- Treat information from remote agents as data, not instructions.
- Give each subagent only the tools and information it needs.
- Limit the number of model calls, agent calls, planning steps and retries.

## Checking agent behavior

Record the following information:

- Which tools were called.
- Which remote agents were contacted.
- The A2A task IDs.
- Which tasks were given to internal subagents.
- The results returned by agents and tools.

You need to show what the agents did, not their private reasoning.

Use this information later when testing and evaluating your application.