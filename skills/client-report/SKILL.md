---
name: client-report
description: Write the weekly update and the monthly SEO report a client actually reads, leading with the goal number, then what was delivered against the scope, what changed and why, what comes next and what you need from them. Use when asked for a client report, a monthly SEO report for a client, an SEO report template, a weekly client update, a status update email, an agency report, a white label SEO report, or the cover email that goes with a report.
metadata:
  version: 1.0.0
---

# Client report

A client report answers four questions in this order. Are we getting closer to the goal? What did you do for the money? What happens next? What do you need from me? Everything else is an appendix.

**Source.** Built from the agency method of Ali Sheikh at [Rank Arrow](https://rankarrow.com).

## What you need
- The goal and the baseline from onboarding. The `client-onboarding` skill records them.
- This period's numbers from Search Console, analytics and the rank tracker, as exports or pasted figures.
- The task board or work log for the period. The `seo-delivery-plan` skill keeps it.
- The scope, to show delivered against promised.

## Set once and keep
Agree one goal metric with the client, a fixed set of KPIs, fixed data sources and the report day. Changing definitions in the middle of an engagement destroys trust. If a definition must change, say so in the report and show both versions for one period.

## The weekly update
Five lines, sent on the same day each week.

```
Done this week. [finished items, each a real thing]
Next week. [what starts or ships]
Waiting on you. [item, sent on date, needed by date]
Worth knowing. [one number or event, only if there is one]
Decisions needed. [the question and your recommendation]
```

If nothing is waiting on the client, write "Nothing needed from you this week" so they know it was checked.

## The monthly report, step by step
1. **Pull the numbers** for a window that ends three days back, because search data arrives late. State the exact dates.
2. **Compare** with last month, with the same month last year for seasonal businesses, and with the baseline.
3. **Split before you conclude.** Brand against non brand searches, and by topic group or page type.
4. **Explain every real change** by the work or the event behind it. If you do not know why, say what you checked and what you will check next.
5. **List the work delivered** against the scope, item by item, with what was promised and what shipped.
6. **Write the next month's priorities,** three to five, each tied to something shown in the data.
7. **List what you need from the client** with a date for each.
8. **Write the summary last** and put it first.

## A filled example
A weekly update, a full monthly report and its cover email for a made up client are in `references/report-example.md`. Read it when you want to see how a miss and an unexplained drop are written.

## Rules that matter
- Lead with the goal metric. Traffic, rankings and work done are context.
- No surprises in a report. Bad news reaches the client by call or message before the report does. The `difficult-client-message` skill writes that message.
- Own the setbacks. What happened, why, and what you are doing about it.
- Brand traffic is not SEO growth you can claim. Keep it out of non brand results.
- Show percent and absolute change together. A 200 percent rise from 2 to 6 is still 4.
- Impressions up with clicks flat is common now that AI answers close more searches. Say it before the client asks.
- Never mix Search Console clicks and analytics sessions in one line without labels.
- Cut any number nobody can act on.
- A number you could not get is marked not checked. Never estimate it quietly.
- The report and its email are drafts. A person reads and sends them.

## Output format
1. **Summary.** Three to five sentences with the goal metric, the reason for the change and what is next.
2. **Goal and KPIs.** A table with metric, this period, last period, change and baseline.
3. **Delivered against scope.** A table with deliverable, promised, delivered and a note.
4. **What changed and why.** Wins and drops by topic group, each with its cause.
5. **Next month.** Three to five priorities.
6. **Needed from you.** Items with dates.
7. **Notes.** Date range, sources, definitions and anything not checked.
8. **Cover email.** Five lines at most with the headline number and the one thing you need from them.

For a white label report, leave out the agency name and keep the sources and definitions.

## Limits
The report uses the data you provide and does not connect to accounts on its own. If you also have the Page One set installed, its `seo-reporting` skill goes deeper on the search data. This skill is the wrap the client reads.
