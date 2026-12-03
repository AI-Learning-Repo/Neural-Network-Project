# Deep Agents Starter

The starter files show how to configure an LLM, create a direct tool and use an internal subagent with Deep Agents. Use Deep Agents for your Travel Concierge and its internal subagents.

## Files

| File | Purpose |
|---|---|
| `model_factory.py` | Creates a model using Gemini or Groq. |
| `coordinator_template.py` | Shows how to use a direct calculation tool and an internal reviewer subagent. |
| `requirements.txt` | Lists the required Python libraries. |

## Set up

Open a terminal in this directory and run:

```bash
python -m pip install -r requirements.txt
```

Choose your model provider and configure the required API key.

| Provider | Environment variable |
|---|---|
| Gemini | `GEMINI_API_KEY` |
| Groq | `GROQ_API_KEY` |

Choose a model that is available to you.

Do not put API keys in your source code or logs.

Record the Python library versions and model you use.

## Adapt the example

Use the starter files to build your Travel Concierge.

You need to:

1. Configure your LLM.
2. Write instructions for the Travel Concierge.
3. Add direct tools for travel calculations and checks.
4. Create an internal subagent with a useful responsibility.
5. Add tools to discover and communicate with remote A2A agents.
6. Create a script or notebook to run your Travel Concierge.

![Three ways to work](../../img/phase05-orchestration.svg)

Start with a simple tool call. Test it before adding more tools and agents.

## Security

Deep Agents may provide built-in tools and access to files.

Before processing user requests:

- Check which built-in tools are enabled.
- Disable tools that your application does not need.
- Restrict access to files and storage.
- Check which files and storage the backend can access.
- Limit the number of calls and retries.

## About the starter code

The starter code is not a complete solution.

The supplied Python files are examples that you can import into your application. They are not a complete runnable Travel Concierge.

Use them as a starting point to build your own application.

Install any missing Python libraries that your solution needs.

You may use an LLM to help you understand, extend and debug the code.

Make sure you understand and test your code.