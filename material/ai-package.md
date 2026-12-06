# Overview of the AI Package

The AI Package includes two courses: Neural Networks and Neural Network Project. The courses cover neural network architectures, large language models (LLMs) and systems that use LLMs.

## 1. An adapted LLM stack

<img src="./img/01-extended-llm-stack.svg" width="50%">

*Figure 1. Adapted from the LLM stack presented in Stanford CS 329Z. The rectangular section and the course mapping are additions to the original diagram.*

The adapted diagram is based on the LLM stack presented in a lecture from [Stanford CS 329Z](https://cs329z.stanford.edu/). The original diagram has three layers:

- **LLM Engineering:** Understanding and building LLMs.
- **LLM Adaptation:** Adapting and extending LLMs for specific tasks.
- **LLM Applications:** Building applications and systems that use LLMs.

<img src="./img/02-llm-stack.png" width="50%">

*Figure 2. The original LLM stack presented in Stanford CS 329Z.*

In the adapted diagram, a rectangular section is added below the pyramid to represent general neural network topics. Neural networks cover a wider field than LLMs. For example, convolutional neural networks (CNNs) are also used in image processing.

The Neural Networks course covers general neural network topics and LLM architectures. The Neural Network Project course covers selected topics related to LLM adaptation and applications.

## 2. Topics covered in the two courses

![Curriculum overview](./img/03-curriculum.svg)

*Figure 3. Organisation of the topics covered in the two courses.*

Figure 3 presents the topics covered in the two courses. The topics are organised into five layers.

| Layer | Topics | Course |
| --- | --- | --- |
| Agentic AI Systems | Deep agents, multi-agent systems | Neural Network Project |
| Agent Engineering and Orchestration | Agents, subagents, Agent-to-Agent (A2A) protocol | Neural Network Project |
| LLM Augmentation and Integration | Retrieval-Augmented Generation (RAG), tools, Model Context Protocol (MCP) | Neural Network Project |
| LLM Architecture | Transformers, transformer-based LLMs | Neural Networks |
| Neural Network Foundations | MLP, DNN, CNN | Neural Networks |

The layers represent different technical topics. They do not indicate the importance or difficulty of the topics.

## 3. Relationship between the courses

| Neural Networks | Neural Network Project |
| --- | --- |
| Model-level focus | System-level focus |
| Neural network architectures | Systems that use LLMs |
| MLPs, DNNs, CNNs and transformers | LLM integration and agentic systems |
| Structure and operation of models | Design and integration of systems |

The Neural Network Project course uses concepts introduced in the Neural Networks course.

Retrieval-Augmented Generation (RAG) provides LLMs with information retrieved from external sources. Tool use and MCP allow models and agents to access external functions and data. Agents, subagents and A2A are topics related to task execution and communication between agents.

## 4. Scope and limitations

The diagrams provide a simplified view of the course topics and the LLM stack. Other areas of LLM engineering include large-scale training, optimisation and deployment. LLM adaptation can also include fine-tuning.

Some topics, such as RAG, can be placed in more than one layer. The organisation shown here is one possible way to group the topics.

## Conclusion

The Neural Networks course focuses on neural network architectures. The Neural Network Project course focuses on LLM integration and agentic systems.