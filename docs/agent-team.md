# The agency team

Seven Claude Code agents that work like the operations side of an SEO agency. You talk to the agency director. The director works out which stage the client is in, hands each part to the right specialist, checks what comes back and gives you one result. Nothing is sent, signed, published or removed without your approval.

```mermaid
flowchart LR
  D[agency-director] --> I[intake-manager]
  D --> P[proposal-writer]
  D --> O[onboarding-coordinator]
  D --> M[delivery-manager]
  D --> R[reporting-manager]
  D --> H[account-health-monitor]
```

| Agent | Role | Skills it uses |
|---|---|---|
| `agency-director` | Lead. Finds the stage, plans the hand offs, checks every result | All of them, through the specialists |
| `intake-manager` | Turns an enquiry into a brief and says whether the prospect fits | `client-intake`, `client-fit-check`, `client-call-notes` |
| `proposal-writer` | Prices the work, writes the proposal and the scope | `seo-pricing`, `seo-proposal`, `scope-of-work` |
| `onboarding-coordinator` | Runs the first 30 days after a client signs | `client-onboarding`, `client-call-notes` |
| `delivery-manager` | Plans each month, keeps work moving, writes procedures, handles extras | `seo-delivery-plan`, `agency-sop`, `scope-of-work` |
| `reporting-manager` | Writes weekly updates, monthly reports and quarterly reviews | `client-report`, `quarterly-business-review` |
| `account-health-monitor` | Scores every account, writes save plans and runs clean exits | `account-health-check`, `client-offboarding` |

## How a client moves through the team

1. An enquiry arrives. The intake manager writes `client-brief.md` and runs the fit check.
2. On go or caution, the proposal writer prices the work and drafts the proposal. After a yes it writes the scope.
3. The onboarding coordinator sorts access, runs the kickoff and records the baseline.
4. The delivery manager plans each month and keeps the task board.
5. The reporting manager sends the weekly update and the monthly report, and prepares the quarterly review.
6. The account health monitor checks every account each month and steps in early when one drifts.

## Files the team shares

Each agent reads and writes plain files in the client's folder, so any of them can pick up where another stopped.

| File | Written by | Read by |
|---|---|---|
| `client-brief.md` | Intake manager | Everyone |
| Proposal and scope | Proposal writer | Onboarding, delivery, reporting |
| Access table and baseline | Onboarding coordinator | Delivery, reporting, health monitor |
| Task board and change request log | Delivery manager | Reporting, health monitor |
| Reports and review documents | Reporting manager | Health monitor, director |
| Account health table | Account health monitor | Director |

## Using one agent alone

Every agent works alone too. Ask for it by name, such as "use the proposal writer to quote this project". The skills also work with no agent at all.
