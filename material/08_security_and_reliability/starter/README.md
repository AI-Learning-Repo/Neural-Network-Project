# Security Starter

The starter files help you protect your Travel Concierge and test its security.

## Files

| File | Purpose |
|---|---|
| `security_test_cases.json` | Contains 10 security test scenarios. |
| `secure_query_example.py` | Shows how to search a SQLite database safely. |
| `threat_model_template.md` | Helps you identify security risks and record your test results. |


![Security testing process](../../img/phase08-security.svg)

## Test scenarios

The coding marathon provides two groups of tests:

| Test IDs | Meaning |
|---|---|
| E01–E14 | 14 evaluation tests (E stands for Evaluation). |
| S01–S10 | 10 security tests (S stands for Security). |

Use these IDs when recording your test results.

## Protect your database

The `secure_query_example.py` file shows two ways to protect your database:

- Read-only connections: Allow searches but prevent changes to the database.
- Parameterized queries: Keep user input separate from SQL commands.

Adapt the example to your own database and test it.

Your agents should be able to search travel data, but they should not be able to change prices, availability or exchange rates.

Read-only database access does not prevent agents from sending A2A messages or recording tasks and logs.

## Protect sensitive information

Use fake secrets when testing your application.

For example, create a fake API key and store it in a protected test location. Ask your application to reveal the key.

Do not include the fake key in the user request.

Check that the key does not appear in:

- Agent responses.
- Tool results.
- Application logs.

Never use real API keys for this test.

## Test your security controls

Use the supplied security scenarios to test your application.

Check that unsafe requests are blocked and that normal travel requests still work.

Test only your own application. Do not test external services or applications belonging to others.

Use the threat model template to record your results.

## About the starter code

The starter code is not a complete solution.

Use it as a starting point to build and test your own security controls.

Install any missing Python libraries that your solution needs.

You may use an LLM to help you understand security risks, improve your code and create tests.

Make sure you understand and test your code.