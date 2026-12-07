# **Course Recap: Answers**


### **1. LLMs, agents and agent loops**

**1. What is the difference between an LLM and an AI agent?**

An LLM is a model that processes inputs and generates outputs. An AI agent is a system that uses a model to interpret a goal, select actions, use tools, observe results and continue working towards the goal. The LLM is one component of the agent.

**2. Can an LLM access external data and execute Python functions on its own?**

No. External capabilities must be provided through the surrounding application. The LLM can generate a request to use a function, but application code is responsible for executing it.

**3. What is an agent loop, and why is it needed?**

An agent loop is a repeated process in which the model requests an action, the application executes the action, and the result is returned to the model. The process continues until a final answer or another stopping condition is reached.

**4. How can an agent loop be implemented using plain Python without an agent framework?**

Python manages the conversation, sends requests to the model, identifies tool requests, validates arguments, executes permitted functions and returns results to the model. A loop controls repeated interactions and stopping conditions.

**5. How does LangChain's&#x20;**`create_agent()`**&#x20;simplify the implementation of an agent loop?**

It manages much of the repeated interaction between the model and tools. It handles messages, tool execution and the return of tool results. The application still needs appropriate tools, permissions and evaluation.

**6. What is the difference between running an LLM locally and using a hosted model through GroqCloud?**

A local LLM runs on the hardware available to the application, such as a Colab GPU. A hosted LLM runs on the provider's infrastructure and is accessed through an API. The underlying application tools can remain the same.

**7. Does changing the LLM require changing the underlying tools?**

Not necessarily. The same tools can be used with different compatible models. However, the model integration, tool-call format and parsing logic may need to change.

### **2. Tools and tool calling**

**8. What is a tool in the context of an LLM application?**

A tool is an operation that is made available to a model-powered application through a defined interface. Examples include database searches, calculations, weather lookups and document retrieval.

**9. What information is included in a tool contract?**

A tool contract normally includes a name, description, input schema and expected return structure. Execution policies may also define permissions and restrictions.

**10. How can a regular Python function become a tool available to an LLM?**

The function is associated with a name, description and argument schema. The tool definition is provided to the model, while application code maps model-generated requests to the corresponding Python function.

**11. What is the purpose of the LangChain&#x20;**`@tool`**&#x20;decorator?**

The decorator converts a Python function into a LangChain tool object. It provides a standard interface containing tool metadata, an argument schema and execution methods.

**12. What is the role of type hints, docstrings and Pydantic in tool definitions?**

Type hints describe expected argument types. Docstrings describe the purpose of a function. Pydantic defines and validates data structures and additional constraints.

**13. What is the difference between registering a tool, requesting a tool call and executing a tool?**

- Registering makes a tool available.
- Requesting a tool call identifies an operation and its arguments.
- Executing performs the actual operation.

A tool request alone does not mean that the operation has been executed.

**14. Why is it important to test tools independently before connecting them to an LLM?**

Independent testing verifies that the underlying functions work correctly. It also makes it easier to distinguish function errors from errors in model decisions.

**15. How can an existing agent be extended with additional capabilities without fine-tuning the model?**

Additional functions can be implemented, tested, registered and exposed as tools. The model can then request these operations without changing its weights.

**16. Why are stopping conditions important in an agent loop?**

Stopping conditions prevent unnecessary execution, repeated tool calls and infinite loops. They also help control resource usage, cost and execution time.

### **3. Wrapping APIs into tools**

**17. What is an API, and how does it differ from an LLM tool?**

An API defines how software communicates with another system or service. An LLM tool exposes an operation through a structured interface that a model can request. A tool may use an API internally.

**18. Why is an external API call placed inside a Python function?**

A function makes the API request reusable. It can hide implementation details, handle errors, validate arguments and return only the required information.

**19. What are the steps involved in converting an external API into an LLM tool?**

1. Understand and test the API request.
2. Place the request inside a Python function.
3. Test the function independently.
4. Define the tool name, description and schema.
5. Register the tool.
6. Connect the tool to the model.
7. Evaluate tool selection and execution.

**20. Why might answering a question about the weather and local time in a city require multiple tool calls?**

A geocoding tool may first be needed to obtain the city's coordinates and timezone. The weather tool can use the coordinates, while the time tool uses the timezone. Some tool calls therefore depend on the results of earlier calls.

**21. What is the difference between an API execution error and an incorrect tool selection?**

An API execution error occurs when an API request fails. An incorrect tool selection occurs when the model chooses an unsuitable operation for the task.

**22. How can the accuracy of an answer based on dynamic API data be evaluated?**

The final answer should be compared with the actual API results recorded during the same execution. This is important because information such as weather and local time changes.

### **4. Model Context Protocol (MCP)**

**23. What integration problem does MCP address?**

