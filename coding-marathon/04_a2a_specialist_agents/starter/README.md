# A2A Starter

This example shows how to build an A2A server and communicate with it using an A2A client.

## Files

| File or folder | Purpose |
|---|---|
| `server_template/` | Contains an example agent, Agent Card, executor and server. |
| `server_template/requirements-colab.txt` | Lists the required Python libraries. |
| `test_agent.py` | Discovers the agent, sends a message and checks the returned task and artifact. |

## Run the example

Open a terminal in this directory.

Install the required libraries and start the server:

```bash
python -m pip install -r server_template/requirements-colab.txt
python server_template --port 12001
```

Open a second terminal in the same directory and run:

```bash
python test_agent.py --port 12001
```

The client discovers the agent, sends a request and receives an example response.

The example uses:

- A2A protocol 1.0.
- A2A Python SDK 1.3.1.
- JSON-RPC over HTTP.

Task cancellation is not implemented in this example.

## Adapt the example

Use the server template to build your four specialist agents.

Replace the example response with your own travel search or calculation functions.

You can use the following ports:

| Agent | Port |
|---|---:|
| Flight Agent | 12001 |
| Hotel Agent | 12002 |
| Currency Agent | 12003 |
| Local Tours Agent | 12004 |

Give each agent its own Agent Card, skills and endpoint.

![Independent services](../../img/phase04-a2a.svg)

Test each agent separately before connecting it to the Travel Concierge.

Stop the servers when you finish working.

## About the starter code

The starter code is not a complete solution.

Use it as a starting point to build your own specialist agents.

Install any missing Python libraries that your solution needs.

You may use an LLM to help you understand, extend and debug the code.

Make sure you understand and test your code.