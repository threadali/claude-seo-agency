---
name: account-health-check
description: Score the health of each client account as green, amber or red from results, relationship, engagement, money and scope signals, name the accounts at risk of leaving and write a save plan for each. Use when asked for a client health score, which clients are at risk, how to reduce client churn at an agency, client retention, the client has gone quiet, the client is unhappy, an account review across all clients, or how to save a client who wants to cancel.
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
- Invoice dates and payment dates.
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

## The save plan
1. **Call, do not email.** The agency owner or the most senior person on the account calls within two working days.
2. **Ask and listen first.** What has changed? What would make this worth it for you?
3. **Fix what is yours to fix** and say by when.
4. **Reset the plan** if the goal or the business changed. The `quarterly-business-review` skill does this.
5. **Put it in writing** the same day with owners and dates.
6. **Check again in 14 days.**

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