Without a common protocol, applications may require a separate integration for each tool provider. MCP provides a standard interface for discovering and accessing external capabilities.

**24. What is the difference between MCP and a conventional API?**

A conventional API provides an interface to a particular service. MCP provides a common protocol for discovering and accessing capabilities across different providers. An MCP server can use conventional APIs internally.

**25. What are the main benefits of using MCP?**

MCP supports reusable integrations, capability discovery, structured communication, interoperability and separation between capability providers and consuming applications.

**26. What is the difference between an MCP host, an MCP client and an MCP server?**

| Component  | Responsibility                                                     |
| ---------- | ------------------------------------------------------------------ |
| MCP host   | Coordinates the application, context, connections and permissions. |
| MCP client | Communicates with an MCP server.                                   |
| MCP server | Exposes and implements capabilities.                               |

**27. What are the three main types of capabilities that an MCP server can expose?**

- **Tools:** Operations that can be executed.
- **Resources:** Information that can be retrieved.
- **Prompts:** Reusable message templates.

**28. What is the difference between tool discovery and tool invocation?**

Tool discovery retrieves information about available tools and their schemas. Tool invocation requests the execution of a specific tool using concrete arguments.

**29. Does MCP require an LLM or LangChain?**

No. An MCP client can discover and invoke server capabilities directly using ordinary Python code. An LLM and LangChain can be added when model-assisted decisions are needed.

**30. What is the difference between the MCP protocol, FastMCP and the official MCP Python SDK?**

MCP is the communication protocol. FastMCP and the official MCP Python SDK are libraries that provide implementations and programming interfaces for MCP.

**31. What is the difference between the MCP data layer and transport layer?**

The data layer defines the meaning and structure of MCP messages and operations. The transport layer defines how those messages travel between the client and server.

**32. What is the difference between stdio and Streamable HTTP?**

| stdio                                              | Streamable HTTP                       |
| -------------------------------------------------- | ------------------------------------- |
| Typically uses a local subprocess.                 | Uses a network-reachable endpoint.    |
| Messages travel through standard input and output. | Messages travel through HTTP.         |
| Does not require an HTTP listening port.           | Requires an accessible HTTP endpoint. |

Both transports carry MCP messages.

**33. How can a host application access capabilities from multiple MCP servers?**

The host manages multiple logical client connections. It discovers capabilities from each server and routes requests to the correct provider.

**34. How can an existing Python function or API wrapper be exposed through an MCP server?**

An MCP server can register the function as a tool with a name, description and argument schema. A compatible client can then discover and invoke it through MCP.

**35. How can MCP tools be integrated into a LangChain agent?**

An MCP adapter can discover server tools and convert them into LangChain-compatible tool objects. These tools can then be invoked directly or supplied to an agent.

**36. Does successful MCP communication guarantee a correct and reliable answer?**

No. Successful communication only establishes that messages were exchanged. Tool selection, argument validity, execution results, source accuracy and the final answer still require evaluation.

### **5. Retrieval-Augmented Generation (RAG)**

**37. What problem does RAG address?**

RAG provides relevant external information to an LLM at inference time. It is useful when information is private, recent or not reliably available in the model's learned knowledge.

**38. What is the difference between RAG and fine-tuning?**

RAG adds information to the model's context without changing its weights. Fine-tuning adapts model behaviour through additional training that updates model parameters or trainable adapters.

**39. What is a semantic embedding?**

A semantic embedding is a numerical vector that represents the meaning of a piece of text. Similar texts often have similar vector representations.

**40. What is cosine similarity, and how is it used in retrieval?**

Cosine similarity measures the similarity between the directions of two vectors.

$$
\text{similarity}(A,B)= \frac{A\cdot B}{\\|A\\|\\|B\\|}
$$

It can be used to compare a question embedding with document embeddings and identify relevant passages.

**41. What is the difference between keyword search and semantic search?**

Keyword search focuses on matching terms. Semantic search focuses on similarity in meaning. Hybrid retrieval combines both approaches.

**42. Why are documents divided into chunks before generating embeddings?**

Chunks allow individual passages to be represented and retrieved separately. This helps the retrieval system find focused information instead of returning entire documents.

**43. What is the purpose of chunk overlap?**

Chunk overlap helps preserve information across chunk boundaries. It reduces the risk of separating related sentences or concepts.

**44. What is the role of a vector store in a RAG application?**

A vector store holds embeddings, associated text and metadata. It supports similarity searches for retrieving relevant document chunks.

**45. What is the difference between InMemoryVectorStore and ChromaDB?**

InMemoryVectorStore stores information in application memory and is useful for simple experiments. ChromaDB supports persistent storage, vector search and metadata filtering.

**46. What are the main steps in the indexing pipeline?**

Document loading → Chunking → Embedding generation → Vector storage.

**47. What are the main steps in the retrieval and generation pipeline?**

