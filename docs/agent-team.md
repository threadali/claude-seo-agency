# The agency team

Eight Claude Code agents that work like the operations side of an SEO agency. You talk to the agency director. The director works out which stage the client is in, hands each part to the right specialist, checks what comes back and gives you one result. Nothing is sent, signed, published or removed without your approval.

```mermaid
flowchart LR
  D[agency-director] --> I[intake-manager]
  D --> P[proposal-writer]
  D --> O[onboarding-coordinator]
  D --> M[delivery-manager]
  D --> R[reporting-manager]
  D --> H[account-health-monitor]
  D --> F[finance-manager]
```

| Agent | Role | Skills it uses |
|---|---|---|
| `agency-director` | Lead. Finds the stage, plans the hand offs, checks every result | All of them, through the specialists |
| `intake-manager` | Turns an enquiry into a brief and says whether the prospect fits | `client-intake`, `client-fit-check`, `client-call-notes` |
| `proposal-writer` | Prices the work, writes the proposal and the scope, prepares renewals | `seo-pricing`, `seo-proposal`, `scope-of-work`, `retainer-renewal` |
| `onboarding-coordinator` | Runs the first 30 days after a client signs | `client-onboarding`, `client-call-notes` |
| `delivery-manager` | Plans each month, runs the weekly review, writes procedures, handles extras | `seo-delivery-plan`, `weekly-account-review`, `agency-sop`, `scope-of-work` |
| `reporting-manager` | Writes weekly updates, monthly reports, quarterly reviews and case studies | `client-report`, `quarterly-business-review`, `seo-case-study` |
| `account-health-monitor` | Scores every account, writes save plans, drafts hard messages and runs clean exits | `account-health-check`, `difficult-client-message`, `client-offboarding` |
| `finance-manager` | Shows profit by account, team capacity and overdue invoices | `account-profitability`, `invoice-chase`, `seo-pricing` |

## How a client moves through the team

1. An enquiry arrives. The intake manager writes `client-brief.md` and runs the fit check.
2. On go or caution, the proposal writer prices the work and drafts the proposal. After a yes it writes the scope.
3. The onboarding coordinator sorts access, runs the kickoff and records the baseline.
4. The delivery manager plans each month, keeps the task board and prepares the weekly account review.
5. The reporting manager sends the weekly update and the monthly report, and prepares the quarterly review. A clear win becomes a case study.
6. The account health monitor checks every account each month and steps in early when one drifts. It also drafts the message when there is bad news to deliver.
7. The finance manager checks each month what every account earns and which invoices are late.
8. Ninety days before a term ends, the proposal writer prepares the renewal with the numbers from the finance manager.

## Files the team shares

Each agent reads and writes plain files in the client's folder, so any of them can pick up where another stopped.

| File | Written by | Read by |
|---|---|---|
| `client-brief.md` | Intake manager | Everyone |
| Proposal, scope and renewal | Proposal writer | Onboarding, delivery, reporting |
| Access table and baseline | Onboarding coordinator | Delivery, reporting, health monitor |
| Task board and change request log | Delivery manager | Reporting, health monitor, finance |
| Weekly one page view | Delivery manager | Everyone |
| Reports, review documents and case studies | Reporting manager | Health monitor, director |
| Account health table | Account health monitor | Director, delivery |
| Profit table and overdue invoice list | Finance manager | Director, proposal writer, health monitor |

## Agents that run scripts

Seven skills ship a small Python script for the sums and the dates. The proposal writer, the onboarding coordinator, the delivery manager, the account health monitor and the finance manager may run those scripts and nothing else. The scripts read a CSV file you give them and print a report. They change no files and call no outside service.

## Using one agent alone

Every agent works alone too. Ask for it by name, such as "use the proposal writer to quote this project". The skills also work with no agent at all.
