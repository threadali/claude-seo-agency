---
name: account-profitability
description: Show which client accounts make money and which are over serviced, from the fee, the hours sold and the hours your team really spent, with the margin and the effective hourly rate of each account, the billable share of each person and a fix for every account below target. Use whenever the user wonders whether a client or the agency is making money, feels busy but not profitable, sets fees against hours spent, or asks which client is worth keeping. Also use when asked about agency profitability, profit by client, which clients are losing money, over servicing, the utilization rate or billable hours of the team, the effective hourly rate, agency capacity planning, or whether there is room to take on another client.
metadata:
  version: 1.0.0
---

# Account profitability

A retainer that made sense on the day it was sold can lose money six months later, one extra call and one free favour at a time. This check sets each fee against the hours the team really spent and says what to do about every account below target.

**Source.** Built from the agency method of Ali Sheikh at [Rank Arrow](https://rankarrow.com).

## What you need
- A list of client accounts with the fee for the period, the hours the price was built on and the direct costs. The `seo-pricing` skill gives the hours.
- Time by person and client for the same period, from a time tracker or an honest estimate.
- What an hour of each person costs you. `seo-pricing` explains the loaded hourly cost.
- The hours each person had available in the period.

No time tracking yet? Have the team log two normal weeks, then scale to a month and mark every number as an estimate. Do not guess hours for people.

## The method
1. **Restate the check in five lines.** The period, the accounts, where the time data came from, the target margin and what is missing.
2. **Set hours spent against hours sold** for every account.
3. **Work out the cost.** Hours times the loaded hourly cost of each person, plus the direct costs of that client.
4. **Work out the profit, the margin and the effective hourly rate.** The script below does all three.
5. **Find the cause** for every account below target, using the table of causes. A low margin has a reason, and the reason decides the fix.
6. **Pick the fix** and name who acts and by when.
7. **Check the team.** The billable share of each person against the target you set.
8. **Check how much rests on one client.** A client above a quarter of all fees is a risk to plan for.
9. **Check the room for new work.** Free hours are the available hours times your billable target, minus the hours already sold.

## The numbers

| Number | The sum | How to read it |
|---|---|---|
| Margin | Fee minus cost, divided by the fee | Below your target means a decision is due |
| Effective hourly rate | Fee divided by hours spent | The lowest rate shows who gets the most work for the least money |
| Over servicing | Hours spent minus hours sold, divided by hours sold | Above 10 percent for two months running is a pattern, not a busy month |
| Billable share | Hours on client work divided by hours available | Most delivery staff land at 60 to 70 percent. Leads and owners sit lower |
| Share of fees | One client's fee divided by all fees | Above 25 percent, plan for what happens if they leave |

The 10, the 60 to 70 and the 25 are starting values. Replace them with your own.

## Causes and fixes

| Cause | How it shows | Fix |
|---|---|---|
| Scope creep | Hours are over and the change log shows extras nobody priced | Use the swap or add on reply in `scope-of-work` from today |
| Priced too low | Hours match what was sold and the margin is still under target | A new price at the next renewal with `retainer-renewal`, or a smaller scope now |
| Rework | The same deliverable shows up in the time log again and again | Approve briefs before drafts and write the done test into the plan |
| Wrong person | Senior hours on routine tasks | Write the procedure with `agency-sop` and hand the task down |
| Too much talk | Calls and messages take more than a fifth of the hours | Set the call rhythm in the scope and let the weekly update replace ad hoc calls |
| Slow client | Work stops and restarts while waiting for input | Use the chase rules in `seo-delivery-plan` and move dates in writing |
| Under delivery | Far fewer hours spent than sold | Check that the client got every deliverable before calling it profit |

## Run the numbers with the script
Save the accounts as a CSV with the columns `client`, `fee`, `hours_sold` and `direct_costs`. Save the time as a CSV with the columns `client`, `person`, `hours` and `hourly_cost`. Time logged to a name that is not in the accounts file counts as internal time. Run the script from this skill's folder. Use `python3` where `python` is not found.

```
python scripts/account_profit.py assets/sample-accounts.csv assets/sample-time.csv --capacity "Sara=140,Omar=130"
```

The output for the sample month, as printed.

```
Profit by account, lowest margin first
client                      fee   sold  spent   over     cost   profit  margin per hour
Kestrel Roofing           2,400   30.0   55.0    83%    1,960      440     18%       44
Northgate Dental          1,900   24.0   23.0    -4%      830    1,070     56%       83
Harbor Physio             2,800   34.0   35.0     3%    1,190    1,610     57%       80
Lumen Law                 3,500   36.0   34.0    -6%    1,210    2,290     65%      103
Pine and Oak Furniture    1,500   20.0   13.0   -35%      445    1,055     70%      115
sold and spent are hours. over is hours spent above hours sold. per hour is the fee divided by hours spent.

All accounts. Fees 12,100, profit 6,465, margin 53%, target 50%.

What needs a decision
Kestrel Roofing. Margin 18% is below the 50% target. The fee for this workload would be 3,920. Over serviced by 83%, which is 25.0 hours given away.
Lumen Law. It is 29% of all fees, above the 25% line for one client.
Pine and Oak Furniture. Only 65% of the sold hours were used. Check that the client got what they paid for.

Hours by person
person           client  internal  capacity     billable
Omar               87.0      18.0     130.0          67%
Sara               73.0      22.0     140.0          52%
Internal time in the file 40.0 hours.
```

## A worked example
Reading the sample. Four accounts are above the 50 percent target, so the agency looks healthy at 53 percent overall. One account hides inside that average.

| Account | What the numbers say | Cause found | Fix, owner and date |
|---|---|---|---|
| Kestrel Roofing | 55 hours spent against 30 sold, margin 18 percent, 44 an hour | The change log shows four extra requests in the month, none priced. Two long calls a week | Agency owner calls this week. Extras go through swap or add on from today. Price moves to 3,920 at renewal or the scope is cut to 30 hours |
| Lumen Law | 29 percent of all fees | Not a fault. A risk | Keep its health check weekly and put the next two new clients ahead of any expansion here |
| Pine and Oak Furniture | 13 hours spent against 20 sold | Two articles waited on client approval and were not written | Not profit. Deliver the two articles next month and chase the approvals |
| Sara | 52 percent billable against 140 hours | 22 internal hours, mostly proposals and hiring | Fine for a lead this month. Check again next month |

Room for new work. With a billable target of 65 percent the team has 175.5 billable hours. 144 are sold, so 31.5 are free. A new client built on 30 hours fits. A second one does not until Kestrel Roofing is back to its sold hours.

## Rules that matter
- Time data is for pricing and planning. Never use it to rank or punish people, and tell the team so, or the hours will stop being honest.
- One bad month is noise. Look at three months before changing a price.
- Fix the cause before the price. A price rise on top of scope creep only buys a few months.
- Never cut the service quietly to rescue a margin. A scope change is agreed in writing.
- A profitable account can still be at risk. Read this next to `account-health-check`.
- These notes are internal. Nothing here goes to a client.
- Every fix is a suggestion. The agency owner decides on prices, scopes and whether a client should go.

## Output format
1. The five line restatement.
2. The table by account, lowest margin first, with fee, hours sold, hours spent, cost, profit, margin and effective hourly rate.
3. For each account below target, the cause with its evidence, the fix, who acts and by when.
4. The team table with client hours, internal hours and billable share.
5. Free hours and whether a new client of your usual size fits.
6. What is estimated and what is not checked.

## Limits
The result is only as good as the time data. The script counts direct costs and people's time. Rent, software for the whole agency and other overheads are covered only if they are inside your loaded hourly cost. This is a management view and not accounting or tax advice.
