# SEO Agency Autopilot · Claude Skills and Agents to Run Your SEO Agency

Claude skills for Claude Code that run the operations side of an SEO agency. You get 13 skills and 7 agents for client intake, SEO pricing, SEO proposals, scope of work, client onboarding, delivery plans, SOPs, client reports, quarterly business reviews and client retention. Install once and ask in plain words.

[![License MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange.svg)](#install-in-60-seconds)
[![Skills 13](https://img.shields.io/badge/skills-13-brightgreen.svg)](#the-13-seo-agency-skills)
[![Agents 7](https://img.shields.io/badge/agents-7-brightgreen.svg)](#the-seo-agency-agent-team)

**Who it is for.** SEO agency owners, freelance SEO consultants, account managers and marketing agencies that sell SEO retainers and want less admin and fewer dropped balls.

**What you get.**

- A client brief from any enquiry, with the ten questions worth asking before you quote
- A go, caution or stop verdict on a prospect before you spend a day on a proposal
- SEO retainer pricing from your real costs, with a floor you do not go below
- An SEO proposal with three options and a scope of work that stops scope creep
- A client onboarding checklist, access list, kickoff agenda and 30 60 90 day plan
- A monthly delivery plan and SOPs so work ships on the date you promised
- Weekly updates, monthly client reports and quarterly business reviews that lead with the client's goal
- A health score for every account, so you hear about an unhappy client before they cancel
- Drafts only. Nothing is sent, signed or changed without your yes

## Install in 60 seconds

In Claude Code run

```
/plugin marketplace add threadali/seo-agency-autopilot-claude-skills
/plugin install seo-agency-autopilot@seo-agency-autopilot
```

Then just ask. "A new lead came in, get me ready to reply", "Write the SEO proposal for this client" or "Which of my clients are at risk". Claude picks the right skill by itself.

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

## The 13 SEO agency skills

The skills follow a client from first enquiry to renewal, so the output of one is the input of the next.

```mermaid
flowchart LR
  A[Win the client] --> B[Start well]
  B --> C[Deliver on time]
  C --> D[Report and keep]
  D --> C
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
| `agency-sop` | Write a standard operating procedure a junior or a virtual assistant can follow |

### Client reporting and retention skills

| Skill | Ask it to |
|---|---|
| `client-report` | Write the weekly update and the monthly SEO report a client actually reads |
| `quarterly-business-review` | Prepare a QBR with results, lessons, next quarter's plan and honest renewal options |
| `account-health-check` | Score every client green, amber or red and write a save plan for the ones at risk |
| `client-offboarding` | Close an account cleanly with a handover pack, access removal and exit questions |

## The SEO agency agent team

Seven Claude Code agents that work like an agency operations team. You talk to the director and it hands each part to the right specialist. How they pass work to each other is in [docs/agent-team.md](docs/agent-team.md).

| Agent | Talk to it when |
|---|---|
| `agency-director` | A request covers more than one stage and you want one checked answer |
| `intake-manager` | A new lead arrives or a discovery call is coming |
| `proposal-writer` | You need a price, a proposal or a scope of work |
| `onboarding-coordinator` | A client has just signed |
| `delivery-manager` | You are planning the month or work is slipping |
| `reporting-manager` | An update, a monthly report or a quarterly review is due |
| `account-health-monitor` | You want to know which clients are at risk, or one is leaving |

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

## How it behaves

Every skill restates your brief, works from the files and numbers you give it and marks anything it could not check as not checked. Prices, verdicts and plans are suggestions until you confirm them. Nothing is sent to a client, signed, published or removed for you. No skill promises rankings, traffic or revenue, and none will write that promise into a proposal.

## FAQ

### Can Claude automate an SEO agency?

It can take over the first draft of most agency admin. That covers intake briefs, proposals, scopes, onboarding packs, monthly plans, client reports and account reviews. A person still approves and sends everything, and a person still owns the client relationship.

### What are Claude skills and how do I install them?

A skill is a folder with a `SKILL.md` file that teaches Claude one job. Claude reads the short description of each installed skill and loads the full instructions only when your request matches. Install this set with the two lines at the top of this page, or copy the folders into `~/.claude/skills`.

### What should an SEO proposal include?

The client's situation in their own words, three to five findings from their site with sources, a plan by phase with countable deliverables, what you need from them, three priced options, risks, terms and one next step. The `seo-proposal` skill writes it in that order.

### How much should I charge for SEO services?

Start from your cost for the hours and tools the scope needs, divide by one minus the margin you want, then check that the fee makes sense against what a new customer is worth to the client. The `seo-pricing` skill shows the sum and builds three packages from it.

### How do I onboard a new SEO client?

Send a welcome message and an access list on day one, hold a kickoff call in the first week, record a baseline before touching the site and deliver one visible win in the first two weeks. The `client-onboarding` skill gives you the whole pack.

### How do I stop scope creep with SEO clients?

Write deliverables as things you can count, list what is out of scope and answer every extra request with two choices, a swap or an add on at a price. The `scope-of-work` skill writes the scope and the reply.

### What should a monthly SEO report for a client include?

The goal number first, then what was delivered against the scope, what changed and why, next month's priorities and what you need from the client. The `client-report` skill writes it with the cover email.

### Does it replace my CRM or project management tool?

No. It writes the briefs, plans, boards and reports as plain text and tables that you paste into the tools you already use.

### Does it do the SEO work too?

This set runs the agency side. For audits, keyword research, content briefs and technical SEO use [Page One · Claude SEO Skills](https://github.com/threadali/page-one-seo-claude-skills). The two are built to work together.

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

I run an SEO and marketing agency. Most of what goes wrong in an agency is not the SEO. It is a vague scope, a slow start, a missed date or a report nobody reads. I wrote down how to handle each of those so Claude can do the first draft and the team can spend its time on the client.

## Contributing

Ideas and fixes are welcome as issues or pull requests. Please follow the [Contributor Covenant](https://www.contributor-covenant.org/). Report security problems privately through GitHub security advisories. To check the repo before a pull request run `python scripts/validate.py`.

## Credits

Made by Ali Sheikh. [Rank Arrow](https://rankarrow.com) · [LinkedIn](https://www.linkedin.com/in/thread-ali/) · [YouTube](https://www.youtube.com/@AliSheikhSEO) · [Facebook](https://www.facebook.com/AliSheikhSEO/)

**License** [MIT](LICENSE)
