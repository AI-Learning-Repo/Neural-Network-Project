# **Course Recap: Connecting the Dots**

### **1. LLMs, agents and agent loops**

1. What is the difference between an LLM and an AI agent?
2. Can an LLM access external data and execute Python functions on its own?
3. What is an agent loop, and why is it needed?
4. How can an agent loop be implemented using plain Python without an agent framework?
5. How does LangChain's `create_agent()` simplify the implementation of an agent loop?
6. What is the difference between running an LLM locally and using a hosted model through GroqCloud?
7. Does changing the LLM require changing the underlying tools?

### **2. Tools and tool calling**

8. What is a tool in the context of an LLM application?
9. What information is included in a tool contract?
10. How can a regular Python function become a tool available to an LLM?
11. What is the purpose of the LangChain `@tool` decorator?
12. What is the role of type hints, docstrings and Pydantic in tool definitions?
13. What is the difference between registering a tool, requesting a tool call and executing a tool?
14. Why is it important to test tools independently before connecting them to an LLM?
15. How can an existing agent be extended with additional capabilities without fine-tuning the model?
16. Why are stopping conditions important in an agent loop?

### **3. Wrapping APIs into tools**

17. What is an API, and how does it differ from an LLM tool?
18. Why is an external API call placed inside a Python function?
19. What are the steps involved in converting an external API into an LLM tool?
20. Why might answering a question about the weather and local time in a city require multiple tool calls?
21. What is the difference between an API execution error and an incorrect tool selection?
22. How can the accuracy of an answer based on dynamic API data be evaluated?

### **4. Model Context Protocol (MCP)**

23. What integration problem does MCP address?
24. What is the difference between MCP and a conventional API?
25. What are the main benefits of using MCP?
26. What is the difference between an MCP host, an MCP client and an MCP server?
27. What are the three main types of capabilities that an MCP server can expose?
28. What is the difference between tool discovery and tool invocation?
29. Does MCP require an LLM or LangChain?
30. What is the difference between the MCP protocol, FastMCP and the official MCP Python SDK?
31. What is the difference between the MCP data layer and transport layer?
32. What is the difference between stdio and Streamable HTTP?
33. How can a host application access capabilities from multiple MCP servers?
34. How can an existing Python function or API wrapper be exposed through an MCP server?
35. How can MCP tools be integrated into a LangChain agent?
36. Does successful MCP communication guarantee a correct and reliable answer?

### **5. Retrieval-Augmented Generation (RAG)**

37. What problem does RAG address?
38. What is the difference between RAG and fine-tuning?
39. What is a semantic embedding?
40. What is cosine similarity, and how is it used in retrieval?
41. What is the difference between keyword search and semantic search?
42. Why are documents divided into chunks before generating embeddings?
43. What is the purpose of chunk overlap?
44. What is the role of a vector store in a RAG application?
45. What is the difference between InMemoryVectorStore and ChromaDB?
46. What are the main steps in the indexing pipeline?
47. What are the main steps in the retrieval and generation pipeline?
48. What is the difference between traditional RAG and Agentic RAG?
49. How can a retrieval function be made available as a tool or through MCP?
50. Does retrieving relevant documents guarantee a correct final answer?

### **6. Agent2Agent (A2A) protocol**

51. What problem does the Agent2Agent protocol address?
52. What is the difference between internal subagent delegation and communication through A2A?
53. What is the difference between MCP and A2A?
54. Can MCP and A2A be used together in the same application?
55. What is an Agent Card, and what information does it provide?
56. What is the difference between an A2A skill and an MCP tool?
57. What is the difference between a message, a task and an artifact in A2A?
58. What is the purpose of a context ID in A2A?
59. Why are task states important in A2A communication?
60. Can an A2A client or server operate without an LLM?
61. Can agents built using different frameworks and LLMs communicate through A2A?
62. What is opaque execution, and why is it useful?

### **7. Agent orchestration and Deep Agents**

63. What is agent orchestration?
64. What is the difference between LangChain, LangGraph and Deep Agents?
65. What is the role of a coordinating agent or orchestrator?
66. What is a subagent, and why is it useful?
67. How does Deep Agents support task planning and delegation?
68. What is context engineering, and why is it important in agentic applications?
69. What is context isolation in a multi-agent system?
70. How can filesystem offloading help manage the context window?
71. Can different subagents use different LLMs and tools?
72. What are the benefits and limitations of parallel subagent execution?
73. When is a simple agent or RAG pipeline preferable to Deep Agents?
74. How can Deep Agents combine local tools, MCP tools, RAG and external A2A agents?

### **8. Evaluation, security and connecting the concepts**

75. What is the difference between testing a tool and evaluating an agent?
76. What aspects of a tool-calling agent should be evaluated?
77. What is the difference between retrieval quality, groundedness and answer correctness?
78. What is the role of grading rubrics and LangSmith in evaluation?
79. Why is a single successful demonstration insufficient to establish the reliability of an AI application?
80. What security risks are introduced when agents access external tools and data?
81. Why are tool permissions and least-privilege access important?
82. What is prompt injection, and how can external tool results introduce this risk?
83. What is an AI harness, and how does it relate to the LLM and agent framework?
84. How do tool calling, APIs, MCP, RAG, Deep Agents and A2A fit together in a complete AI application?
85. How could a travel-planning application combine the concepts covered in the course?
