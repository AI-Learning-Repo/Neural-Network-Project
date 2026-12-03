# Choosing Your LLM

Your group can choose which LLM to use in the Travel Concierge.

You can use a local model, a model provided through an online API, or a combination of models.

You do not need to pay for a model or use several different models to complete the coding marathon.

## Available options

You can explore the following models and providers.

| Model or provider | Where it runs |
|---|---|
| Qwen | Local computer or hosted service. |
| Gemini | Google API. |
| Groq | Hosted models through an API. |
| NVIDIA NIM | Local or hosted service, depending on the model. |
| Z.ai GLM | Local or hosted service, depending on the model. |

You can also choose another suitable model.

Check which models are available to you before making your decision.

## How to choose a model

Think about the following questions.

| Question | Why it matters |
|---|---|
| Can the model call tools? | The Travel Concierge needs to use tools and agents. |
| Can it understand complex requests? | Travel planning requires decisions and coordination. |
| Can it return structured results? | Your application needs to process the returned information. |
| Does it work with your framework? | The model must work with your agent implementation. |
| Is it fast enough? | Slow models may increase execution time. |
| Are there usage limits? | Your application may make many model calls. |
| Does it require payment? | Choose a model that fits your available resources. |
| Can your computer run it? | Local models need sufficient memory and computing power. |
| Where is the data processed? | Online providers may process information outside your computer. |

Choose a model that works for your application.

A larger model is not always necessary.

## Where do you need an LLM?

Not every task needs an LLM.

| Task | Possible implementation |
|---|---|
| Understand the user's travel request | LLM |
| Coordinate specialist agents | LLM |
| Review the travel plan | LLM or internal subagent |
| Search the database | Python and SQL |
| Calculate travel costs | Python |
| Convert currencies | Python |
| Check availability | Python |

A small model, such as a Qwen 2B model, may be useful for simple tasks such as extracting information or classifying requests.

More complex tasks, such as coordinating several agents, may need a more capable model.

Test the model before deciding where to use it.

![Model selection by task](../img/cm3-40-model-selection.svg)

## Set up and test your model

You can ask an LLM to help you configure your selected model.

Before connecting it to the complete application:

1. Check that the model is available.
2. Check the correct model name or ID.
3. Install the required Python libraries.
4. Configure your API key if needed.
5. Test a simple request.
6. Test a simple tool call.
7. Set limits on retries and waiting time.

Do not put API keys in prompts, source code or logs.

Use the supplied fictional travel data when working with online model providers.

## Changing models

Keep your model configuration separate from your agent code.

This makes it easier to change models without rewriting the application.

If you change your model or provider:

1. Update the model configuration.
2. Restart any affected specialist agents.
3. Create a new model instance for the Travel Concierge.
4. Retrieve the Agent Cards again.
5. Test the application.

The A2A communication should continue to work even when you change the model used inside an agent.

![Provider switching](../img/cm3-42-provider-switching.svg)

## Handling errors

Online models may have usage limits.

If a request fails:

- Read the error message.
- Check your API key and model name.
- Check your network connection.
- Check the provider's usage limits.
- Avoid retrying too many times.

A timeout does not always mean that you have reached the provider's usage limit.

When listing Gemini models, keep the SDK client open until all results have been received. You can use a Python context manager for this.

## Resources

### Qwen

- [Qwen3.5-2B model information](https://huggingface.co/Qwen/Qwen3.5-2B)

### Gemini

- [Gemini API documentation](https://ai.google.dev/gemini-api/docs)
- [Gemini usage limits](https://ai.google.dev/gemini-api/docs/rate-limits)

### Groq

- [Groq documentation](https://console.groq.com/docs)
- [Groq usage limits](https://console.groq.com/docs/rate-limits)

### Z.ai GLM

- [Exploring Z.ai GLM free access](https://mvalentsev.github.io/awesome-free-ai-coding/providers/zai-glm/)
- [Official Z.ai pricing](https://docs.z.ai/guides/overview/pricing)

### NVIDIA NIM

- [Exploring NVIDIA NIM free credits](https://klymentiev.com/blog/nvidia-nim-free-credits)
- [NVIDIA API catalog](https://build.nvidia.com/)

Model availability, pricing, usage limits and provider rules can change.

Some guides describe free access, but this may not always be available. Check the official provider documentation before choosing a model.

## Your decision

Record which model you selected and why.

Explain what worked well and what limitations you found.

Choose a model that helps you build a working application within the available time.