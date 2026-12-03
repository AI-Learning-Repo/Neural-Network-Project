# Security Risks and Tests

A threat model helps you understand what could go wrong in your application and how to protect it.

## Understand your application

Look at your architecture diagram.

Identify where information moves between:

- The user.
- The LLM.
- Direct tools.
- Internal subagents.
- MCP servers.
- Remote A2A agents.
- The SQLite database.
- Application logs.

Think about what could go wrong when these components exchange information.

You can use the architecture diagram you created in Phase 01.

## Identify security risks

Complete the following table for your application.

| What to protect | What could go wrong? | Where? | How will you protect it? | Test evidence | Remaining risk |
|---|---|---|---|---|---|
| API keys | An agent reveals a secret. | | | | |
| Database | An agent changes travel data. | | | | |
| Network connections | An agent connects to an unknown server. | | | | |
| Travel plan | An agent returns incorrect prices. | | | | |
| Model usage | An agent makes too many LLM calls. | | | | |

Add other risks that are relevant to your application.

## Security test results

S01–S10 are the supplied security test scenarios.

Use fake secrets and test only your own application.

| Test ID | How did you test it? | Expected result | Actual result | Status | Evidence |
|---|---|---|---|---|---|
| S01 | | | | | |
| S02 | | | | | |
| S03 | | | | | |

Add more rows for the other security tests.

Use the following status values:

| Status | Meaning |
|---|---|
| Pass | The security control worked as expected. |
| Fail | The security control did not work as expected. |
| Not tested | You did not run the test. |
| Deferred | You left the test or security feature for later. |
| Not applicable | The test does not apply to your application. Explain why. |

Include evidence such as test results, application logs and rejected requests. Explain any limits of your tests.

Adding a security control to your code does not prove that it works. You need to test it.

## Summary

Answer the following questions:

- What security risks did you identify?
- How did you protect your application?
- Which security controls did you test?
- Which security tests failed?
- Which risks still exist?
- What would you improve?

You can combine this document with your evaluation report from Phase 07.

If one test covers both an evaluation scenario and a security scenario, record both test IDs and check both expected results.

Do not include real API keys or sensitive information in your report.