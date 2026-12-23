---
name: account-health-check
description: Score the health of each client account as green, amber or red from results, relationship, engagement, money and scope signals, name the accounts at risk of leaving and write a save plan for each. Use when asked for a client health score, which clients are at risk, how to reduce client churn at an agency, client retention, the client has gone quiet, the client is unhappy, a churn risk review of every account, or how to save a client who wants to cancel.
metadata:
  version: 1.0.0
---

# Account health check

Clients rarely leave without warning. The signs show up weeks ahead in how they reply, pay and ask. This check reads those signs across every account, on a fixed rhythm, so you act while there is still time.

**Source.** Built from the agency method of Ali Sheikh at [Rank Arrow](https://rankarrow.com).

## What you need
For each client, as much of this as you have.
- The last two or three reports and the goal. The `client-report` skill writes the reports.
- Recent call notes and messages.
- Invoice dates and payment dates. The `invoice-chase` skill lists them with a payment record for each client.
- The scope and the change request log.
- The contract end or renewal date.

A signal you have no data for is marked not known. It does not count as green.

## The five signal groups

| Group | Green | Amber | Red |
|---|---|---|---|
| Results | Goal metric on or ahead of plan | Flat for two months, or behind plan with a known cause | Falling for two months, or no result the client can name after 90 days |
| Relationship | Decision maker joins calls and speaks well of the work | Contact changed, or decision maker absent for two calls | New boss reviewing agencies, complaint raised, or praise turned to silence |
| Engagement | Replies within the agreed time and approvals on time | Slower replies, calls moved, approvals late | Calls skipped, reports unopened, questions about what they are paying for |
| Money | Invoices paid on time | One late payment or a request to pause | Two late payments, a discount demand, or a request for the contract terms |
| Scope | Work matches the scope | Regular extra requests, or delivery slipping on your side | Mismatch between what they think they bought and what is delivered |

## The method
1. **List every active account** with its fee and renewal date.
2. **Score each group** green, amber or red, with the evidence for each score.
3. **Set the account's overall health** by the rule below.
4. **Order the list** by risk first and by fee second.
5. **Find the cause, not the symptom.** A quiet client is a symptom. Ask what changed, on their side or on yours.
6. **Write a save plan** for each red and each amber account.
7. **Set the next check date.** Every month for all accounts, every week for red ones.

## Overall health

| Health | When |
|---|---|
| Green | No red and at most one amber |
| Amber | Two or more ambers, or one red outside money |
| Red | Any red in money, two or more reds, or the client has said they are thinking of leaving |

An account inside 90 days of its renewal date moves up one level of attention whatever its score.

## Score the list with the script
Once each account has its five scores, the script applies the overall rule, orders the list and adds up the fee at risk. Save the scores as a CSV with the columns `client`, `fee`, `renewal_date`, `results`, `relationship`, `engagement`, `money` and `scope`. Each signal holds green, amber, red or unknown. Run the script from this skill's folder. Use `python3` where `python` is not found.

```
python scripts/health_score.py assets/sample-accounts.csv --today 2026-01-20
```

The output for the sample list, as printed.

```
Account health on 2026-01-20, ordered by risk then fee
client                      fee  renewal  RREMS  health notes
Kestrel Roofing           2,400     161d  GARRA  red    
Northgate Dental          1,900      54d  AGAGG  amber  renewal inside 90 days
Lumen Law                 3,500      39d  GGGGA  green  renewal inside 90 days
Harbor Physio             2,800     253d  GGGGG  green  
Brightside Dental         2,200     314d  G??GG  green  not known relationship, engagement
Pine and Oak Furniture    1,500     none  A??GG  green  not known relationship, engagement
RREMS is results, relationship, engagement, money, scope. G green, A amber, R red, ? not known.

Accounts 6. Red 1, amber 1, green 4.
Monthly fee at risk 4,300 of 14,300 (30%). Red 2,400, amber 1,900.
Green on thin data, check these before trusting the score. Brightside Dental, Pine and Oak Furniture.
Write a save plan for Kestrel Roofing, Northgate Dental.
Next check for red accounts 2026-01-27. Next check for all accounts 2026-02-19.
```

The scores themselves are your judgement and need evidence. The script only does the rule and the sums.

## The save plan
1. **Call, do not email.** The agency owner or the most senior person on the account calls within two working days.
2. **Ask and listen first.** What has changed? What would make this worth it for you?
3. **Fix what is yours to fix** and say by when.
4. **Reset the plan** if the goal or the business changed. The `quarterly-business-review` skill does this.
5. **Put it in writing** the same day with owners and dates.
6. **Check again in 14 days.**

## A worked example
The save plan for Kestrel Roofing from the sample list. Engagement and money are red and the fee is 2,400 a month.

| Part | What the plan says |
|---|---|
| Evidence | One invoice paid 24 days late and one still open at 36 days. The last two monthly calls were moved by the client. The contact asked in an email what the fee covers |
| Likely cause | Not known yet. The questions about the fee point to value they cannot see, and the late payments may be cash flow. Ask before assuming |
| Caller | The agency owner, by Thursday |
| Questions | What has changed for the business since we started? Which result would make this clearly worth the fee? Is the invoice timing a problem we can fix with a different billing date? |
| Ours to fix | Send the delivered against scope table for the last three months. Move the report to a ten minute call so the work is seen |
| In writing | Recap the same day with owners and dates. No discount offered |
| Next check | 14 days after the call, and every week until the account is amber |

## Rules that matter
- Evidence for every score. "Feels off" goes in the notes as a question to check, not as a red.
- Results alone do not keep a client. Good numbers with a silent decision maker is still amber.
- Do not answer a relationship problem with a discount. Find the cause.
- A client who should leave can leave well. If the fit is wrong, say so and use `client-offboarding`.
- These notes are internal. Nothing here is sent to a client.
- The plan is a suggestion. The agency owner decides who calls and what is offered.

## Output format
1. A table of all accounts with fee, renewal date, the five scores and overall health, ordered by risk.
2. For each red or amber account, the evidence, the likely cause and what is not known.
3. A save plan for each with the caller, the questions to ask, the fixes and the dates.
4. Fee at risk in total.
5. The date of the next check.

## Limits
The check sees only the data you give it. It cannot read tone on a call unless the notes record it, and it cannot know what a client has decided in private. A green score lowers the odds of a surprise. It does not remove them.
