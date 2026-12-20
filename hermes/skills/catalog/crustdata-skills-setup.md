---
title: "Crustdata Skills - B2B Data Agent Suite Setup"
description: "crustdata/skills: 4.0K combined installs across 42 listings; ready-to-use sales, recruiting and growth skills powered by Crustdata real-time B2B APIs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/crustdata-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "sales", "recruiting", "b2b data", "crm"]
---

# Crustdata Skills - Setup Guide

**Source:** [crustdata/skills](https://www.skills.sh/crustdata/skills) via skills.sh - 4.0K combined installs across 42 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 17 stars, MIT license, `main` branch, last pushed 2026-12-17, one folder per skill under `skills/` with a `SKILL.md`, README and assets each, plus plugin manifests and a session sync hook (388 files).
**Category:** Sales and recruiting intelligence / B2B data
**Quality Tier:** 🟠 Orange. 20 of 42 sampled skills, 3 scanners each: 39 Pass, 11 Warn, 10 Fail.

Crustdata Skills is a suite of ready-to-use AI workflows for sales, recruiting, and growth, powered by Crustdata's real-time B2B data APIs (1B+ profiles and 60M+ companies). The skills ship as one plugin bundle that carries the Crustdata connector and every skill, so there is nothing else to install.

The suite covers the full go-to-market loop: enrich and source contacts, build an ICP from one LinkedIn URL, prospect and rank accounts, write signal-grounded outreach, prep meetings, map warm intros, and monitor hiring, funding and job-change signals. The top installs cluster around the outbound core (email-enrichment, candidate-sourcing, sales-prospecting, account-research), with a long tail of specialized watchers at 10 installs each.

## Installation

The README installs via a plugin marketplace rather than `npx skills`; the skills.sh listing command is:

```bash
npx skills add crustdata/skills
```

The README's own path adds the plugin marketplace, then installs the plugin. Claude Code:

```bash
claude plugin marketplace add crustdata/skills
claude plugin install crustdata@crustdata-plugin
```

Codex (0.152 or newer):

```bash
codex plugin marketplace add crustdata/skills
codex plugin add crustdata@crustdata-plugin
```

The first time the agent uses a Crustdata tool it asks you to connect (browser sign-in, no API key to paste). The skills granted to your account need one extra step, `/crustdata:login`, because the hook that installs skills cannot read the client-held sign-in. Set `CRUSTDATA_API_KEY` in your environment to skip the sign-in entirely. The plugin is pure Node with no native dependencies and needs Node 22 or newer on your `PATH`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| email-enrichment | 663 | Finding verified emails for a list of people, or identifying the person behind an email. |
| candidate-sourcing | 655 | Finding engineers for an open role and drafting the outreach to each one. |
| sales-prospecting | 368 | Building a list of companies worth selling to, and ranking the ones you already have. |
| account-research | 363 | Learning how a company works before you call it: who runs it, what they run on. |
| icp-builder | 362 | Turning one LinkedIn URL into the customer profile every other skill reads. |
| warm-path-workspace | 361 | Seeing who decides at an account, and who on your team can introduce you. |
| sales-outreach | 353 | Writing the cold email, opening on something the person actually did. |
| meeting-prep | 342 | Walking into today's calls knowing who you are talking to. |
| social-connections | 154 | Seeing who a person knows from one LinkedIn URL, and why each name is on the list. |
| warm-intros | 11 | Matching every leader at a target account to the teammate who really worked with them. |
| tech-stack-prospecting | 10 | Naming a tool and your ideal customer, and getting the companies that use it. |
| team-health | 10 | Checking a startup's team: headcount trend, joins and exits, senior departures, tenure. |
| target-accounts | 10 | Listing every company that fits your ICP, ranked by growth, with headcount and last round. |
| talent-poaching | 10 | Ranking a company's people by tenure signals, each with a plain reason line. |
| talent-map | 10 | Seeing where a role works in a city: top employers, seniority, tenure and skills. |
| talent-flow | 10 | Seeing who a company hired and lost, where they came from and where they went. |
| stealth-founders | 10 | Spotting founders before they launch, from people who left top companies. |
| startup-growth-tracker | 10 | Ranking the fastest-growing startups in a sector by 6-month headcount growth. |
| social-listening | 10 | Seeing who posts about a topic on LinkedIn and the themes they raise. |
| signup-enrichment | 10 | Identifying who is behind every signup email, ranked by fit for sales. |
| signup-autofill | 10 | Turning a signup email into the name, title, company and industry a form can pre-fill. |
| relationship-map | 10 | Seeing which leaders at an account worked together before and who knows your customers. |
| reference-check | 10 | Finding who actually worked with a candidate, ranked by months together and seniority. |
| portfolio-monitoring | 10 | Watching a portfolio of domains for headcount, exec moves, rounds and job openings. |
| org-chart | 10 | Mapping a company and team into leaders by level, with faces. |
| market-map | 10 | Mapping any sector into sub-categories with headcount, funding and growth. |
| lookalike-companies | 10 | Turning 3 to 5 best customers into a ranked list of similar companies. |
| lead-routing | 10 | Assigning every signup email a segment and owner from company size. |
| job-change-detection | 10 | Finding which CRM contacts moved on, where they went and when. |
| hiring-signals | 10 | Ranking accounts hiring for what you sell right now, with the hiring manager. |
| hiring-intel | 10 | Seeing who is hiring for a role in a city, the pay and how long jobs stay open. |
| funding-signals | 10 | Finding companies in your market that just raised, with amount and lead investor. |
| founder-research | 10 | Pulling a startup's founding team, their past companies, exits and backers. |
| executive-search | 10 | Turning a leadership brief into a ranked slate of leaders who already did the job. |
| crm-enrichment | 10 | Filling in industry, size, funding, HQ, title and seniority for CRM records. |
| contact-finder | 10 | Finding business and personal email plus phone for candidates, priced and capped. |
| competitive-landscape | 10 | Comparing your company against 3 to 5 rivals on team size, growth and funding. |
| company-autocomplete | 10 | Adding a company field that suggests real companies with logo and domain. |
| champion-tracking | 10 | Tracking who changed jobs and whether their new company fits your ICP. |
| candidate-shortlist | 10 | Getting a ranked shortlist for a role with proof of work per candidate. |
| buyer-outreach | 10 | Describing your ideal customer and getting buyers, emails and a draft for each. |
| account-signals | 10 | Finding the strongest dated buying signal of the last 30 days per account. |

No indexed listings fall below the threshold; all 42 appear above.

## Why This Matters for Hermes Agents

A go-to-market agent is only as good as the data it reasons over, and this suite turns a raw B2B API into 42 named, trigger-ready workflows. Each skill maps a sales or recruiting job ("enrich these emails", "source engineers for this role") onto a concrete Crustdata query sequence, with scoring and credit budgets baked in.

The design is deliberate about cost and safety. Skills count matches first, show a credit estimate, ask for a budget, and stop hard at a cap; opt-in steps are explicit. That makes them safer to run autonomously than a bare MCP connection where the agent guesses.

For a Hermes builder, the interesting layer is the outbound core: signal-grounded outreach that opens on a specific, dated event pulled from Crustdata rather than a template, and warm-intro mapping that traces real team connections to a target account. Those are the skills that produce differentiated output instead of generic drafts.

## Usage

| You say | What happens |
|---|---|
| "Enrich these 40 signup emails" | signup-enrichment resolves each work email to a person and company with a fit score out of 100. |
| "Build my ICP from this LinkedIn URL" | icp-builder writes config/gtm-config.md and config/persona-profile.md that the other GTM skills read. |
| "Find companies like our best customers" | lookalike-companies or sales-prospecting returns a ranked account list with match reasons. |
| "Who do we know at Stripe?" | warm-intros maps your team's past employers and schools to leaders at the account and drafts the ask. |
| "Write a cold email to this VP" | sales-outreach drafts the touch grounded in one recent, dated signal from Crustdata. |
| "Which of our CRM contacts just changed jobs?" | job-change-detection flags moved contacts, their new employer and when. |

## Verification

Confirm two representative skills exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/crustdata/skills/main/skills/email-enrichment/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/crustdata/skills/main/skills/sales-prospecting/SKILL.md | head -12
```

After installing, run `/crustdata:login` (or set `CRUSTDATA_API_KEY`) and confirm the skills appear at the start of the next session; in Codex, `/skills` lists what the plugin found.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| email-enrichment | Pass | Pass | Fail |
| candidate-sourcing | Pass | Pass | Warn |
| sales-prospecting | Pass | Pass | Fail |
| account-research | Pass | Pass | Fail |
| icp-builder | Pass | Pass | Fail |
| warm-path-workspace | Pass | Pass | Fail |
| sales-outreach | Pass | Pass | Fail |
| meeting-prep | Pass | Pass | Fail |
| social-connections | Pass | Pass | Fail |
| warm-intros | Pass | Pass | Warn |
| tech-stack-prospecting | Pass | Pass | Warn |
| team-health | Pass | Warn | Warn |
| target-accounts | Pass | Pass | Warn |
| talent-poaching | Pass | Pass | Fail |
| talent-map | Pass | Pass | Warn |
| talent-flow | Pass | Pass | Warn |
| stealth-founders | Pass | Pass | Warn |
| startup-growth-tracker | Pass | Pass | Fail |
| social-listening | Pass | Pass | Warn |
| signup-enrichment | Pass | Pass | Warn |

The sample covers 20 of 42 indexed listings. The Gen Agent Trust Hub passes all 20, Socket passes all but team-health, and the 10 Fail flags all sit on Snyk, concentrated in the data-gathering skills. The plugin runs Node code that reads your Crustdata connection and writes files like config/ and CSV outputs, so review the scripts before giving it production credentials.

## Limitations

- Snapshot data, verified 2026-12-19: 3,952 combined installs across 42 indexed listings; 17 GitHub stars; MIT license; last pushed 2026-12-17. Counts drift over time.
- The 20-skill security sample passes the Gen Agent Trust Hub entirely, but Snyk fails 10 of them; treat the data-gathering skills as needing a manual script review before production use.
- Signing in is browser-based and held by the client; the skill-install hook needs a separate `/crustdata:login`, and skill sync is Claude-only (Codex, Cursor, Grok and Muse read bundled skills and sync nothing).
- Grok Build has no install path today; the README says to copy skill folders into `.grok/skills/` and add the connector separately.
- The suite needs a Crustdata connection to be useful; without a login or `CRUSTDATA_API_KEY`, the bundled skills work but nothing is installed or queryable.

## Related

- [Startup Founder Skills - 50 Founder Tasks Setup](/hermes/skills/catalog/startup-founder-skills-setup)
- [Apify Awesome Skills - Lead and Market Intelligence](/hermes/skills/catalog/apify-awesome-skills-setup)
- [Casper Marketplace - Workflow Skills Setup Guide](/hermes/skills/catalog/casper-studios-casper-marketplace-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `/crustdata:skills sync` to pick up an update mid-session; the plugin also refreshes granted skills at the start of every session.
- Set `CRUSTDATA_API_KEY` in CI or scripted installs so the sign-in flow never blocks a non-interactive agent.
- Use the ICP Builder first; its config/gtm-config.md and config/persona-profile.md are the files sales-prospecting, account-research, sales-outreach and meeting-prep read at startup.
- For data without the skills, point any MCP client at `https://mcp.crustdata.com/mcp` with a bearer token.
- Trust the skill's credit discipline: let it count matches and confirm the budget before it spends Crustdata quota.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
