# Phase 06 — System Integration

## Goal

Connect all components to produce a complete travel plan that meets the user's requirements and budget.

## Your tasks

1. Connect the Travel Concierge to the four A2A agents.
2. Use flight information to determine hotel dates and available activity times.
3. Find suitable hotels and at least two local activities.
4. Use the Currency Agent to convert foreign costs to euros.
5. Calculate the total cost and remaining budget using Python.
6. Check that the selected options are available and the schedules do not overlap.
7. If the trip is over budget, try cheaper options and calculate the total again.
8. Generate the final itinerary using information returned by the agents.

## Design choices

Your group decides:

- How to coordinate the specialist agents.
- Which independent searches can run in parallel.
- How to compare and select travel options.
- How to revise an itinerary that is over budget.
- How to present the final travel plan.

For example, the supplied travel data supports the following combinations:

| Travel plan | Total cost |
|---|---:|
| F1, H1, T1, T2 | €1,100 |
| F2, H2, T3, T4 | €740 |

With a budget of €800, the first plan is too expensive. The Travel Concierge should identify this problem and consider cheaper options.

These are examples, not required results. Do not hardcode the final selections.

Limit the number of revision attempts. If no suitable plan exists, explain why. If information is missing or a required agent is unavailable, do not invent results.

## Checkpoint

You should be able to demonstrate that:

- All components work together using A2A, MCP, direct tools and internal subagents.
- The final itinerary includes return flights, three hotel nights and at least two activities.
- The selected options match the travel dates, group size and preferences.
- Original prices, exchange rates, converted costs, total cost and remaining budget are correct.
- The Travel Concierge can detect an over-budget plan and consider cheaper options.
- The final itinerary is supported by actual agent responses, option IDs and task IDs.

Clearly state which expenses are not included. Remind the user that the travel data is simulated and no real bookings have been made.

## Resources

Use the supplied reference request, itinerary example and cost ledger example.

Use these files to understand the expected information, not as fixed answers. Build your own travel planning and budget revision logic.