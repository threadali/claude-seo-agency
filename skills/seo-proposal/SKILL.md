---
name: seo-proposal
description: Write an SEO proposal from an intake brief or audit findings, with the client's situation, the evidence, scope by phase, three priced options, risks, terms and one next step, and handle the price conversation without discounting. Use when asked to write an SEO proposal, for an SEO proposal template, a pitch for an SEO client, to quote this SEO project, an SEO retainer proposal, they want a discount, how to answer a counter offer, or what to send when the proposal has gone quiet.
metadata:
  version: 1.0.0
---

# SEO proposal

A proposal is the client's own problem played back with proof, followed by a plan they can say yes to. It sells the work, the timeline and the reporting. It never sells a ranking.

**Source.** Built from the agency method of Ali Sheikh at [Rank Arrow](https://rankarrow.com).

## What you need
- The intake brief. The `client-intake` skill writes it.
- Findings from an audit or at least a first look at the site, with the numbers and where each came from.
- A go or caution verdict from `client-fit-check`.
- Prices from `seo-pricing`. If there are none yet, leave price blanks and say so.

## The proposal, section by section
1. **Summary.** Their situation, the opportunity, what you will do, how long it takes, what they can expect to see and the next step. Six sentences at most. Write it last.
2. **What we found.** Three to five findings from their own site and market, each with a number and its source. This is where trust is won.
3. **The plan by phase.** What happens in month one, in months two and three, and after that. Deliverables with quantities, not activities.
4. **What we need from you.** Access, approvals, a named decision maker and how fast they answer.
5. **Three options.** Starter, recommended and full, with the scope, price, term and the outcome each is aimed at. Mark the recommended one.
6. **Risks and assumptions.** What could change the plan and what you will do if it does.
7. **Terms.** Payment schedule, minimum term, notice period, reporting rhythm and who owns the deliverables.
8. **Next step.** One action and one date.

## The template
A fill in template for all eight sections, weak and strong findings side by side and the cover email are in `references/proposal-template.md`. Read it when you need the full layout. The rules below still decide what goes in.

## Rules that matter
- Use their words. Quote the goal from the brief exactly.
- Every claim about their site carries a source. A finding you cannot show is cut.
- No promised rankings, traffic or revenue. Say what work will be done, by when, and how progress will be reported.
- Give ranges for results only when you can show what they are based on, and label them as estimates.
- Keep it short. Most proposals are read on a phone between meetings.
- A cautious client gets a small paid pilot with a clear exit test before a retainer.
- Nothing is sent or signed by this skill. The agency owner approves every proposal.

## When they ask for a discount
1. **Find the real limit first.** Is it budget, risk or needing someone else's approval? Ask before answering.
2. **Trade, never discount.** Offer a smaller scope, a longer term, payment in advance, milestone billing or an approved case study in return for a better price.
3. **Hold the floor.** Know the walk away number from `seo-pricing` before the call.
4. **Write it down the same day.** Every agreed change goes to the client in writing.
5. **Check anything unusual** against `client-fit-check` before agreeing.

## After the proposal is sent

| When | Message | What it carries |
|---|---|---|
| Day 2 | Confirm it arrived | One line and one question that is easy to answer |
| Day 5 | Something useful | One new finding from their own data, no pressure |
| Day 10 | A smaller step | A 15 minute walk through or a reduced scope |
| Day 17 | Close the loop | Say you assume the timing is wrong, leave the door open and set a date to check back |

Every message adds something. "Just checking in" alone is not a follow up. Stop at once on a clear no and note the reason.

## Work out the follow up dates
The script turns the send date into the four follow up dates and moves any that land on a weekend. Run it from this skill's folder. Use `python3` where `python` is not found.

```
python scripts/followup_dates.py 2026-01-13
```

The output, as printed.

```
Proposal sent on 2026-01-13, Tuesday
Day 2   2026-01-15 Thursday  Confirm it arrived. Send one line and one question that is easy to answer.
Day 5   2026-01-19 Monday    Something useful. Share one new finding from their own data, with no pressure. Moved off the weekend.
Day 10  2026-01-23 Friday    A smaller step. Offer a 15 minute walk through or a reduced scope.
Day 17  2026-01-30 Friday    Close the loop. Say you assume the timing is wrong, leave the door open and set a date to check back.
Stop at once on a clear no and note the reason.
```

## Output format
1. The proposal in the eight sections above, ready to paste into your own template.
2. A short cover email, five lines at most.
3. A list of every claim with its source, so you can check it before sending.
4. Blanks listed plainly, such as a price not set or a finding not checked.
5. The follow up dates worked out from the day you plan to send.

## Limits
The proposal is a draft. Terms are business terms, not legal advice, so have your contract reviewed by a lawyer. Findings are limited to the data you supplied and what is public.
