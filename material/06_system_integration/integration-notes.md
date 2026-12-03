# Integration Notes

The Travel Concierge brings together information from the four specialist agents to create a travel plan.

## Planning the trip

Use the flight schedule to decide when the travelers need a hotel and when they can join activities.

Before selecting an option, check:

- Travel dates and times.
- Availability.
- Number of travelers.
- User interests.
- Total cost.

Make sure the selected activities do not overlap with each other or with the flights.

## Calculating the total cost

Keep a separate record of all travel costs. This is called a cost ledger.

Use the Currency Agent to convert foreign currencies to EUR.

Use Python to calculate the total cost and remaining budget. Do not rely on an LLM to perform these calculations.

## Revising the travel plan

Sometimes the first travel plan is too expensive.

For example, consider a user with a budget of €800.

| Travel plan | Total cost | Result |
|---|---:|---|
| First plan | €1,100 | Over budget |
| Revised plan | €740 | Within budget |

The Travel Concierge should notice that the first plan is too expensive, look for cheaper options and calculate the total again.

Finding a cheap option on the first attempt does not show that budget revision works.

The €740 plan is only an example. Your application may find another suitable combination.

![Planning and revision](../img/phase06-integration.svg)

Limit the number of attempts to find a suitable plan.

If no suitable plan is available, explain the problem to the user. Do not invent prices, availability or missing information.