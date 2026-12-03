# Simulated Travel Data

The supplied travel data is fictional. Use it to build and test your application.

The travel dates are 15–18 March 2027.

## Understanding the data

| Data | Description |
|---|---|
| Flights | Return flights, prices and available seats. |
| Hotels | Room prices, capacity and available dates. |
| Activities | Prices, schedules and group capacity. |
| Exchange rates | Fixed rates for currency conversion. |

Prices are stored as integers in cents or pence.

For example, 12500 means €125 or £125, depending on the currency.

Exchange rates are stored as decimal strings.

## Important details

- Flight prices include the return journey for one person.
- The hotel field `available_until` shows the latest possible check-out date.
- The check-out day does not count as an additional night.
- A group activity price covers the whole group, within the activity's capacity.

The simulated exchange rate is:

**1 GBP = 1.20 EUR**

## Example travel plans

The following combinations can be used to test your application.

| Flight | Hotel | Activities | Total cost |
|---|---|---|---:|
| F1 | H1 | T1, T2 | €1,100 |
| F2 | H2 | T3, T4 | €740 |

## Testing different situations

| Test | Expected result |
|---|---|
| Budget of €1,500 | Find a suitable travel plan. |
| Budget of €800 | Find a cheaper travel plan. |
| Budget of €100 | Explain that no suitable plan is available. |
| Flight F3 | Not enough seats. |
| Hotel H3 | Not available. |
| Activity T5 | Not available. |

Use these examples to check your results. Do not hardcode the answers in your application.

Do not change the travel data during searches or make real bookings.