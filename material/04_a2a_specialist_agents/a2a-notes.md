# A2A Notes

## Independent agents

Each specialist agent runs as an independent server.

Each agent needs:

- An Agent Card.
- A description of its skills.
- Its own HTTP endpoint.
- An executor.
- Functions that perform its travel tasks.

You can reuse the same server code for different agents. However, each agent must have its own identity, skills and responsibilities.

![Independent services](../img/phase04-a2a.svg)

## Agent responsibilities

Each agent should return enough information for the Travel Concierge to make decisions.

| Agent | Information to return |
|---|---|
| Flight Agent | Available flights, return fares and flight schedules. |
| Hotel Agent | Available rooms, number of nights and total cost. |
| Currency Agent | Original amount, exchange rate and converted amount. |
| Local Tours Agent | Available activities, schedules and group costs. |

## How an A2A request works

1. The client discovers the agent using its Agent Card.
2. The client sends a message to the agent.
3. The executor receives the message and updates the task.
4. The executor calls the appropriate travel functions.
5. The agent returns the result as an artifact or reports a failure.

A completed task does not always mean that the travel information is correct. Check the returned information against your travel data.

## Testing your agents

Before connecting the agents to the Travel Concierge:

- Test each agent separately.
- Send valid and invalid requests.
- Check the returned information.
- Stop one agent and check that the other agents still work.
- Use new message IDs when testing after a server restart.

Use GET requests to retrieve Agent Cards and POST requests to exchange JSON-RPC messages.

All travel operations use simulated data. Do not make real bookings.