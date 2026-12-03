# Evaluation Report

Use this template to record and explain your test results.

## Environment

| Item | Your configuration |
|---|---|
| Python version | |
| LLM provider | |
| Model name and version | |
| Main Python libraries and versions | |
| Travel data version | |

## Test scenarios

- E01–E14: Evaluation tests.
- S01–S10: Security tests.

Cover E01–E14 using component tests or complete application tests, as appropriate.

Check both the final results and the steps taken by the agents.

## Test results

| Test ID | Test type | Input | Expected result | Actual result | Evidence | Status | Time and calls |
|---|---|---|---|---|---|---|---|
| E01 | | | | | | | |
| E02 | | | | | | | |
| E03 | | | | | | | |

Add more rows for the other tests.

In the Test type column, describe how you tested the application:

- Unit test: Test an individual function.
- Integration test: Test connected components.
- End-to-end test: Test the complete application.

Also state whether you used real component connections or simulated responses.

Use the following status values:

| Status | Meaning |
|---|---|
| Pass | The test produced the expected result. |
| Fail | The test did not produce the expected result. |
| Not run | The test was not executed. |
| Deferred | The test or feature was left for later. |

Evidence can include test output, tool calls, A2A task IDs and application logs.

## Repeated tests

If you run the same scenario several times, record whether the results are consistent.

| Test ID | Number of runs | Successful runs | Execution times | Observations |
|---|---:|---:|---|---|
| E01 | | | | |

## Summary

Answer the following questions:

- What works correctly?
- What does not work correctly?
- Which tests did you not run, and why?
- Did the agents use the correct tools and information?
- Did the results change between runs?
- What would you improve?

You can use the same test results in your evaluation and security reports if they check both requirements.

Do not include API keys, sensitive information or the LLM's private reasoning in your report.