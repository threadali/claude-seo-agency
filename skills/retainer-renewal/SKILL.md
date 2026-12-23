---
name: retainer-renewal
description: Prepare the renewal of an SEO retainer with an existing client, with a recap of results against the goal, the plan for the next term, a new price with its reason, the dates for giving notice of it and a reply for each kind of pushback. Use whenever a current client's contract or retainer is running out or up for renewal next month, or the user wants to put the fee up, raise prices on existing clients or change the scope for the next term. Also use when asked for a renewal proposal, a contract renewal email, how to renew an SEO retainer, a price increase letter, a rate increase email, or how to answer a client who wants a lower price at renewal.
metadata:
  version: 1.0.0
---

# Retainer renewal

A renewal that arrives as a surprise invoice gets questioned. One that starts 90 days ahead, with results, a plan and a price that is explained, mostly gets signed.

**Source.** Built from the agency method of Ali Sheikh at [Rank Arrow](https://rankarrow.com).

## What you need
- The contract end date, the notice period and what the contract says about price changes.
- The goal, the baseline and the reports for the term. The `client-report` skill writes them.
- The scope and the change request log.
- What the account earns. The `account-profitability` skill works it out.
- How the account stands. The `account-health-check` skill scores it.
- Anything the client has said about next year.

## The timeline
Count back from the renewal date. The dates are starting values, and a longer notice period in the contract wins.

| When | What happens |
|---|---|
| 90 days before | Internal check of health, profit and what should change. Decide what you want |
| 60 days before | The renewal conversation, inside the quarterly review if one falls here. Ask before you propose |
| 45 days before | The renewal proposal goes out |
| 30 days before | The decision date. Any new price has been in writing for at least 30 days |
| Renewal day | New term starts, scope updated, a new baseline recorded for the new goal |

## The method
1. **Restate the engagement in five lines.** Goal, start date, fee, what is in scope and the renewal date.
2. **Decide what you want.** Renew as it is, renew with a changed scope, renew at a new price, or do not renew. An account that loses money and cannot be fixed is handed over with `client-offboarding`.
3. **Recap the term against the goal.** Where it started, where it is, what was delivered, the wins and the misses. Every number carries its source.
4. **Ask the client about next year** before writing the plan. The `quarterly-business-review` skill has the questions.
5. **Set the next goal and three priorities** that follow from what the term showed.
6. **Work out the price.** Run the new scope through `seo-pricing` to get the cost floor and the price. If the price changes, write the reason in one sentence.
7. **Build three options.** The same scope at the new price, a smaller scope at the old price and a larger scope for the new goal.
8. **Write the renewal proposal and the cover email.**
9. **Prepare the replies** for the pushback you expect.

## What the renewal proposal holds

| Section | What it says |
|---|---|
| Where we started and where we are | The goal number at the baseline and today, with sources |
| What we delivered | Deliverables promised against delivered across the term |
| What we learned | Two or three findings that shape the next term, including a miss |
| Next term | The new goal as a number and a date, and three priorities |
| Options and price | Three options with scope, price, term and the outcome each is aimed at |
| Terms and dates | Start date, term, notice period and the date a decision is needed |
| Next step | One action and one date |

## Raising the price
A price rise is fair when the scope has grown, your costs have risen or the first price was set low to start. Say which one it is.

```
Subject. Your SEO retainer from [date]

Hi [name],

Your current term ends on [date]. Over the term, [goal metric] went from [number] to [number], and we delivered [count] of the [count] items in the scope.

From [date] the retainer will be [new price] a month, up from [old price]. The reason is [one sentence, such as the scope now covers three sites instead of one].

If you would rather keep the fee at [old price], the scope would be [smaller scope in one line]. Both options are in the attached proposal, along with the plan for the next term.

Could we talk it through on [date]? I need your decision by [date].

[your name]
```

## When they push back

| They say | Ask first | Then offer |
|---|---|---|
| We cannot pay more | Which part of the work matters most to you? | The old price with a smaller scope, and show exactly what comes out |
| The results were not enough | Which result did you expect to see by now? | Own the misses, show the changed plan, offer a shorter term with a review date |
| Another agency is cheaper | What does their price include each month? | Compare the scopes line by line. Do not match the price. Offer a three month term so they can judge |
| We need to pause | What has changed in the business? | The pause terms in the contract, or a small upkeep scope that protects what was built |
| Nothing at all | Nothing | A message after 3, 7 and 14 days, then a call before the notice date |

## A worked example
A made up client, a physiotherapy group, at the end of a twelve month term.

| Part | What the renewal says |
|---|---|
| Recap | Online bookings from search went from 35 to 58 a month against a goal of 60. Source, the booking system export. 44 of 48 articles delivered. Four waited on approvals |
| Learned | Location pages brought bookings fastest. Articles about treatments brought visits and few bookings |
| Next goal | 80 online bookings a month by next December |
| Priorities | A location page for the fourth clinic, booking page tests, treatment articles cut from four to two a month |
| Price | Hours rise from 32 to 38 because of the fourth clinic. The pricing script gives a cost floor of 1,553 and a price of 3,106, up from 2,494 |
| Options | The same three clinics at 2,494. Four clinics at 3,106, recommended. Four clinics plus a monthly booking page test at 3,658 |
| Dates | Proposal sent 45 days before renewal, decision asked for 15 days later |

The reason for the rise is one sentence the client can repeat to their own boss. "The retainer now covers four clinics instead of three."

## Rules that matter
- Put the renewal date in the calendar on the day the client signs, with reminders at 90, 60 and 45 days.
- Results first, plan second, price third. Never open with the price.
- State misses plainly. A renewal built on a polished story fails at the first hard question.
- One number, one start date and one reason for a price change. No apology and no long defence.
- Always give an option at the old price with a smaller scope. Trade scope for price and never discount.
- Do not raise the price on an account that is red in the health check. Fix the cause first.
- No promised rankings, traffic or revenue for the new term. Estimates are labelled as estimates.
- A contract never renews silently on your side. Even when it rolls over by itself, the client gets a reminder before the notice date.
- Everything here is a draft and a suggestion. The agency owner approves the price and sends the proposal.

## Output format
1. The five line restatement.
2. The timeline with calendar dates worked out from the renewal date.
3. The recap table with sources.
4. The renewal proposal in the seven sections above.
5. The cover email or the price change letter.
6. The replies prepared for the pushback you expect.
7. Blanks and anything not checked, such as a price not yet run or a notice period you have not shown.

## Limits
Notice periods, automatic renewal and price change terms depend on your contract and your country's law, so have a lawyer check the terms. The recap is limited to the reports and numbers you supply.
