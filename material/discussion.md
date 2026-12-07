# Jigsaw Challenge: Technical Discussion and Understanding Check

After each presentation, a short technical discussion takes place to check understanding of the project, its architecture and the related course concepts.

Questions are addressed to the presenter and the listeners. Questions are selected according to the project and the topics covered during the presentation. Not every question needs to be answered after each presentation.

## 1. Questions for the presenter

### Project and architecture

- What problem does the application address?
- What are the main components of the application?
- How do these components communicate with each other?
- What is the role of the LLM in the application?
- What makes the application an agent rather than a conventional chatbot?
- How does information flow through the system from the initial request to the final answer?

### Tools and APIs

- What tools are available to the agent?
- How were these tools implemented?
- How does the model know which tools are available?
- Which component selects the tool, and which component executes it?
- How are external APIs integrated into the application?
- How are tool arguments validated?
- What happens when a tool or API call fails?

### Model Context Protocol (MCP)

- Why is MCP used in the project?
- What is the role of the MCP client?
- What is the role of the MCP server?
- What capabilities does the MCP server expose?
- How are MCP tools discovered and invoked?
- Which transport is used for MCP communication?
- Could the MCP server be tested without an LLM?
- Could another application use the same MCP server?

### Retrieval-Augmented Generation (RAG)

- What is the purpose of RAG in the application?
- What documents or data sources are used?
- How are the documents prepared for retrieval?
- What is the role of embeddings and the vector store?
- How is relevant information retrieved?
- How is the retrieved information provided to the LLM?
- What happens when the required information is not available?

### Multi-agent systems and orchestration

- Why does the application use multiple agents?
- What are the responsibilities of each agent?
- How is work divided between agents?
- What is the role of the coordinating agent?
- How do agents exchange information and results?
- How is the context of each agent managed?
- Could the same task be completed using a single agent?

### Agent2Agent (A2A)

- What is the purpose of A2A in the application?
- How are independent agents discovered?
- What information is available in an Agent Card?
- How does an agent communicate with another agent?
- What is the difference between internal subagent delegation and A2A communication?
- How could MCP and A2A be used together?

### Testing, evaluation and limitations

- How were individual components tested?
- How was the complete application evaluated?
- How was the correctness of the final answer checked?
- What was the main technical challenge?
- What are the current limitations of the application?
- What security risks should be considered?
- What improvements could be made in the next development phase?

----

## 2. Questions for the listeners

These questions focus on understanding the presented project and connecting it to course concepts.

### Understanding the project

- What is the main purpose of the presented application?
- What are the main components of its architecture?
- How does the application process a request?
- What is the role of the LLM in the system?
- Which components perform the actual operations?

### Connecting course concepts

- How does the project demonstrate tool calling?
- How are external APIs connected to the agent?
- What problem does MCP solve in this project?
- How does RAG contribute to the application?
- How is work organised between agents?
- Where could A2A be useful in this architecture?
- How does the project connect concepts from different teaching weeks?

### Comparing approaches

- What is similar to the approach used in the original project group?
- What is different from the approach used in the original project group?
- Which technical decision was particularly interesting?
- Could a different tool, framework or architecture achieve the same result?
- Would a simpler architecture be sufficient for the same task?
- What are the advantages and limitations of the presented approach?

### Critical thinking and further development

- What technical limitation was identified during the presentation?
- What could happen if an external service becomes unavailable?
- How could the reliability of the application be improved?
- What additional security controls could be useful?
- What testing or evaluation method could be adopted?
- What idea from this project could be applied to another project?
- Is there any technical aspect that requires further clarification?

## 3. Quick understanding check before the next presentation

The following questions can be used as a short checkpoint during each table visit. More specific questions from Sections 1 and 2 can be selected when needed.

| Role | Question |
| --- | --- |
| Presenter | What is the main purpose of the application? |
| Presenter | How do the main technical components work together? |
| Presenter | What is one important technical decision and the reason behind it? |
| Listener 1 | How does the presented application work? |
| Listener 2 | Which course concepts are used, and how are they connected? |
| Listener 3 | What is one technical limitation or possible improvement? |
| All participants | Is there any technical aspect that requires further clarification? |

## 4. Completion checklist

- [ ] The purpose of the project is clear.
- [ ] The main architecture and components are understood.
- [ ] The role of the LLM and external capabilities is clear.
- [ ] Connections to the course concepts have been identified.
- [ ] Technical decisions and limitations have been discussed.
- [ ] Each listener has contributed to the discussion.
- [ ] Any remaining questions have been clarified or recorded.



## 5. Final collaborative task

After all four presentations, each Jigsaw table identifies:

- One interesting technical integration.
- One evaluation or testing lesson.
- One technical limitation.
- One improvement worth adopting.


