---
title: "Cold Outbound Skills - Cold Email and Sales Setup"
description: "growthenginenowoslawski/coldoutboundskills: 2.7K combined installs across 52 listings; Claude Code skills for cold email and outbound sales."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/growthenginenowoslawski-coldoutboundskills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "cold email", "sales", "outbound", "lead generation"]
---

# Cold Outbound Skills - Setup Guide

**Source:** [growthenginenowoslawski/coldoutboundskills](https://www.skills.sh/growthenginenowoslawski/coldoutboundskills) via skills.sh - 2.7K combined installs across 52 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 893 stars, MIT license, `main` branch, last pushed 2026-11-24, skills under `skills/<name>/SKILL.md` plus bundled company CSVs and 19 signal playbooks (211 files).
**Category:** Cold email / outbound sales operations
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 47 Pass, 12 Warn, 1 Fail.

Cold Outbound Skills is an open-source suite of Claude Code skills for cold email infrastructure, lead sourcing, copywriting and operations, built by GrowthEngineX from patterns across 1,000+ real B2B campaigns. It organizes 52 indexed listings into five tracks (strategy, infrastructure, list building, copy and send, and iterate and automate) plus 19 signal playbooks that turn a buying signal into a copy-ready sentence.

The suite is designed to take an operator from zero to a running campaign. cold-email-kickoff is the guided entry point that orchestrates ICP onboarding, lead magnet brainstorm, campaign strategy and a consolidated plan, while cold-email-starter-kit is the longer 14-step tutorial. It ships bundled company lists (Shopify stores, Google Maps businesses, US SaaS companies) and expects bring-your-own API keys for Smartlead, Prospeo, Dynadot, Zapmail and others.

## Installation

The README's install path is clone-and-configure for Claude Code and carries no `npx skills` line. The skills.sh listing command is:

```bash
npx skills add growthenginenowoslawski/coldoutboundskills
```

The README's own flow: clone the repo, copy `.env.example` to `.env`, install dependencies, verify credentials, then start the kickoff orchestrator:

```bash
cp .env.example .env
npm install -g tsx
cd skills/cold-email-starter-kit && npm install
npx tsx skills/cold-email-starter-kit/scripts/verify-credentials.ts
```

Then invoke `/cold-email-kickoff` (or `/cold-email-starter-kit` for the full 14-step tutorial) from Claude Code.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| spam-word-checker | 90 | Always-on spam and deliverability guardrails for cold email copy. |
| google-maps-list-builder | 90 | Scrape Google Maps for local businesses into a CSV ready for enrichment. |
| campaign-copywriting | 89 | Cold email copy through a stepwise confirmation process. |
| list-quality-scorecard | 85 | Pre-send grade for a lead list across duplicate rate, ICP fit and verification coverage. |
| campaign-strategy | 81 | 15-25+ cold outbound campaign ideas with targeting and personalization approaches. |
| email-deliverability-audit | 80 | Diagnose SPF/DKIM/DMARC, inbox reputation and spam placement for a running program. |
| icp-prompt-builder | 79 | Build and tune an AI prompt for scoring company fit against an ICP. |
| deliverability-incident-response | 79 | Triage playbook for spam, bounces, blacklists and warmup blocks. |
| personalization-subagent-pattern | 79 | Approval-loop pattern for fanning out per-lead personalization across sub-agents. |
| experiment-design | 78 | Single-variable cold email experiment framework. |
| cold-email-kickoff | 78 | Single start-here orchestrator: ICP, lead magnet, strategy and plan. |
| lead-magnet-brainstorm | 78 | 5-10 free lead magnet or hook ideas with example CTA phrasings. |
| icp-onboarding | 77 | Conversational intake producing a client-profile.yaml for a campaign. |
| cold-email-weekly-rhythm | 77 | Monday/Wednesday/Friday operational cadence for running cold email. |
| positive-reply-scoring | 77 | Classify Smartlead replies and report the positive reply rate. |
| smartlead-api | 76 | Smartlead API endpoint reference and patterns. |

The remaining 36 indexed listings range from 1 to 75 installs.

## Why This Matters for Hermes Agents

Cold email is a data-heavy, multi-tool workflow where the hard part is not writing one email but keeping list, copy, deliverability and reply scoring in sync. Cold Outbound Skills turns that into a set of composable skills with a single kickoff entry point and a documented weekly cadence. The 19 signal playbooks are the most reusable idea: each one maps a specific buying signal to one copy-ready sentence.

The suite is opinionated about process in a way that transfers well: it separates list building from copywriting from deliverability, and it treats positive reply rate rather than raw reply volume as the north-star metric. The bundle of real company CSVs (Shopify, Google Maps, SaaS) is a concrete head start for lead sourcing. For a Hermes agent, the interesting integrations are the Smartlead and Prospeo API skills, which are endpoint references an agent can follow directly.

## Usage

| You say | What happens |
|---|---|
| "Onboard me to cold email" | cold-email-kickoff walks ICP, lead magnet, strategy and plan into a campaign-plan.md. |
| "Build a list of Austin plumbers" | google-maps-list-builder scrapes local businesses and outputs a CSV for enrichment. |
| "Write a campaign for this SaaS site" | campaign-copywriting steps through direction, subject and body, confirming at each step. |
| "Why did we land in spam?" | deliverability-incident-response runs its decision tree and email-deliverability-audit diagnoses DNS and reputation. |
| "Score my replies" | positive-reply-scoring pulls Smartlead replies and reports the positive reply rate. |
| "QA this subject line" | spam-word-checker scans the copy for deliverability-killing phrases. |
| "Export my Prospeo search" | prospeo-full-export paginates, dedupes and writes the full search to CSV. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/growthenginenowoslawski/coldoutboundskills/main/skills/campaign-strategy/SKILL.md | head -12
```

Before sending, run the bundled credential check to confirm your API keys resolve: `npx tsx skills/cold-email-starter-kit/scripts/verify-credentials.ts`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| spam-word-checker | Pass | Pass | Pass |
| google-maps-list-builder | Pass | Pass | Warn |
| campaign-copywriting | Pass | Pass | Warn |
| list-quality-scorecard | Pass | Pass | Pass |
| campaign-strategy | Pass | Pass | Warn |
| email-deliverability-audit | Fail | Warn | Warn |
| icp-prompt-builder | Pass | Pass | Warn |
| deliverability-incident-response | Pass | Pass | Pass |
| personalization-subagent-pattern | Pass | Pass | Pass |
| experiment-design | Pass | Pass | Pass |
| cold-email-kickoff | Pass | Pass | Pass |
| lead-magnet-brainstorm | Pass | Pass | Pass |
| icp-onboarding | Pass | Pass | Warn |
| cold-email-weekly-rhythm | Pass | Pass | Warn |
| positive-reply-scoring | Pass | Pass | Warn |
| smartlead-api | Pass | Pass | Warn |
| prospeo-search-api | Pass | Pass | Pass |
| prospeo-full-export | Pass | Pass | Warn |
| smartlead-campaign-upload-public | Pass | Pass | Pass |
| cold-email-starter-kit | Pass | Warn | Pass |

The sample covers 20 of 52 indexed listings. It carries 1 Fail (email-deliverability-audit on the Gen Agent Trust Hub) and 12 Warns spread across Snyk and Socket; every listing still passes the Gen Agent Trust Hub except email-deliverability-audit. Many skills run Node scripts that send data to Smartlead, Prospeo and other providers, so review the scripts and treat the playbook files as specifications that have not been run in a live Clay workspace.

## Limitations

- Snapshot data, verified 2026-12-20: 2,686 combined installs across 52 indexed listings; 893 GitHub stars; MIT license; last pushed 2026-11-24. Counts drift over time.
- The security sample covers only 20 of 52 listings; the other 32 listings have no sampled verdicts.
- The README frames the repo as Claude Code skills; the /skill invocation style and the Claude Code Task sub-agent pattern are Claude Code conventions.
- The 19 signal playbooks ship as SKILL.md plus Clay table and workflow recipes that have not been built and run in a live Clay workspace.
- Most tracks require bring-your-own API keys (Smartlead, Prospeo, Dynadot, Zapmail, RapidAPI and others); the minimum viable stack is Dynadot, Zapmail, Prospeo and Smartlead.
- email-deliverability-audit carries a Gen Agent Trust Hub Fail, so review its scripts before using it.

## Related

- [ARIS Skills - Autonomous ML Research Setup](/hermes/skills/catalog/auto-claude-code-research-in-sleep-setup)
- [Boring Marketing Skills - Marketing Operator Suite Setup](/hermes/skills/catalog/boring-marketing-skills-setup)
- [Exa Agent Skills - Neural Search API Setup](/hermes/skills/catalog/exa-labs-agent-skills-setup)
- [Infrasity Dev GTM Skills - SEO, GEO and Marketing Setup](/hermes/skills/catalog/infrasity-dev-gtm-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with cold-email-kickoff, not a single skill; it orchestrates ICP, lead magnet and strategy into one plan.
- Run list-quality-scorecard before every Smartlead upload to catch lists that would burn inboxes.
- Keep spam-word-checker running in the background of any copywriting skill; its guardrails apply to every piece of outbound copy.
- Use the bundled CSVs in Common Outbound Lists as extra candidates for list-builder, not as send-ready contact lists.
- Treat the playbook clay-table.md and clay-workflow.md files as specifications: build one, run five rows, then fix the file.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
