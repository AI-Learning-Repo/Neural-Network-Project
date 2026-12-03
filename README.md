# Coding Marathon 3 — Build a Travel Concierge

## Your challenge

Work in groups to build an AI application that plans an international trip.

Your application uses specialist agents to find flights, hotels, currency exchange rates and local activities. A Travel Concierge coordinates these agents and creates a travel plan within the user's budget.

This is an open coding challenge. There is no single correct solution.

## The travel scenario

Plan a trip with the following requirements:

| Requirement | Value |
|---|---|
| From | Helsinki |
| To | London |
| Travelers | 2 adults |
| Duration | 4 days / 3 nights |
| Total budget | €1,500 |
| Interests | Museums and sightseeing |
| Activities | At least 2 |

Use the supplied simulated data and travel dates. Do not make real bookings or payments.

## What you will build

The full project brings together the following course technologies:

- SQLite database and Python business logic
- Direct tools
- MCP server and client
- Four independent A2A specialist agents
- Travel Concierge using Deep Agents
- Internal subagents
- Evaluation and testing
- Security and error handling

Your group decides how to design and connect these components.

A simple solution that works is better than a complex solution that does not work.

## System architecture

The following diagram shows one possible architecture for the Travel Concierge. Use Deep Agents for the Travel Concierge and its internal subagents. Your group decides how to organize and connect the components.

The Travel Concierge uses an LLM to understand the user's request, coordinate specialist agents and create a travel plan.

The specialist agents provide travel information through A2A. Python functions handle database searches and cost calculations. MCP provides access to tools and data.

![System architecture — Centralized intelligence](./material/img/phase01-architecture.svg)

This is an example of centralized intelligence. The main intelligence is in the Travel Concierge, while the specialist agents can use ordinary Python functions.

Your group can choose a different architecture. You can also use LLMs inside the specialist agents if needed.

Choose a simple design that meets your requirements.

## Working time

You have 5.5 hours in class and a maximum of 5 additional hours per student after class.

| Time | Suggested activity |
|---|---|
| 09:30–10:00 | Plan the architecture and divide the work |
| 10:00–12:00 | Data, MCP and A2A agents |
| 12:00–13:00 | Lunch |
| 13:00–14:30 | A2A agents and Travel Concierge |
| 14:30–15:30 | Integration, testing and security |
| 15:30–16:00 | Review progress and plan remaining work |

You do not need to complete every detail of the full project.

If you run out of time, simplify your solution or postpone selected features. Explain your decisions and limitations. Show practical use of the main course technologies.

## Using AI

You are encouraged to use LLMs to:

- Explore design ideas.
- Set up your development environment.
- Generate and improve code.
- Find and fix errors.
- Create tests and documentation.

You must understand, review and test the code you submit.

You can reuse code from earlier course activities. Paid models and additional frameworks are not required.

## Development phases

1. Architecture and design
2. Data and business logic
3. MCP integration
4. A2A specialist agents
5. Intelligent orchestration
6. System integration
7. Evaluation and testing
8. Security and reliability
9. Demonstration and submission

Each phase includes tasks, starter materials and a checkpoint. Your group can work on several phases in parallel.

Start testing and thinking about security early.

## How to get started

Start by building the simplest version of your application that works from beginning to end.

Do not try to implement every feature at once.

One possible approach is to:

1. Prepare the SQLite database and Python functions.
2. Build and test the four specialist agents.
3. Connect the Travel Concierge to the specialist agents.
4. Generate a simple travel plan using the supplied data.
5. Add MCP integration and internal subagents.
6. Improve travel planning, budget revision and error handling.
7. Test and document your application.

![Build a simple working application first](./material/img/build-simple-first.svg)

Start with one successful travel request. Once it works, add more features and test them.

Your group can work on different components at the same time.

Test your code and consider security throughout development. Do not leave all testing until the end.

A simple working application is a better starting point than several advanced components that do not work together.

## What to submit

Submit your project code, setup instructions, final travel plan, architecture decisions, test results and security evidence.

Explain what works, what does not work and what you decided not to implement.

Your assessment is based on your understanding, design decisions, working implementation and evidence. Extra complexity does not earn extra marks.

See Phase 09 for the assessment criteria.