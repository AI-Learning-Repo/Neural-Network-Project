# Phase 07 — Evaluation and Testing

## Goal

Test your Travel Concierge to check that it produces correct results and uses agents and tools correctly.

## Your tasks

1. Test your database and Python functions.
2. Test direct tools, MCP tools and individual A2A agents.
3. Test internal subagent delegation and agent communication.
4. Cover E01–E14 using component tests or complete application tests, as appropriate.
5. Check both the final results and the steps taken by the agents.
6. Record expected results, actual results and whether each test passed.
7. Measure execution time, number of calls and success rate.

## Design choices

Your group decides:

- Which tests to automate.
- Which tests require the complete application.
- Which failures to simulate.
- Which testing tools or frameworks to use.

There are two important types of evaluation:

| Evaluation | What to check |
|---|---|
| Outcome evaluation | Is the final travel plan correct? |
| Trajectory evaluation | Did the agent use the correct tools, agents and information to create the plan? |

For example, a travel plan may show the correct total cost, but the Travel Concierge may not have called the Currency Agent. Check both the result and the agent's actions.

Use Python assertions to check exact values such as prices, dates and currency conversions. You may use an LLM to evaluate how well the itinerary matches the user's interests.

You do not need to run the complete application for every test. Use unit tests, integration tests and simulated failures where appropriate.

Prioritize live tests of the standard trip, budget revision, MCP and A2A communication, and an unavailable agent.

Repeat the standard trip three times if time and model quotas allow.

## Checkpoint

You should be able to demonstrate that:

- Individual components work correctly.
- Agents and tools communicate correctly.
- The final travel plan meets the user's requirements.
- Agent actions support the final results.
- Test results and performance measurements are recorded.
- Failed, simulated and unexecuted tests are clearly identified.

## Resources

Use the supplied E01–E14 test scenarios, S01–S10 security scenarios and evaluation report template.

Test your actual implementation. A simulated response does not prove that a real agent connection works.

You do not need an additional evaluation framework or an LLM judge.