# Data and Pricing Notes

## Working with prices

Use Python to calculate costs. 

Use integer cents or Python's `Decimal` to avoid rounding errors.

For example:

- 22000 cents = €220.00
- 12500 pence = £125.00

Convert all costs to EUR before calculating the total. Explain how you round prices.

## Calculating costs

Pay attention to how each price is defined.

| Item | How to calculate the cost |
|---|---|
| Return flight | Price per person × number of travelers |
| Hotel | Price per room per night × rooms × nights |
| Activity per person | Price × number of participants |
| Activity per group | Price for the whole group |

A return flight already includes both journeys. Do not multiply the price by two again.

## Checking availability

Before selecting an option, check:

- Available flight seats.
- Available hotel rooms and room capacity.
- Check-in and check-out dates.
- Activity dates, times and group capacity.

Use Python date objects to work with dates.

Keep the option IDs, dates, prices and currencies in your search results. The Travel Concierge will need this information later.

![Data workflow](../img/phase02-data.svg)