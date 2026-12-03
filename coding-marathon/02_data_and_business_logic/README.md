# Phase 02 — Data and Business Logic

## Goal

Prepare the travel data and build Python functions that provide correct travel information and cost calculations.

## Your tasks

1. Design your database tables, then create a SQLite database using the supplied simulated travel data.
2. Build functions to search for flights, hotels and local activities.
3. Check travel dates, availability and the number of travelers.
4. Build a currency conversion function.
5. Calculate travel costs using Python.
6. Use parameterized SQL queries and read-only database connections for searches.
7. Test your functions with valid and invalid requests.

## Design choices

Your group decides:

- How to organize the database.
- Whether to use one database or separate databases.
- How to organize the Python functions.
- How each specialist agent accesses its data.

Keep option IDs and pricing units clear. Your solution should support the supplied travel scenarios.

For example, the following prices use the simulated exchange rate of 1 GBP = 1.20 EUR.

| Item | Calculation | Total in EUR |
|---|---|---:|
| Return flights | €220 × 2 travelers | €440 |
| Hotel | £125 × 1 room × 3 nights | €450 |
| Activity 1 | £50 × 2 travelers | €120 |
| Activity 2 | £75 per group | €90 |
| **Total** | | **€1,100** |
| **Remaining budget** | €1,500 − €1,100 | **€400** |

Pay attention to prices per person, per room, per night and per group.

Use Python with `Decimal` or integer minor units for money calculations. Do not rely on an LLM to calculate prices.

## Checkpoint

You should be able to demonstrate that:

- The SQLite database can be created from the supplied data.
- Search functions return correct and available options.
- Currency conversions and cost calculations are correct.
- Invalid requests and unavailable options are handled correctly.
- Your unit tests pass without using an LLM.

## Resources

Use the supplied travel data, SQLite starter files and examples from earlier course activities.

The starter files help you initialize the database. You need to build the travel search and calculation functions.