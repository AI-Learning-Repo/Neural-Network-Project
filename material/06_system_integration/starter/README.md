# Integration Starter

The supplied files show an example travel request, a possible travel plan and how to record travel costs.

## Files

| File | Purpose |
|---|---|
| `reference_request.json` | Contains the reference travel request. |
| `itinerary_example.json` | Shows an example of a complete travel plan. |
| `cost_ledger_example.json` | Shows how to record prices, exchange rates, costs and A2A task IDs. |

## Using the examples

Use the reference request to test your Travel Concierge.

Use the itinerary example to understand what information the final travel plan should contain.

Use the cost ledger example to record:

- Selected flight, hotel and activity IDs.
- Original prices and currencies.
- Unit prices and pricing units (for example, per person or per room per night).
- Quantities.
- Exchange rates.
- Costs in EUR.
- Total cost and remaining budget.
- A2A task IDs.

In each cost entry, `unit_price_minor` is the price for one pricing unit, and `quantity` is the number of those units. Calculate `original_minor` as `unit_price_minor × quantity`.

For flights, the quantity is 2 travelers. For the hotel, it is 1 room × 3 nights = 3 room-nights. For activity T1, it is 2 participants. For activity T2, it is 1 group. The unit price uses the currency in the `currency` field.

Store monetary amounts as integer cents or pence, or use Python's `Decimal` for calculations.

![Planning and revision](../../img/phase06-integration.svg)

## Test your application

Run your Travel Concierge using the reference request.

Check that the application uses information returned by the specialist agents.

Try different budgets and check how the Travel Concierge responds.

The supplied files contain example results. They are not results from an actual execution of your application.

Replace the example task IDs with task IDs from your actual A2A calls.

Do not hardcode the example travel plan.

## About the starter files

The starter files are not a complete solution.

Use them as examples when building and testing your own Travel Concierge.

Install any missing Python libraries that your solution needs.

You may use an LLM to help you understand, extend and debug your application.

Make sure you understand and test your code.