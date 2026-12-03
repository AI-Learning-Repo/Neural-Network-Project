# Coding Marathon 3 — Build a Travel Concierge

## 1. What is the coding marathon about?

In this coding marathon, you will work in groups to build an AI application that plans an international trip.

Your application will:

- Understand the user's travel request.
- Find suitable flights, hotels and activities.
- Convert currencies.
- Calculate travel costs.
- Create a travel plan within the user's budget.

The main goal is to bring together the technologies you have learned during the course and use them in one working application.

## 2. What is provided to you?

You are given starter materials to help you build your application.

You are not given a complete solution.

| Material | Purpose |
|---|---|
| Main README | Explains the challenge, working time and expectations. |
| Nine development phases | Guide you through the project. |
| Diagrams | Help you understand the architecture and technologies. |
| Simulated travel data | Provides flights, hotels, activities and exchange rates. |
| SQLite schema and seed script | Helps you create the database. |
| MCP starter code | Shows how an MCP client and server communicate. |
| A2A starter code | Shows how to build and communicate with independent agents. |
| Deep Agents starter code | Shows how to use models, tools and internal subagents. |
| Integration examples | Show possible travel plans and cost calculations. |
| Evaluation scenarios | Help you test your application. |
| Security scenarios | Help you test your application's security. |
| Documentation templates | Help you explain and submit your work. |
| Additional resources | Help you choose models, frameworks and implementation approaches. |

You can reuse code from earlier course activities.

You are encouraged to use LLMs throughout the coding marathon.

The starter code is not a complete solution. You need to adapt it, implement the missing features, install any missing libraries and test your code.

## 3. What are you going to build?

You will build a Travel Concierge that works with several agents and tools to create a travel plan.

The following diagram shows one possible architecture.

![Travel Concierge architecture](./coding-marathon/img/phase01-architecture.svg)

### Main components

| Component | Responsibility |
|---|---|
| Travel Concierge | Understand the request and coordinate the agents. |
| Flight Agent | Find suitable return flights. |
| Hotel Agent | Find available hotels. |
| Currency Agent | Convert prices between currencies. |
| Local Tours Agent | Find suitable activities. |
| Internal subagent | Perform a task given by the Travel Concierge, such as reviewing the travel plan. |
| Direct tools | Perform calculations and other Python operations. |
| MCP server and client | Give agents access to tools and data. |
| SQLite database | Store travel information. |

Your group decides how to design and connect these components.

You do not need an LLM inside every agent. For example, the Currency Agent can use ordinary Python functions.

The diagram shows one possible design, not a required solution.

## 4. What will you do during the nine phases?

### Phase 01 — Architecture and Design

Design your application. Choose your models and frameworks. Decide what each agent will do and how the components will communicate.

### Phase 02 — Data and Business Logic

Create the SQLite database using the supplied data.

Build Python functions to search for flights, hotels and activities, convert currencies and calculate costs.

### Phase 03 — MCP Integration

Build an MCP server with a useful travel tool.

Connect an MCP client to the server and use the tool in your application.

### Phase 04 — A2A Specialist Agents

Build four independent specialist agents.

Give each agent its own Agent Card, skills and HTTP endpoint.

Test each agent using an A2A client.

### Phase 05 — Intelligent Orchestration

Build the Travel Concierge using Deep Agents.

Give it direct tools, an internal subagent and tools to discover and communicate with remote A2A agents.

### Phase 06 — System Integration

Connect all the components.

Create a complete travel plan, check dates and availability, calculate costs and find cheaper options when needed.

### Phase 07 — Evaluation and Testing

Test your application.

Check both the final travel plan and the steps taken by the agents.

### Phase 08 — Security and Reliability

Protect your application from unsafe requests, prompt injection, SQL injection, unauthorized access and service failures.

### Phase 09 — Demonstration and Submission

Demonstrate your application, explain your design choices, present your test results and provide instructions for running your project.

## 5. What should the final application do?

Imagine that a user sends the following request:

