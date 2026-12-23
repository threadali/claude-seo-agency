---
name: client-onboarding
description: Onboard a new SEO client in the first 30 days with a welcome message, an access checklist, a kickoff call agenda, a baseline snapshot and a 30 60 90 day plan. Use when asked for an SEO client onboarding checklist, a client onboarding process, a kickoff meeting agenda, a welcome email for a new client, what access to request from an SEO client, a 30 60 90 day SEO plan, or when a client has just signed and you need to know what happens next.
metadata:
  version: 1.0.0
---

# Client onboarding

The first 30 days decide whether a client stays. Onboarding gets access sorted, sets how you will work together, records where things stand before you touch anything and delivers one visible win early.

**Source.** Built from the agency method of Ali Sheikh at [Rank Arrow](https://rankarrow.com).

## What you need
- The signed scope. The `scope-of-work` skill writes it.
- The intake brief and the proposal.
- The names and roles of the people on both sides.

## The first 30 days

| When | What happens | Who |
|---|---|---|
| Day 0 | Welcome message with what happens this week and the access list | Agency |
| Days 1 to 5 | Access granted and tested, shared folder and channel opened | Client, then agency |
| Day 5 to 7 | Kickoff call | Both |
| Day 7 | Recap with decisions, owners and dates sent within 24 hours | Agency |
| Days 7 to 14 | Baseline snapshot and first quick win delivered | Agency |
| Day 14 | Short check in on access gaps and the plan | Both |
| Day 30 | First report and the 30 60 90 day plan confirmed | Agency |

## Put dates on the first 90 days
The script turns the start date into a dated timeline and moves anything that lands on a weekend. Run it from this skill's folder. Use `python3` where `python` is not found.

```
python scripts/onboarding_dates.py 2026-01-12 --client "Harbor Physio"
```

The output, as printed.

```
Onboarding dates for Harbor Physio, day 0 is 2026-01-12, Monday
day   date        weekday    who                  what happens
0     2026-01-12  Monday     agency               Send the welcome message and the access list
3     2026-01-15  Thursday   agency               First chase for any access still missing
4     2026-01-16  Friday     client, then agency  Access granted and tested, shared folder and channel open
7     2026-01-19  Monday     both                 Kickoff call, 45 minutes, agenda sent two days ahead
7     2026-01-19  Monday     agency               Second chase for any access still missing
8     2026-01-20  Tuesday    agency               Recap with decisions, owners and dates, within 24 hours of the call
10    2026-01-22  Thursday   agency               Access still missing? Tell the client which deliverable moves and by how many days
14    2026-01-26  Monday     agency, then both    Baseline snapshot saved, first quick win delivered, short check in
30    2026-02-11  Wednesday  agency               First report sent and the 30 60 90 day plan confirmed
60    2026-03-13  Friday     agency               End of the first full cycle of scoped work
91    2026-04-13  Monday     both                 Early results against the baseline and the first review of the plan
No change goes live on the site before the baseline is saved.
```

## The access list
Ask for each as a named user at the lowest level that lets you do the job. Never ask for a shared password.

| Access | Level to ask for | Why |
|---|---|---|
| Google Search Console | Full user | Queries, pages, indexing, sitemaps |
| Analytics, such as GA4 | Viewer or analyst, editor only if you will set up tracking | Traffic, leads and sales from search |
| Tag manager | Edit, with publish kept by the client if they prefer | Tracking fixes |
| Website CMS | Editor, or admin only if the scope includes technical changes | Publishing and on page changes |
| Business profile, such as Google Business Profile | Manager | Local visibility |
| Hosting, CDN and DNS | Read only unless a task needs more | Speed, redirects, security headers |
| Ad accounts | Read only | Search terms and landing page data |
| CRM or lead records | Read only or a monthly export | Which leads became customers |
| Brand files and style guide | Shared folder | Voice, claims that are allowed, images |
| Past reports and the last agency's work | Shared folder | What was done, links built, any disavow file |

Record who granted each access and on what date. Test each one the day it arrives.

## The kickoff call agenda
Forty five minutes. Send it two days ahead.

1. The goal in the client's words, as a number and a date.
2. How success will be measured and where the numbers come from.
3. The first 90 days in plain steps.
4. Who does what on both sides and who approves.
5. How you will talk. Channel, reply times, the report day, the regular call.
6. What you need from them and by when.
7. Risks you already see.
8. Questions.

The `client-call-notes` skill turns the recording into the recap.

## The baseline snapshot
Before any change goes live, record organic clicks and impressions for the last three and twelve months, the top pages and queries, leads or sales from search, indexed page count, the main technical faults, the tracked keyword positions and the date. Every later report is measured against this.

## The 30 60 90 day plan
- **First 30 days.** Access, baseline, tracking fixes, the faults that block everything else and one quick win the client can see.
- **Days 31 to 60.** The first full cycle of the scoped work, with approvals running to the agreed turnaround.
- **Days 61 to 90.** The second cycle, early results against the baseline and the first review of what to keep, change or drop.

## Ready made messages
The welcome message, the three access chases, the kickoff recap and a note on choosing the first quick win are in `references/messages.md`. Adapt them and send them yourself.

## Rules that matter
- No work on the live site before the baseline exists.
- Chase missing access on day 3 and day 7. On day 10 tell the client plainly which deliverable moves and by how many days.
- Passwords and tokens never go in documents, chat or notes. Use a password manager or named user accounts.
- One named contact on each side. Everything else is copied to them.
- Nothing promised in the sale is left out of the plan. Read the proposal again and check.
- Messages are drafts. A person sends them.

## Output format
1. The welcome message, ready to adapt and send.
2. The access list as a table with level, status, granted by and date.
3. The kickoff agenda with the names filled in.
4. The baseline snapshot as a table, with anything not yet available marked not checked.
5. The 30 60 90 day plan with an owner and a date on every line.
6. Risks and open questions.

## Limits
The skill cannot grant or test access itself. Baseline numbers come from the exports or access you provide, and anything it could not see is marked not checked.