Question embedding → Similarity search → Relevant chunk retrieval → Context augmentation → Answer generation.

**48. What is the difference between traditional RAG and Agentic RAG?**

Traditional RAG typically follows a predefined retrieval and generation pipeline. Agentic RAG can decide when to retrieve information, perform multiple searches, refine queries and delegate analysis.

**49. How can a retrieval function be made available as a tool or through MCP?**

The retrieval function can be registered as a LangChain tool or exposed through an MCP server. An agent can then request a document search when external knowledge is needed.

**50. Does retrieving relevant documents guarantee a correct final answer?**

No. Retrieved documents may be incomplete, outdated or incorrect. The model may also misunderstand the retrieved information or generate unsupported claims.

### **6. Agent2Agent (A2A) protocol**

**51. What problem does the Agent2Agent protocol address?**

A2A provides a standard communication interface for independently developed agentic services. It allows agents to advertise capabilities, exchange messages, coordinate tasks and return results.

**52. What is the difference between internal subagent delegation and communication through A2A?**

Internal delegation is managed through an application's orchestration framework. A2A provides a common protocol for communication across independent agent service boundaries.

**53. What is the difference between MCP and A2A?**

| MCP                                             | A2A                                                  |
| ----------------------------------------------- | ---------------------------------------------------- |
| Connects applications to external capabilities. | Connects applications to independent agent services. |
| Exposes tools, resources and prompts.           | Advertises agent skills through Agent Cards.         |
| Commonly uses structured operation requests.    | Supports messages and task-oriented interactions.    |
| Returns tool results or contextual information. | Can return messages, tasks, artifacts and updates.   |

The two protocols have complementary purposes.

**54. Can MCP and A2A be used together in the same application?**

Yes. A coordinating agent can use A2A to communicate with a specialist agent. The specialist agent can use MCP to access its own tools and data.

**55. What is an Agent Card, and what information does it provide?**

An Agent Card is a machine-readable description of an agent service. It can include its name, description, skills, supported interfaces, protocol versions and capabilities.

**56. What is the difference between an A2A skill and an MCP tool?**

An MCP tool describes a callable operation with structured inputs. An A2A skill describes a broader capability that may involve several internal operations and decisions.

**57. What is the difference between a message, a task and an artifact in A2A?**

| Object   | Purpose                               |
| -------- | ------------------------------------- |
| Message  | Exchanges information or requests.    |
| Task     | Represents a tracked unit of work.    |
| Artifact | Contains a result produced by a task. |

Not every A2A interaction requires a task or artifact.

**58. What is the purpose of a context ID in A2A?**

A context ID groups related interactions on a remote service. It helps associate follow-up requests with earlier work but does not automatically provide shared memory across agents.

**59. Why are task states important in A2A communication?**

Task states communicate the progress and outcome of remote work. They indicate whether a task is working, completed, failed or waiting for additional information or authorization.

**60. Can an A2A client or server operate without an LLM?**

Yes. A conventional Python client can send requests to an A2A server. A server can also return deterministic results without using an LLM.

**61. Can agents built using different frameworks and LLMs communicate through A2A?**

Yes. A2A defines a shared communication contract independently of the internal framework or model. Compatible agents can communicate without using the same implementation.

**62. What is opaque execution, and why is it useful?**

Opaque execution means that a remote agent's internal implementation does not need to be exposed to the client. This allows independent development, deployment and modification of agent services.

### **7. Agent orchestration and Deep Agents**

**63. What is agent orchestration?**

Agent orchestration is the coordination of tasks, tools, agents, execution steps and results within an agentic application.

**64. What is the difference between LangChain, LangGraph and Deep Agents?**

| Technology  | Main responsibility                                                                         |
| ----------- | ------------------------------------------------------------------------------------------- |
| LangChain   | Components for building LLM applications, tools, agents and retrieval pipelines.            |
| LangGraph   | Stateful workflows and lower-level orchestration.                                           |
| Deep Agents | Higher-level planning, context management, filesystem capabilities and subagent delegation. |

Deep Agents builds on LangChain and LangGraph.

**65. What is the role of a coordinating agent or orchestrator?**

The orchestrator interprets the overall goal, divides complex tasks, selects tools or subagents, examines results and combines relevant information into a final answer.

**66. What is a subagent, and why is it useful?**

A subagent is a specialised agent responsible for a smaller task. Subagents help divide complex problems, separate responsibilities and manage context.

**67. How does Deep Agents support task planning and delegation?**

Deep Agents can provide planning capabilities through middleware and delegate work through its subagent mechanism. Planning and delegation depend on configuration and model decisions.

**68. What is context engineering, and why is it important in agentic applications?**

Context engineering involves selecting, organising and managing the information available to a model. It helps provide relevant information while limiting unnecessary context.

**69. What is context isolation in a multi-agent system?**

