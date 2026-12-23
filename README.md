# SEO Agency Autopilot · Claude Skills and Agents to Run Your SEO Agency

Claude skills for SEO agencies, built for Claude Code. You get 19 skills and 8 agents that run the operations side of an agency, from client intake, SEO pricing and SEO proposals to client onboarding, delivery plans, SOPs, client reports, renewals, late invoices and profit by account. Install once and ask in plain words.

[![License MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange.svg)](#install-in-60-seconds)
[![Skills 19](https://img.shields.io/badge/skills-19-brightgreen.svg)](#the-19-seo-agency-skills)
[![Agents 8](https://img.shields.io/badge/agents-8-brightgreen.svg)](#the-seo-agency-agent-team)

**Who it is for.** SEO agency owners, freelance SEO consultants, account managers and marketing agencies that sell SEO retainers and want less admin, fewer dropped balls and a clear view of which clients make money.

**What you get.**

- A client brief from any enquiry, with the ten questions worth asking before you quote
- A go, caution or stop verdict on a prospect before you spend a day on a proposal
- SEO retainer pricing from your real costs, with a floor you do not go below
- An SEO proposal with three options and a scope of work that stops scope creep
- A client onboarding checklist, access list, kickoff agenda and 30 60 90 day plan
- A monthly delivery plan, a weekly team review and SOPs so work ships on the date you promised
- Weekly updates, monthly client reports and quarterly business reviews that lead with the client's goal
- A health score for every account, so you hear about an unhappy client before they cancel
- Profit, hours and billable time for every account, and a dated chase for every late invoice
- Renewal proposals, case studies and the right words for bad news
- Drafts only. Nothing is sent, signed or changed without your yes

## Install in 60 seconds

In Claude Code run

```
/plugin marketplace add threadali/seo-agency-autopilot-claude-skills
/plugin install seo-agency-autopilot@seo-agency-autopilot
```

Then just ask. "A new lead came in, get me ready to reply", "Write the SEO proposal for this client" or "Which of my clients are losing money". Claude picks the right skill by itself.

Already use the [Rank Arrow marketplace](https://github.com/threadali/rankarrow-claude-skills)? Then one line is enough.

```
/plugin install seo-agency-autopilot@rankarrow
```

Prefer plain files? Copy the skills and agents into your Claude folder instead. This works in macOS, Linux and Git Bash on Windows.

```
git clone https://github.com/threadali/seo-agency-autopilot-claude-skills
mkdir -p ~/.claude/skills ~/.claude/agents
cp -r seo-agency-autopilot-claude-skills/skills/* ~/.claude/skills/
cp seo-agency-autopilot-claude-skills/agents/*.md ~/.claude/agents/
```

## The 19 SEO agency skills

The skills follow a client from first enquiry to renewal, so the output of one is the input of the next.

```mermaid
flowchart LR
  A[Win the client] --> B[Start well]
  B --> C[Deliver on time]
  C --> D[Report and keep]
  D --> E[Renew]
  E --> C
  F[Profit and cash] -.-> C
  F -.-> E
```

### Client intake and SEO proposal skills

| Skill | Ask it to |
|---|---|
| `client-intake` | Turn an enquiry into a client brief and the short list of questions that fills the gaps |
| `client-fit-check` | Screen a prospect for red flags and give a go, caution or stop verdict with evidence |
| `seo-pricing` | Price an SEO retainer or project from your costs, with a floor, a value check and three packages |
| `seo-proposal` | Write an SEO proposal with findings, phases, three options and terms, and handle a discount request |
| `scope-of-work` | Write an SEO scope of work with countable deliverables and answer extra requests without free work |

### Client onboarding skills

| Skill | Ask it to |
|---|---|
| `client-onboarding` | Plan the first 30 days with a welcome message, access checklist, kickoff agenda and baseline |
| `client-call-notes` | Turn a call transcript or email thread into cited notes, decisions and an action list |

### SEO delivery and SOP skills

| Skill | Ask it to |
|---|---|
| `seo-delivery-plan` | Turn a scope into a monthly plan and a task board with owners, dates and approvals |
| `weekly-account-review` | Build the 30 minute weekly team review of every client, with late work, risks and decisions |
| `agency-sop` | Write a standard operating procedure a junior or a virtual assistant can follow |

### Client reporting and retention skills

| Skill | Ask it to |
|---|---|
| `client-report` | Write the weekly update and the monthly SEO report a client actually reads |
| `quarterly-business-review` | Prepare a QBR with results, lessons, next quarter's plan and honest options |
| `seo-case-study` | Turn a client result into a case study and draft the testimonial and referral requests |
| `account-health-check` | Score every client green, amber or red and write a save plan for the ones at risk |
| `difficult-client-message` | Write the message for a traffic drop, a missed deadline, a mistake or a complaint |
| `retainer-renewal` | Prepare a renewal with results, next term's plan, a new price and the reply to pushback |
| `client-offboarding` | Close an account cleanly with a handover pack, access removal and exit questions |

### Agency profitability and cash flow skills

| Skill | Ask it to |
|---|---|
| `account-profitability` | Show profit, margin and hours spent against hours sold for every client, and the team's billable time |
| `invoice-chase` | List overdue invoices by age and draft the payment reminder each one is due |

### What is inside each skill

Each skill is one folder with a `SKILL.md` that holds the method, the rules and the output format. Most have a worked example. Nine carry a reference file with a template or a filled example, such as a proposal template, a filled scope of work, a filled monthly report and a handover pack. Seven carry a small Python script for the sums and the dates. The five that read a CSV come with a sample to try them on.

| Script | What it works out |
|---|---|
| `price_retainer.py` | Cost floor, price at your margin, the value check and what a discount does to your profit |
| `account_profit.py` | Profit, margin and effective hourly rate by client, and billable time by person |
| `health_score.py` | Overall health for every account, ordered by risk, with the fee at risk |
| `board_check.py` | Hours by person against their limit, late tasks and chase dates for client approvals |
| `overdue_invoices.py` | Overdue invoices by age, the reminder due now and each client's payment record |
| `followup_dates.py` | The four follow up dates after a proposal is sent |
| `onboarding_dates.py` | A dated timeline for a new client's first 90 days |

The scripts use the Python standard library only. They read the CSV or the dates you give them and print a report. They change no files and call no outside service.

## The SEO agency agent team

Eight Claude Code agents that work like an agency operations team. You talk to the director and it hands each part to the right specialist. How they pass work to each other is in [docs/agent-team.md](docs/agent-team.md).

| Agent | Talk to it when |
|---|---|
| `agency-director` | A request covers more than one stage and you want one checked answer |
| `intake-manager` | A new lead arrives or a discovery call is coming |
| `proposal-writer` | You need a price, a proposal, a scope of work or a renewal |
| `onboarding-coordinator` | A client has just signed |
| `delivery-manager` | You are planning the month, preparing the weekly review or work is slipping |
| `reporting-manager` | An update, a monthly report, a quarterly review or a case study is due |
| `account-health-monitor` | You want to know which clients are at risk, there is bad news to deliver or a client is leaving |
| `finance-manager` | You want profit by account, the team's free hours or the list of late invoices |

## A worked example

I pasted a made up enquiry into Claude Code with the plugin installed and asked one question.

```
Should we take this client? This email came in from a prospect today.

"We run a roofing company in Denver. We have fired three SEO agencies in two years because none
got us to number one. We need page one for roofing Denver in 30 days. We will pay only once we
rank, and my nephew will keep the website login so tell him what to change. Also can you get us
some five star reviews posted, our competitor has loads."
```

The `client-fit-check` skill loaded by itself. Here are three rows of the reply, unedited.

| Area | Level | Evidence (all quoted from the email) |
|---|---|---|
| Method | **Serious** | "get us some five star reviews posted". Fake reviews break US consumer law (the FTC rule on fake reviews allows fines per review) and Google's review rules. Google can remove reviews or restrict the listing. |
| Expectations | **Serious** | "page one for roofing Denver in 30 days". That's one of the most competitive local terms there is. Nobody honest can promise it. |
| Money | **Serious** | "We will pay only once we rank". We'd carry all the cost, and ranking is not something we control. |

It found five serious flags, gave a stop verdict, listed the terms on which the deal could reopen, wrote the one question to ask the prospect and drafted a polite reply. The whole answer is in [docs/examples/fit-check-roofing-enquiry.md](docs/examples/fit-check-roofing-enquiry.md).

## A second example, which clients make money

The `account-profitability` skill comes with a script and a sample month for a made up agency with five clients. This is what the script prints, unedited.

```
Profit by account, lowest margin first
client                      fee   sold  spent   over     cost   profit  margin per hour
Kestrel Roofing           2,400   30.0   55.0    83%    1,960      440     18%       44
Northgate Dental          1,900   24.0   23.0    -4%      830    1,070     56%       83
Harbor Physio             2,800   34.0   35.0     3%    1,190    1,610     57%       80
Lumen Law                 3,500   36.0   34.0    -6%    1,210    2,290     65%      103
Pine and Oak Furniture    1,500   20.0   13.0   -35%      445    1,055     70%      115
sold and spent are hours. over is hours spent above hours sold. per hour is the fee divided by hours spent.

All accounts. Fees 12,100, profit 6,465, margin 53%, target 50%.

What needs a decision
Kestrel Roofing. Margin 18% is below the 50% target. The fee for this workload would be 3,920. Over serviced by 83%, which is 25.0 hours given away.
Lumen Law. It is 29% of all fees, above the 25% line for one client.
Pine and Oak Furniture. Only 65% of the sold hours were used. Check that the client got what they paid for.
```

The agency looks fine at 53 percent overall. One account sits at 18 percent because 25 hours were given away, and the skill then finds the cause and writes the fix. The full run, with the overdue invoice list and the account health list for the same agency, is in [docs/examples/agency-numbers-sample-month.md](docs/examples/agency-numbers-sample-month.md).

## How it behaves

Every skill restates your brief, works from the files and numbers you give it and marks anything it could not check as not checked. Prices, verdicts and plans are suggestions until you confirm them. Nothing is sent to a client, signed, published or removed for you. No skill promises rankings, traffic or revenue, and none will write that promise into a proposal. All client names in the examples are made up.

## FAQ

### Can Claude automate an SEO agency?

It can take over the first draft of most agency admin. That covers intake briefs, proposals, scopes, onboarding packs, monthly plans, client reports, renewals and account reviews. A person still approves and sends everything, and a person still owns the client relationship.

### What are Claude skills and how do I install them?

A skill is a folder with a `SKILL.md` file that teaches Claude one job. Claude reads the short description of each installed skill and loads the full instructions only when your request matches. Install this set with the two lines at the top of this page, or copy the folders into `~/.claude/skills`.

### What should an SEO proposal include?

The client's situation in their own words, three to five findings from their site with sources, a plan by phase with countable deliverables, what you need from them, three priced options, risks, terms and one next step. The `seo-proposal` skill writes it in that order and has a template you can fill in.

### How much should I charge for SEO services?

Start from your cost for the hours and tools the scope needs, divide by one minus the margin you want, then check that the fee makes sense against what a new customer is worth to the client. The `seo-pricing` skill shows the sum and builds three packages from it.

### How do I onboard a new SEO client?

Send a welcome message and an access list on day one, hold a kickoff call in the first week, record a baseline before touching the site and deliver one visible win in the first two weeks. The `client-onboarding` skill gives you the whole pack with the dates worked out.

### How do I stop scope creep with SEO clients?

Write deliverables as things you can count, list what is out of scope and answer every extra request with two choices, a swap or an add on at a price. The `scope-of-work` skill writes the scope and the reply.

### What should a monthly SEO report for a client include?

The goal number first, then what was delivered against the scope, what changed and why, next month's priorities and what you need from the client. The `client-report` skill writes it with the cover email.

### How do I know which SEO clients are profitable?

Set each fee against the hours your team really spent, at what those hours cost you. Fee minus cost, divided by the fee, is the margin of that account. The `account-profitability` skill does it from a client list and a time export, and finds the cause for every account below your target.

### What is a good utilization rate for an agency?

Most delivery staff land at 60 to 70 percent billable time, and leads and owners sit lower. Treat that as a starting value and set your own from your prices. The `account-profitability` skill works out the billable share of each person and the hours you have free for a new client.

### How do I chase a late invoice without losing the client?

Check your own side first, then send short reminders on fixed days that each ask for one thing, a payment date. The agency owner calls after two weeks. The `invoice-chase` skill lists what is overdue and drafts the message for each step.

### How do I raise prices on existing SEO clients?

Start 90 days before the term ends. Show the results, then the plan, then one new number with one reason, and always offer the old price with a smaller scope. The `retainer-renewal` skill writes the renewal proposal and the price letter.

### How do I ask a client for a testimonial or a case study?

Ask at a good moment, such as a goal reached, and ask for permission before you write. Three easy questions get a better quote than a blank request. The `seo-case-study` skill drafts the requests and the case study with a source on every number.

### How do I tell a client that rankings or traffic dropped?

Tell them the same day, before they see it themselves. Give the number, what you have checked, what you own and what happens next, and never promise a recovery date. The `difficult-client-message` skill drafts the message and the call plan.

### Do I need Python for the scripts?

No. Seven skills include a script that runs on Python 3.8 or newer with nothing to install, and Claude runs it for you when you hand it a CSV. Without Python the skills still work, and Claude does the sums itself.

### Does it replace my CRM or project management tool?

No. It writes the briefs, plans, boards and reports as plain text and tables that you paste into the tools you already use.

### Does it do the SEO work too?

This set runs the agency side. For audits, keyword research, content briefs and technical SEO use [Page One · Claude SEO Skills](https://github.com/threadali/page-one-seo-claude-skills). For finding and winning new clients use [Pipeline Full · Claude Sales Skills](https://github.com/threadali/pipeline-full-sales-claude-skills). The sets are built to work together.

### Does it work outside Claude Code?

The skills are plain Markdown in the open Agent Skills format, so any tool that reads `SKILL.md` folders can use them. The plugin commands and the agents need Claude Code.

### Is it free?

Yes. Everything here is under the MIT licence. You only need your own Claude plan.

## More Claude skills from Rank Arrow

Each set does one kind of work. Install only what you need, or add the hub and pick from there.

| Set | What it does for you |
|---|---|
| [Rank Arrow · Claude Skills](https://github.com/threadali/rankarrow-claude-skills) | The hub. One marketplace for every set, a skill finder, a marketing audit and a 90 day plan |
| [Page One · Claude SEO Skills](https://github.com/threadali/page-one-seo-claude-skills) | Technical audits, keyword research, topical maps, content briefs, schema, local SEO and reporting |
| [Answerable · Claude AEO Skills](https://github.com/threadali/answerable-aeo-claude-skills) | Answer engine optimization so ChatGPT, Perplexity and Google AI name your brand |
| [Click Magnet · Claude Ads Skills](https://github.com/threadali/click-magnet-ads-claude-skills) | Google Ads and Meta Ads audits, campaign structure, ad copy and tracking |
| [Converted · Claude CRO Skills](https://github.com/threadali/converted-cro-claude-skills) | Landing pages, A/B tests, forms and checkout fixes |
| [Human Touch · Claude Copywriting Skills](https://github.com/threadali/human-touch-copywriting-claude-skills) | Brand voice, messaging and copy that does not read like AI |
| [Inbox Ready · Claude Email Marketing Skills](https://github.com/threadali/inbox-ready-email-claude-skills) | Deliverability, lifecycle flows, newsletters and segmentation |
| [Feed Worthy · Claude Social Media Skills](https://github.com/threadali/feed-worthy-social-claude-skills) | LinkedIn, X, Facebook and Reddit posts that sound human |
| [Scroll Stopper · Claude Video Skills](https://github.com/threadali/scroll-stopper-video-claude-skills) | Short video scripts, storyboards, captions and YouTube SEO |
| [Press Worthy · Claude Digital PR Skills](https://github.com/threadali/press-worthy-pr-claude-skills) | Story angles, journalist outreach and link earning campaigns |
| [Measured · Claude Analytics Skills](https://github.com/threadali/measured-analytics-claude-skills) | GA4, tag setup, UTM rules, conversion tracking and dashboards |
| [Pipeline Full · Claude Sales Skills](https://github.com/threadali/pipeline-full-sales-claude-skills) | Prospecting, outreach, discovery calls and proposals |
| [Ship It · Claude Web Dev Skills](https://github.com/threadali/ship-it-webdev-claude-skills) | Planning, building, code review, testing, debugging and safe releases |
| [Pixel Perfect · Claude Design Skills](https://github.com/threadali/pixel-perfect-design-claude-skills) | UI, UX, design systems, accessibility and diagrams |
| [Fast Lane · Claude Web Performance Skills](https://github.com/threadali/fast-lane-performance-claude-skills) | Core Web Vitals, images, caching and page speed fixes |
| [Locked Down · Claude Security Skills](https://github.com/threadali/locked-down-security-claude-skills) | Hardening, security headers, WordPress and app security |

## Why I built this

I run an SEO and marketing agency. Most of what goes wrong in an agency is not the SEO. It is a vague scope, a slow start, a missed date, a report nobody reads or an account that quietly stopped making money. I wrote down how to handle each of those so Claude can do the first draft and the team can spend its time on the client.

## Contributing

Ideas and fixes are welcome as issues or pull requests. Please follow the [Contributor Covenant](https://www.contributor-covenant.org/). Report security problems privately through GitHub security advisories. Before a pull request run the two checks below. The first checks the files, links and wording. The second checks that the words people type still load the right skill.

```
python scripts/validate.py
python scripts/check_triggers.py
```

## Credits

Made by Ali Sheikh. [Rank Arrow](https://rankarrow.com) · [LinkedIn](https://www.linkedin.com/in/thread-ali/) · [YouTube](https://www.youtube.com/@AliSheikhSEO) · [Facebook](https://www.facebook.com/AliSheikhSEO/)

**License** [MIT](LICENSE)
