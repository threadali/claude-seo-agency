---
name: seo-delivery-plan
description: Turn a signed SEO scope or retainer into a month by month delivery plan and a task board where every task has an owner, a due date, a done test and the approval it needs, so nothing waits unseen on the client or the team. Use whenever the user asks what the team should do this month or next month for a client, how to split the deliverables of a retainer across people and weeks, or why client work keeps slipping. Also use when asked for an SEO delivery plan, an SEO project plan, a monthly SEO task list, an SEO workflow for an agency, SEO project management, a content production pipeline, or a check of the task board.
metadata:
  version: 1.0.0
---

# SEO delivery plan

Clients leave agencies that miss dates more often than agencies that miss rankings. A delivery plan turns the scope into tasks small enough to finish, puts a name and a date on each and shows what is waiting on whom.

**Source.** Built from the agency method of Ali Sheikh at [Rank Arrow](https://rankarrow.com).

## What you need
- The scope of work with its deliverables and rhythms. The `scope-of-work` skill writes it.
- The team, their roles and roughly how many hours each has for this client.
- The client's approval turnaround from the scope.
- The current board or task list if one exists.

## The method
1. **Restate the scope in five lines.** Deliverables for the month, the report date, the people and the approval turnaround.
2. **Break each deliverable into tasks** of half a day to two days. An article becomes brief, brief approval, draft, edit, client approval, publish and check live.
3. **Order by dependency.** Anything that needs client input or approval starts first, because waiting time is the longest part.
4. **Give every task an owner, a due date and a done test.** One owner, never a team.
5. **Mark the gates.** Which tasks need an internal quality check and which need the client's yes.
6. **Fit it to the hours.** Add up the hours for each person. Over their limit means the plan moves, not that people work faster.
7. **Lay out the month** on the rhythm below.
8. **Set the chase rules** for work that is waiting on the client.

## A worked example
One deliverable from a scope, "four articles a month, each with a brief approved first", broken into tasks for the first article. The client's approval turnaround in the scope is three working days.

| Task | Owner | Due | Done test | Approval |
|---|---|---|---|---|
| Write the brief | Sara | Day 2 | Brief covers the search intent, outline, sources and internal links | None |
| Brief approval | Sara | Day 5 | Client's named contact has said yes in writing | Client |
| Write the draft | Omar | Day 10 | Draft follows the approved brief and every claim has a source | None |
| Edit and check | Sara | Day 12 | Second person has read it against the brief and the facts | Internal |
| Draft approval | Sara | Day 15 | Client's named contact has said yes in writing | Client |
| Publish | Omar | Day 16 | Page is live with title, description, links and schema | None |
| Check live | Sara | Day 18 | Page returns 200, is in the sitemap and is submitted for indexing | None |

Seven small tasks instead of one line that says "article 1". The two client approvals are sent in week 1 and week 3, so the waiting time runs while other work is done.

## A month that works

| Week | Focus |
|---|---|
| Week 1 | Plan the month, send everything that needs client input or approval, start work that needs neither |
| Week 2 | Produce. Briefs become drafts and audits become fix lists |
| Week 3 | Internal quality check, client approvals, publish and implement |
| Week 4 | Check live work, collect the numbers, write the report, plan next month |

## The task board
Six statuses are enough.

| Status | Means |
|---|---|
| To do | Planned for this month and not started |
| Doing | Someone is working on it now |
| Internal check | Waiting for a second person's quality check |
| With client | Waiting on the client for input or approval, with the date it was sent |
| Done | Passed its done test |
| Blocked | Cannot move, with the reason and who can unblock it |

Each row has task, deliverable it belongs to, owner, due date, status, done test, approval needed and notes.

## Check the board with the script
Keep the board as a CSV with the columns `task`, `client`, `owner`, `hours`, `due`, `status` and `sent_to_client`. The script adds up the hours for each person, finds late work and works out the chase dates for everything waiting on a client. Run it from this skill's folder. Use `python3` where `python` is not found.

```
python scripts/board_check.py assets/sample-tasks.csv --today 2026-01-20 --limit "Sara=30,Omar=30"
```

The output for the sample board, as printed.

```
Board check on 2026-01-20

Hours by person
person           hours   limit  tasks doing  note
Omar              32.0    30.0      5     4  over by 2.0 hours, move work or dates. 4 tasks in doing, finish before starting more
Sara              30.0    30.0      8     3  
no owner           2.0 not set      1     0  

Waiting on the client
Brief approval article 1 (Harbor Physio), sent 2026-01-09, 7 working days ago, owner Sara. Now tell the client today which delivery date moves.
   chase 1 on 2026-01-13, chase 2 on 2026-01-16, date moves on 2026-01-20
Opening hours fix on two profiles (Harbor Physio), sent 2026-01-15, 3 working days ago, owner Sara. Now first chase is due.
   chase 1 on 2026-01-19, chase 2 on 2026-01-22, date moves on 2026-01-26

Late and not done
Brief approval article 1 (Harbor Physio), due 2026-01-13, 7 days late, owner Sara, status with client
Draft article 2 (Harbor Physio), due 2026-01-16, 4 days late, owner Omar, status doing
Title tags for 14 service pages (Harbor Physio), due 2026-01-19, 1 day late, owner Sara, status doing

Blocked. Speed fix handover to developer (Lumen Law).

No owner. Speed fix handover to developer (Lumen Law). Every task needs one name.
```

What to do with it. Omar is two hours over and has four tasks open at once, so one task moves to next week and he finishes the late draft first. The brief approval has waited seven working days, so the client hears today that article 1 moves by seven working days. The blocked task gets an owner before the end of the day.

## Rules that matter
- Nothing reaches the client without a second person's check. The writer does not approve their own work.
- "With client" is a real status with a date. Chase after two working days, again after five, and on day seven tell the client which delivery date moves.
- Each person works on at most three tasks at once. Starting is not progress. Finishing is.
- Done means the done test passed, such as published, indexed, redirect returning the right code, or fix confirmed live.
- A task that slips twice gets split or reassigned, not pushed a third time.
- Work outside the scope goes through the change process in `scope-of-work` before it gets a row.
- Keep the plan in one place. If the board and the chat disagree, the board is right.

## Output format
1. The five line restatement.
2. The month laid out by week with the key dates.
3. The task board as a table, ready to paste into your project tool or a spreadsheet.
4. Hours by person against their limit, with any overload called out.
5. Everything waiting on the client, with the chase dates.
6. Risks to the month's delivery and what you suggest for each.

## Limits
Hours are estimates until your team has run the cycle a few times. Replace them with your own times. The skill plans the work. It does not push tasks into a project tool unless you connect one and ask.
