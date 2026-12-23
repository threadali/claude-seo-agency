---
name: seo-pricing
description: Price an SEO retainer or project so it covers your costs, leaves a margin and still makes sense for the client, with a cost floor, a value check and three packages. Use when asked how much to charge for SEO, how to price SEO services, SEO retainer pricing, SEO packages, an SEO pricing model, hourly or retainer or project pricing, the cost floor of a scope, or when a client asks for a discount and you need your floor first.
metadata:
  version: 1.0.0
---

# SEO pricing

Price from two sides. Your cost sets the floor. The value to the client sets the ceiling. A good price sits between them, and you know the number you walk away at before the call starts.

**Source.** Built from the agency method of Ali Sheikh at [Rank Arrow](https://rankarrow.com).

## What you need
- The deliverables for a normal month or for the project. The `scope-of-work` skill lists them.
- Who does each part and what an hour of their time costs you.
- Tool and freelancer costs that belong to this client.
- From the intake brief, what one new customer is worth to the client.

If a number is missing, the skill shows the sum with a blank and asks for it. It does not make up costs or market rates.

## The method
1. **List the deliverables** with a quantity for each, such as four articles, one technical fix batch and one report.
2. **Estimate the hours** for each deliverable and each role. Add time for calls, messages and project management. A starting value is 15 percent on top.
3. **Work out the cost floor.** Hours times the loaded hourly cost of each role, plus this client's share of tools, plus freelancers and anything you pay on their behalf.
4. **Price from the margin you need.** Price equals cost divided by one minus the target margin. With a cost of 1,400 and a target margin of 50 percent the price is 2,800. Use your own target. Half is a common starting value for delivery work.
5. **Check the value.** How many extra customers a month would pay back the fee, and is that lift believable for this site in this market? If the fee needs a lift nobody could promise, the scope or the client is wrong.
6. **Check the market.** Where does this price sit next to what the client could buy elsewhere? Use what you know from your own lost and won deals. Mark it not checked if you have no data.
7. **Build three packages** by changing the scope, never the margin. Mark the one you recommend.
8. **Set the terms that protect the price.** Minimum term, notice period, payment in advance, a yearly price review and what triggers a new quote.

The loaded hourly cost of a person is their yearly pay plus their share of overheads, divided by the hours they really bill in a year. Most teams bill 60 to 70 percent of paid hours. Use your own figure.

## Do the sum with the script
When the hours and costs are in a table, let the script do the arithmetic so no number is rounded by eye. Save the deliverables as a CSV with the columns `deliverable`, `quantity`, `role`, `hours_each` and `hourly_cost`. Run the script from this skill's folder. Use `python3` where `python` is not found.

```
python scripts/price_retainer.py assets/sample-scope.csv --tools 120 --customer-value 900 --discount 20
```

The output for the sample scope, as printed.

```
Cost table
deliverable                    qty  role             hours  per hour        cost
Article                          4  writer            20.0     25.00      500.00
Technical fix batch              1  seo lead           6.0     40.00      240.00
Monthly report                   1  seo lead           3.0     40.00      120.00
Client call and prep             1  seo lead           3.0     40.00      120.00

Delivery hours                 32.0
  seo lead                     12.0
  writer                       20.0
Delivery cost                    980.00
Calls and management, 15%        147.00
Tools and direct costs           120.00
COST FLOOR                     1,247.00   never sell below this
PRICE at 50% margin            2,494.00   cost floor divided by (1 minus 0.50)

What other prices leave you
       price       profit   margin
    1,781.43       534.43      30%
    2,078.33       831.33      40%
    2,494.00     1,247.00      50%
    3,117.50     1,870.50      60%

Value check. One new customer is worth 900.00 to the client.
The fee is paid back by 2.8 new customers a month. Ask whether that lift is believable for this site.

Discount check. 20% off the price is 1,995.20.
Your margin falls from 50% to 38%. Profit falls from 1,247.00 to 748.20.
To keep the margin at that price, cut the scope until the cost floor is 997.60.
```

The script stops with a plain message when a column is missing or a number cannot be read. It never fills a gap with a guess.

## A worked example
The same sample turned into three packages. Each package was run through the script, so the margin is 50 percent in all three and only the scope changes.

| Package | Scope each month | Cost floor | Price | Customers that pay it back |
|---|---|---|---|---|
| Starter | 2 articles, 1 fix batch, report, call | 959.50 | 1,919 | 2.1 |
| Recommended | 4 articles, 1 fix batch, report, call | 1,247.00 | 2,494 | 2.8 |
| Full | 6 articles, 2 fix batches, report, call | 1,810.50 | 3,621 | 4.0 |

The client asked for 20 percent off the recommended package. The answer is the starter package at 1,919, which is 23 percent lower and keeps the margin. The other trades are a twelve month term or three months paid in advance for a smaller reduction that you choose. The walk away number is 1,247.

## Pricing models

| Model | Fits when | Watch for |
|---|---|---|
| Monthly retainer | Ongoing SEO with a steady rhythm of work | Scope drift. Review the scope every quarter |
| Fixed project | One clear job such as an audit or a migration | Underestimated hours. Write the assumptions down |
| Paid pilot | A new or cautious client, or a caution verdict from the fit check | A pilot with no exit test. Agree what success means first |
| Hourly | Advice and small tasks | Clients judging hours instead of results |
| Pay on results | Rarely | You do not control their site, their sales team or the search engine. Take it only with a base fee |

## Rules that matter
- Never sell below the cost floor. A client you lose money on takes hours from the ones who pay.
- A lower price means a smaller scope. Same scope at a lower price teaches the client to ask again.
- Show the client deliverables and outcomes, not your hours.
- Keep pass through costs, such as paid tools bought for them or ad spend, as separate lines.
- Write the walk away number down before the call and do not change it during the call.
- A price is checked again once real hours exist. The `account-profitability` skill sets the fee against the time spent.
- Use the currency the user works in. Do not convert unless asked.

## Output format
1. A cost table with deliverable, role, hours, hourly cost and line cost.
2. The cost floor, the target margin and the price, with the sum shown.
3. The value check in two lines.
4. Three packages in a table with scope, price, term and the outcome each is aimed at.
5. The walk away number and the trades you would accept instead of a discount.
6. Assumptions and anything marked not checked.

## Limits
The numbers are only as good as the costs and hours you give. Starting values such as the 15 percent and the 50 percent are defaults to replace with your own. This is not tax, accounting or legal advice.
