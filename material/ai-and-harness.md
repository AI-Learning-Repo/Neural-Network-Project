# LLMs and AI Harnesses

An AI system based on a large language model (LLM) includes the model and the software around it. The model and the surrounding software have different roles in the system.

The term *AI harness* refers to the software that manages how one or more AI models are used within a system.

## 1. Pre-training, post-training and harness

In his article [Pre-training is (still) not plateauing](https://sebastianraschka.com/blog/2026/pretraining-is-still-not-plateauing.html), Sebastian Raschka describes three parts of AI development:

- **Pre-training:** The model learns knowledge and patterns from training data.
- **Post-training:** The model learns to use its knowledge more effectively through methods such as supervised fine-tuning (SFT) and reinforcement learning with verifiable rewards (RLVR).
- **Harness:** The surrounding software allows the model to apply its knowledge in different tasks.

| Component | Main role |
| --- | --- |
| Pre-training | Learning knowledge and patterns |
| Post-training | Learning how to use knowledge |
| Harness | Applying knowledge in tasks |

Pre-training and post-training change the model's parameters. The harness operates around the trained model and does not normally change its parameters.

<img src="./img/model-and-system-development.svg" width="50%">

*Model development and the use of a trained LLM within an AI harness.*

<!-- ![Model and system development](./img/model-and-system-development.svg) -->

## 2. The role of the AI harness

In the interview [Why an AI Harness May Matter More Than the Latest Model](https://www.schneier.com/news/archives/2026/07/why-an-ai-harness-may-matter-more-than-the-latest-model.html), Bruce Schneier discusses the role of the software around AI models.

An AI harness can manage:

- Prompts and context
- Model outputs
- Access to external tools and data
- Safety rules and restrictions
- Coordination between multiple models
- Selection of models for different tasks

The performance of an AI system depends on both the model and the design of the harness.

The same LLM can be used in different harnesses. A harness can also use different LLMs depending on the task.

## 3. A model without access to external tools

<img src="./img/ai-before-mcp.png" width="50%">

*Figure 1. Illustration of an AI model without access to external systems. Source: [MCP Security Fundamentals Course – AI before MCP](https://youtu.be/gYXLRMycVMk?t=454).*

The illustration uses Einstein as a metaphor for an AI model with knowledge but without access to external tools and resources.

The model may have knowledge about a topic, but it does not automatically have access to:

- Application programming interfaces (APIs)
- Databases
- Applications
- Files

The surrounding software can provide access to these resources.

The Model Context Protocol (MCP) provides a standard way for AI applications to connect to external tools and data sources.

MCP is one way to provide these connections. AI systems could also use external tools and data before MCP through APIs and other integration methods.

## 4. Model-level and system-level development

| Model level | System level |
| --- | --- |
| LLM | AI harness |
| Pre-training | Context management |
| Post-training | Tool use and integration |
| Model parameters | System components |
| Model capabilities | Task execution |
| Model development | System development |

Model-level development focuses on the model itself. System-level development focuses on how the model is used with other software components.

## 5. Relationship to the AI Package

The two courses in the AI Package cover selected topics at the model and system levels.

| Course | Focus |
| --- | --- |
| Neural Networks | Neural network architectures and LLMs |
| Neural Network Project | LLM integration, RAG, tools, MCP and agentic systems |

The Neural Networks course covers topics related to the structure and operation of models.

The Neural Network Project course covers topics related to the software and systems that use these models.


## References

1. Sebastian Raschka. [Pre-training is (still) not plateauing](https://sebastianraschka.com/blog/2026/pretraining-is-still-not-plateauing.html).
2. Bruce Schneier. [Why an AI Harness May Matter More Than the Latest Model](https://www.schneier.com/news/archives/2026/07/why-an-ai-harness-may-matter-more-than-the-latest-model.html).
3. [MCP Security Fundamentals Course – AI before MCP](https://youtu.be/gYXLRMycVMk?t=454).


