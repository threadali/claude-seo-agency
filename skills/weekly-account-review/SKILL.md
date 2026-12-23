---
name: weekly-account-review
description: Run the weekly account review for an agency team, a 30 minute meeting that goes through every client by exception, covering what is due this week, late and blocked work, items waiting on clients, accounts at risk and unpaid invoices, and that ends with one owner and one date on every action. Use when asked for a weekly team meeting agenda, an agency standup or traffic meeting, a weekly client status review, what needs attention across my clients this week, a Monday planning meeting, or a weekly operations checklist for an agency.
metadata:
  version: 1.0.0
---

# Weekly account review

Most agency problems can be seen a week before they hurt. Thirty minutes on the same day every week, going through the accounts by exception, is enough to catch them while they are still small.

**Source.** Built from the agency method of Ali Sheikh at [Rank Arrow](https://rankarrow.com).

## What you need
- The task board for every client. The `seo-delivery-plan` skill keeps it and its script lists late work and chase dates.
- The account health table. The `account-health-check` skill scores it.
- The overdue invoice list. The `invoice-chase` skill produces it.
- This week's client calls, report dates and deliverables due.
- Last week's actions.

Missing one of these is fine. The review marks that column not known and says so at the top.

## The method
1. **Restate the week in five lines.** The date, how many clients, what is due to clients this week, who is away and what data is missing.
2. **Build the one page view** before the meeting, one row for each client, using the columns below.
3. **Mark the exceptions.** A client with nothing due, nothing late, nothing waiting, green health and no money issue is clear and gets one word in the meeting.
4. **Order the exceptions** by what hurts first. Something due to a client this week comes before a risk three months away.
5. **Write the decisions needed** as questions with a recommended answer.
6. **Run the meeting** on the agenda below.
7. **Read the actions back** at the end, each with one owner and one date, and send them within the hour.

## The one page view

| Column | What goes in |
|---|---|
| Client | Name and who leads the account |
| Due this week | Reports, calls and deliverables with the day |
| Late or blocked | Tasks past their date or stuck, with the owner |
| Waiting on client | What was sent, when, and which chase is due |
| Health | Green, amber or red from the last check, and the renewal date if it is inside 90 days |
| Money | Any invoice overdue and the step it is at |
| Decision needed | The question for this meeting, or nothing |

## The agenda
Thirty minutes. The person who built the one page view runs it.

| Minutes | Part |
|---|---|
| 3 | Last week's actions. Done or not, no stories |
| 5 | Due to clients this week, and who owns each item |
| 8 | Exceptions on the board. Late, blocked, waiting on a client, people over their hours |
| 6 | Accounts at risk. Red and amber accounts, save plans, renewals inside 90 days |
| 3 | Money. Overdue invoices and the reminder due |
| 3 | New. Enquiries, proposals out, clients starting or leaving |
| 2 | Actions read back with owners and dates |

## A worked example
The one page view for a made up agency with five clients, on Tuesday 20 January.

| Client | Due this week | Late or blocked | Waiting on client | Health | Money | Decision needed |
|---|---|---|---|---|---|---|
| Kestrel Roofing | Nothing | Nothing | Nothing | Red | One invoice 36 days late, one 5 days late | Does the owner call today, and is new work on hold until there is a payment date? |
| Harbor Physio | Draft of article 1, Wednesday | Draft of article 2, 4 days late, Omar | Brief approval, 7 working days. Tell them the date moves | Green | Clear | Move article 1 by seven working days? Recommended yes |
| Northgate Dental | Nothing | Nothing | Nothing | Amber, renewal in 54 days | One invoice 5 days late | Who opens the renewal talk this week? |
| Lumen Law | Case study page edit, today | Speed fix handover blocked, no owner | Nothing | Green, renewal in 39 days | Clear | Who owns the speed fix? |
| Pine and Oak Furniture | Nothing | Nothing | Nothing | Green on thin data | One invoice 8 days late | Nothing. Day 7 reminder goes today |

The actions read back at the end.

| Action | Owner | Date |
|---|---|---|
| Call Kestrel Roofing about the two invoices | Agency owner | Today |
| Tell Harbor Physio that article 1 moves, and chase the brief | Sara | Today |
| Finish the late draft before starting anything new | Omar | Thursday |
| Take the speed fix handover for Lumen Law | Sara | Wednesday |
| Open the renewal conversation with Northgate Dental | Account lead | Friday |
| Send the day 7 reminder to Pine and Oak Furniture | Account manager | Today |

## Rules that matter
- Same day, same time, 30 minutes, and it starts on time with whoever is there.
- Status goes on the board before the meeting. The meeting is for exceptions and decisions.
- Every action has one owner and one date. A team is not an owner and soon is not a date.
- Two minutes for any one problem. Longer goes to a separate talk with only the people it needs.
- Urgent client problems do not wait for this meeting. They are raised the same day.
- Once a month add fifteen minutes for profit and capacity with `account-profitability`.
- Notes and actions live in one place and go out within the hour.
- The view is internal. Nothing in it is sent to a client.

## Output format
1. The five line restatement.
2. The one page view as a table, exceptions first, with columns that have no data marked not known.
3. The agenda with names and minutes.
4. The decisions needed, each as a question with a recommended answer.
5. The actions table with owner and date, to fill in during the meeting.
6. The three things the agency owner should look at even if they miss the meeting.

## Limits
The review is as current as the board, the health table and the invoice list behind it. It plans a meeting and does not hold one. A column with no data is marked not known and never assumed to be clear.
