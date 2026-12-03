# Evaluation Starter

The starter files show how to test your Travel Concierge and record the results.

## Files

| File | Purpose |
|---|---|
| `test_cases.json` | Contains 14 evaluation test scenarios. |
| `test_business_logic_example.py` | Shows how to test an expected value using a Python assertion. |
| `evaluate_example.py` | Shows how to record test results and execution time. |
| `trace_example.json` | Shows an example of recording agent and tool calls. |
| `evaluation_report_template.md` | Helps you document your test results. |

## Test scenarios

The coding marathon provides two groups of tests:

| Test IDs | Meaning |
|---|---|
| E01–E14 | 14 evaluation tests (E stands for Evaluation). |
| S01–S10 | 10 security tests (S stands for Security). |

The security tests are available in the Phase 08 starter folder.

Use these IDs when recording your test results.

One test can cover both an evaluation scenario and a security scenario if it checks both expected results.

## Run the example

Open a terminal in this directory and run:

```bash
python test_business_logic_example.py
```

This example shows how to use a Python assertion. It does not test your actual application.

Replace the example calculation with a call to one of your own Python functions.

Calculate the expected result separately so that you can check whether your function returns the correct value.

## Two types of evaluation

| Type | Question |
|---|---|
| Outcome evaluation | Did the application produce the correct result? |
| Trajectory evaluation | Did the agent take the correct steps to produce the result? |

![Two types of evaluation](../../img/phase07-evaluation.svg)

For example, check that the total travel cost is correct and that the Travel Concierge actually called the Currency Agent.

## Record your results

Use the evaluation report template to record your test results.

Record actual tool calls, agent responses and task IDs from your application.

The supplied `trace_example.json` shows an example of a trace. It is not a record of an actual execution of your application.

Cover E01–E14 using component tests or complete application tests, as appropriate. You can also test individual components for S01–S10 where appropriate.

Focus on the features you have implemented. Clearly identify failed tests and tests you did not run.

## About the starter code

The starter code is not a complete solution.

Use it as a starting point to build your own tests.

Install any missing Python libraries that your solution needs.

You may use an LLM to help you understand, write and improve your tests.

Make sure your tests check the actual behavior of your application.