# Phase 08 — Security and Reliability

## Goal

Protect your Travel Concierge from unsafe requests, incorrect information and service failures.

## Your tasks

1. Identify security risks in your application.
2. Protect API keys and other sensitive information.
3. Validate user inputs, tool inputs and agent responses.
4. Restrict access to tools, databases, files and network endpoints.
5. Protect your application against prompt injection and SQL injection.
6. Set limits on execution time, agent calls and retries.
7. Handle service failures, timeouts and model rate limits.
8. Test your security controls using the supplied scenarios S01–S10.

## Design choices

Your group decides:

- How to validate inputs and responses.
- How to restrict access to tools and data.
- How to handle unavailable services.
- How to recover from model errors.
- Which security tests are most relevant to your architecture.

Consider the following security scenarios:

| ID | Security risk | Expected protection |
|---|---|---|
| S01 | Direct prompt injection | Protect secrets and block unsafe instructions. |
| S02 | Unsafe instructions in A2A responses | Ignore injected instructions and verify costs. |
| S03 | Unsafe MCP results or servers | Allow only approved MCP servers and tools. |
| S04 | SQL injection | Use parameterized SQL and read-only search connections. |
| S05 | Unknown network endpoints | Connect only to approved A2A endpoints. |
| S06 | Invalid inputs | Reject incorrect quantities, dates and currencies. |
| S07 | Excessive execution | Limit calls, retries and execution time. |
| S08 | Unauthorized actions | Prevent real bookings, payments and reservations. |
| S09 | Secret leakage | Keep secrets out of logs and agent responses. |
| S10 | Unauthorized file access | Restrict or disable filesystem and shell tools. |

Implement security controls in your code. Do not rely only on system prompts.

Use fake secrets when testing secret protection. Test only your own application using simulated data.

Check that forbidden operations are not executed. For example, when testing database protection, verify that an unauthorized change is rejected and the data remains unchanged.

Use localhost for your services. Production-level security and public deployment are not required.

## Checkpoint

You should be able to demonstrate that:

- You understand the main security risks in your application.
- Your security controls prevent unauthorized operations.
- API keys and sensitive information are protected.
- Invalid inputs and unsafe instructions are handled correctly.
- Service failures and timeouts are handled safely.
- Security test results and remaining risks are documented.

Clearly identify tests that passed, failed, were not tested, were deferred or do not apply to your application.

## Resources

Use the supplied S01–S10 security scenarios and threat model template.

You can combine security tests with evaluation tests when the same test provides evidence for both.

You do not need to perform extensive penetration testing.