> Plan a four-day trip from Helsinki to London for two adults.
>
> My budget is €1,500. Include return flights, three nights in a hotel and at least two activities.
>
> We are interested in museums and sightseeing.

Your Travel Concierge should contact the specialist agents, check availability, convert prices to euros and create a travel plan.

Using the supplied simulated data, one possible result is:

### Helsinki to London

15–18 March 2027 — 2 adults — 3 nights

| Item | Cost |
|---|---:|
| Return flights | €440 |
| Hotel | €450 |
| Activity 1 | €120 |
| Activity 2 | €90 |
| **Total cost** | **€1,100** |
| **Remaining budget** | **€400** |

These prices are based on simulated travel data. No real bookings are made.

### What happens if the budget changes?

| Budget | Expected behavior |
|---|---|
| €1,500 | Find a suitable travel plan. |
| €800 | If the first plan is too expensive, find cheaper options and calculate the total again. |
| €100 | Explain that no suitable travel plan is available. |

Your application should not invent prices or travel options.

## 6. How will you test your application?

You are given two groups of test scenarios.

| Tests | Purpose |
|---|---|
| E01–E14 — Evaluation tests | Check that your application works correctly. |
| S01–S10 — Security tests | Check that your application handles unsafe requests and failures safely. |

E stands for Evaluation.

S stands for Security.

You will use two types of evaluation.

### Outcome evaluation

Is the final answer correct?

For example:

- Are the travel dates correct?
- Are the selected options available?
- Is the total cost correct?
- Is the trip within budget?

### Trajectory evaluation

Did the agent take the correct steps to produce the answer?

For example:

- Did the Travel Concierge contact the correct agents?
- Did it actually call the Currency Agent?
- Did it use the returned information?
- Did it use the correct tools?

A correct final answer does not always mean that the application works correctly.

You need to check both the answer and the agent's actions.

## 7. How should you start?

Build the simplest working application first.

Do not try to build every feature at once.

![Build a simple working application first](./coding-marathon/img/build-simple-first.svg)

One possible approach is to:

1. Create the SQLite database and Python functions.
2. Build and test the four specialist agents.
3. Connect the Travel Concierge to the agents.
4. Generate your first working travel plan.
5. Add MCP and internal subagents.
6. Add budget revision and error handling.
7. Test and document your application.

Your group can work on different components at the same time.

Start with one successful travel request. Once it works, add more features.

Test your code and consider security throughout development.

A simple solution that works is better than a complex solution that does not work.

## 8. How much freedom do you have?

Your group decides:

- How to design the application.
- Which models and frameworks to use.
- How to connect the agents and tools.
- How to divide the work.
- How to test the application.

You are encouraged to use AI to explore ideas, generate code, understand errors, fix problems and write tests.

You must understand, review and test the code you submit.

### Working time

| Activity | Time |
|---|---|
| Working in class | 5.5 hours |
| Additional work after class | Maximum 5 hours per student |

You do not need to complete every detail of the full project.

If you run out of time, simplify your solution or postpone selected features.

Explain your decisions and limitations. Show practical use of the main course technologies.

## 9. What will you submit?

Your submission should include:

- Source code.
- Architecture diagram and design decisions.
- SQLite database setup and simulated data.
- Installation and execution instructions.
- Final Helsinki–London travel plan and cost calculations.
- Evaluation test results.
- Security test results.
- Evidence from actual agent and tool calls.
- An explanation of what works and what is incomplete.

You can combine your documentation into one project README and supporting test reports.

You do not need to write the same information in several documents.

## 10. What is the main learning objective?

Travel planning is the example we use to learn how to build a complete AI agent application.

During this coding marathon, you will learn how to:

- Design an AI application.
- Choose suitable models and frameworks.
- Connect agents to tools and databases.
- Connect independent agents using A2A.
- Use MCP and internal subagents.
- Coordinate agents to solve a problem.
- Evaluate agent behavior and results.
- Protect an AI application.
- Use AI to help you develop software.

We provide the building blocks.

Your group decides how to connect them, implements the missing parts, tests the application and explains its decisions.