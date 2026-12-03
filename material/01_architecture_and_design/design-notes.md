# Design Notes

There are many ways to build the Travel Concierge.

One possible design is to use:

- Deep Agents for the Travel Concierge.
- Four independent A2A agents.
- An internal subagent to review the travel plan.
- MCP to access travel information.
- SQLite to store travel data.
- Python functions to search data and calculate costs.

![Example architecture](../img/phase01-architecture.svg)

## Tips

- Use an LLM when the task requires reasoning.
- Use Python for calculations and database searches.
- Reuse code from earlier course activities.
- Test each component before connecting it to other components.
- Limit the number of calls to the LLM.
- Give agents access only to the tools they need.

This is only an example. Your group can choose a different design.

Choose a simple design that you have time to build and test.