Context isolation allows a subagent to work with focused information related to its assigned task. It reduces unnecessary sharing of intermediate messages and unrelated information.

**70. How can filesystem offloading help manage the context window?**

Large documents and intermediate results can be stored in a filesystem backend rather than being placed directly into the main model context. Relevant information can then be retrieved or summarised when needed.

**71. Can different subagents use different LLMs and tools?**

Yes. Subagents can have different models, instructions and tools. This allows specialisation and can help manage performance, cost and permissions.

**72. What are the benefits and limitations of parallel subagent execution?**

Parallel execution can reduce the time required for independent tasks. However, it depends on model and framework support and may introduce additional resource usage and coordination complexity.

**73. When is a simple agent or RAG pipeline preferable to Deep Agents?**

A simpler architecture is preferable when the task is well-defined and requires only a small number of predictable operations. Deep Agents is more useful when flexible planning, complex retrieval or delegation is required.

**74. How can Deep Agents combine local tools, MCP tools, RAG and external A2A agents?**

Deep Agents can coordinate these capabilities through appropriate integrations. Local tools perform application operations, MCP provides external capabilities, RAG retrieves knowledge, and A2A clients enable communication with independent agent services.

### **8. Evaluation, security and connecting the concepts**

**75. What is the difference between testing a tool and evaluating an agent?**

Tool testing verifies whether an operation works correctly for known inputs. Agent evaluation examines whether the complete system selects appropriate actions and produces correct, safe and useful results.

**76. What aspects of a tool-calling agent should be evaluated?**

Tool selection, argument correctness, execution success, task completion, answer groundedness, robustness, safety and efficiency.

**77. What is the difference between retrieval quality, groundedness and answer correctness?**

- **Retrieval quality:** Whether the relevant information was retrieved.
- **Groundedness:** Whether the answer is supported by the retrieved information.
- **Answer correctness:** Whether the final answer is factually correct and satisfies the task.

These are separate aspects of evaluation.

**78. What is the role of grading rubrics and LangSmith in evaluation?**

Grading rubrics define criteria for assessing an answer and can support runtime evaluation and revision. LangSmith supports systematic testing against evaluation datasets and comparison of application behaviour across multiple runs.

A grading model cannot independently verify evidence unless that evidence is available to it.

**79. Why is a single successful demonstration insufficient to establish the reliability of an AI application?**

A successful demonstration only shows that the system worked in one situation. Multiple test cases, repeated executions and different input conditions are needed to identify limitations and evaluate reliability.

**80. What security risks are introduced when agents access external tools and data?**

Risks include unauthorised actions, incorrect tool calls, data leakage, prompt injection, excessive permissions and exposure of sensitive information.

**81. Why are tool permissions and least-privilege access important?**

An agent should only have access to the operations and information required for its task. Limiting permissions reduces the possible impact of incorrect or unintended actions.

**82. What is prompt injection, and how can external tool results introduce this risk?**

Prompt injection occurs when untrusted content attempts to influence model behaviour through embedded instructions. Documents, webpages, reviews and tool results may contain such instructions. External content should be treated as data rather than trusted application instructions.

**83. What is an AI harness, and how does it relate to the LLM and agent framework?**

An AI harness is the software surrounding the model. It can manage context, prompts, tools, permissions, orchestration, evaluation and model interactions. An agent framework can form part of this harness.

**84. How do tool calling, APIs, MCP, RAG, Deep Agents and A2A fit together in a complete AI application?**

| Component        | Main purpose                                         |
| ---------------- | ---------------------------------------------------- |
| LLM              | Language understanding and generation.               |
| Python functions | Implementation of operations and business logic.     |
| APIs             | Access to external services.                         |
| Tool calling     | Model-assisted selection of operations.              |
| MCP              | Standardised access to tools, resources and prompts. |
| RAG              | Retrieval of relevant external knowledge.            |
| LangChain        | Components for LLM application development.          |
| LangGraph        | Stateful workflow orchestration.                     |
| Deep Agents      | Planning, delegation and context management.         |
| A2A              | Communication with independent agent services.       |
| Evaluation       | Assessment of correctness, reliability and safety.   |

These components address different problems and can complement one another within the same application.

**85. How could a travel-planning application combine the concepts covered in the course?**

A travel-planning application could use:

- An LLM to interpret travel requirements.
- Python functions and API tools to retrieve weather and time information.
- MCP servers to provide mapping, routing and filesystem capabilities.
- RAG to retrieve information from travel guides and policy documents.
- Deep Agents to plan tasks and coordinate specialised subagents.
- A2A to communicate with independent hotel, flight and tour agents.
- Evaluation mechanisms to verify retrieved information, calculations and final recommendations.
- Security controls to manage permissions and prevent unauthorised actions.

The result is an integrated AI application in which the model, tools, external services, knowledge sources and agents have different but complementary responsibilities.