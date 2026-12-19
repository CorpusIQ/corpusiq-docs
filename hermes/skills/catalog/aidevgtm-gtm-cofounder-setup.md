---
title: "GTM Co-Founder - Go-to-Market Skills Setup"
description: "aidevgtm/gtm-cofounder: 3.7K combined installs across 20 listings; open-source go-to-market skills for developer tools and AI products."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aidevgtm-gtm-cofounder-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "go-to-market", "growth", "positioning", "pricing"]
---

# GTM Co-Founder - Setup Guide

**Source:** [aidevgtm/gtm-cofounder](https://www.skills.sh/aidevgtm/gtm-cofounder) via skills.sh - 3.7K combined installs across 20 indexed listings; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 352 stars, MIT license, `main` branch, last pushed 2026-12-15, 20 numbered skills at `skills/00-start-here/SKILL.md` through `skills/19-research-the-market/SKILL.md` (38 files).
**Category:** Go-to-market / growth strategy
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 55 Pass, 4 Warn, 1 Fail.

The GTM Co-Founder is an open-source set of 20 go-to-market skills for developer tools and AI products, built for founders, first GTM hires and founding account executives. It was the #1 Product of the Day on Product Hunt, is MIT licensed, and is sharpened by Adam Frankl and Jakub Czakon's developer-marketing thinking.

The skills form a sequenced workflow rather than a pile of tactics: start-here asks five questions and writes a founder brief, research-the-market finds where your users already are, and strategy-and-roadmap turns that into a prioritized plan. The remaining skills work one move at a time through positioning, the homepage, first users, launch, pricing, founder-led sales and content. Each SKILL.md carries frameworks with thresholds, decision trees, common mistakes, examples and a 30-minute checklist.

## Installation

The README's primary path is to tell your agent to install from the repo and run the first skill:

> Install the skills from https://github.com/AIDevGTM/gtm-cofounder and run 00-start-here with me.

The skills.sh CLI (any agent, requires Node.js) is:

```bash
npx skills add AIDevGTM/gtm-cofounder
```

For Claude Code directly:

```bash
git clone https://github.com/AIDevGTM/gtm-cofounder.git
cp -r gtm-cofounder/skills/* ~/.claude/skills/
```

In the Claude Code plugin marketplace, add the marketplace and install the plugin:

```text
/plugin marketplace add AIDevGTM/gtm-cofounder
/plugin install gtm-cofounder@gtm-cofounder
```

Each skill is self-contained: one folder, one SKILL.md, zero dependencies. With no coding agent at all, open a skill, copy its text, paste it into any chat and say "apply this to my product: [one line]".

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pricing | 209 | Turn a guessed number into a price grounded in the market instead of giving it away too cheap. |
| founder-led-sales | 207 | Sell to developers who love the free tier but never convert; handle "let me think about it". |
| first-50-users | 207 | Pick the first channel to try after shipping, tweeting once and getting no signups. |
| strategy-and-roadmap | 206 | Diagnose what to work on next and sequence it into Now, Next and Later. |
| launch-it | 205 | Run a Show HN, Reddit or Product Hunt launch without freezing on fear of getting flamed. |
| founder-led-content | 203 | Own the conversation with content instead of doing no marketing while competitors do. |
| who-is-this-for | 202 | Sharpen "for developers" into a real ICP with a clear who-says-no. |
| the-homepage | 202 | Rewrite the landing page for the developer who visits it, not the buyer who never does. |
| positioning-and-story | 201 | Reframe the homepage around the customer's problem instead of your solution. |
| market-scan | 200 | Re-check positioning after a rival rebrands or a new tool appears. |
| review-the-work | 198 | Stress-test a piece as a skeptic before shipping so weak claims never reach users. |
| know-if-its-working | 198 | Replace vanity-metric dashboards with a real read on whether GTM is working. |
| start-here | 197 | Ask five questions, write the founder brief and kick off research and roadmap. |
| beyond-the-wrapper | 197 | Explain why an AI product wins when the model is a commodity and everyone claims AI. |
| time-to-first-value | 196 | Fix signups that never get working, or users who come once and never return. |
| talk-to-users | 195 | Interview users who are not already your friends so the roadmap stops being a guess. |

The remaining 4 indexed listings range from 35 to 193 installs.

## Why This Matters for Hermes Agents

Go-to-market work stalls on judgment calls, not on busywork, and this suite encodes those calls as decision trees an agent can actually run. Instead of a generic chatbot handing back ten marketing tactics, the skills tell the agent what it does not yet know and what single piece of evidence to go get next.

The founder-brief pattern is the reusable idea: answer five questions once, persist the brief to a file, and have every other skill read that file first, so "sharpen my ICP" means your ICP, not a textbook's. Any multi-skill agent suite benefits from one shared intake artifact.

The suite also models separation of validated facts from assumptions, routing the assumptions to talk-to-users so the brief gets truer over time instead of ossifying a guess. For agents that write or advise on positioning, that distinction is worth copying.

## Usage

| You say | What happens |
|---|---|
| "Run start-here with me" | The agent asks five questions and writes the founder brief the other skills read. |
| "Run research-the-market" | The agent finds the communities and threads where your users already talk, saving each finding with a link. |
| "What should I work on next?" | strategy-and-roadmap diagnoses the single next move and what to park for Later. |
| "Sharpen my positioning" | positioning-and-story reframes the story around the customer's problem. |
| "Review my landing page" | the-homepage rewrites it for the developer who visits, not the buyer who never does. |
| "I shipped and nobody came" | first-50-users picks which channel to try next. |
| "What should I charge?" | pricing turns the guess into a number grounded in your market. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/AIDevGTM/gtm-cofounder/main/skills/00-start-here/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/AIDevGTM/gtm-cofounder/main/skills/12-pricing/SKILL.md | head -12
```

After installing, ask "run 00-start-here with me" and confirm it writes `docs/gtm-cofounder/founder-brief.md`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pricing | Pass | Pass | Pass |
| founder-led-sales | Pass | Pass | Pass |
| first-50-users | Pass | Pass | Warn |
| strategy-and-roadmap | Pass | Pass | Pass |
| launch-it | Pass | Pass | Pass |
| founder-led-content | Pass | Pass | Pass |
| who-is-this-for | Pass | Pass | Pass |
| the-homepage | Pass | Pass | Pass |
| positioning-and-story | Pass | Pass | Pass |
| market-scan | Pass | Pass | Warn |
| review-the-work | Pass | Pass | Pass |
| know-if-its-working | Pass | Pass | Pass |
| start-here | Pass | Pass | Pass |
| beyond-the-wrapper | Pass | Pass | Pass |
| time-to-first-value | Pass | Pass | Pass |
| talk-to-users | Pass | Pass | Warn |
| value-prop-that-converts | Pass | Pass | Pass |
| market-to-devs-sell-to-buyers | Pass | Pass | Pass |
| growth-loops | Fail | Pass | Pass |
| research-the-market | Pass | Pass | Warn |

The sample covers 20 of 20 indexed listings: 55 Pass, 4 Warn and 1 Fail. growth-loops is the only Fail (Gen Agent Trust Hub), and the four Warns are all Snyk; every skill passes Socket. These are text-only skills with no code to execute, so the risk surface is low.

## Limitations

- Snapshot data, verified 2026-12-19: 3,732 combined installs across 20 indexed listings; 352 GitHub stars; MIT license; last pushed 2026-12-15. Counts drift over time.
- The skills are strategy text, not software: they guide an agent's reasoning but do not perform actions on their own.
- The workflow is sequential and opinionated; start-here is meant to run first and write the brief the other skills read.
- beyond-the-wrapper is for AI products only, and growth-loops is for after the first 50 users are acquired by hand.
- The README's "reach for it when" triggers are problem-oriented, so an agent may not auto-trigger a skill unless the user names the problem.

## Related

- [FuDesign2008 Open Skills - Jira, Git and Workflow Setup](/hermes/skills/catalog/fudesign-open-skills-setup)
- [Gingiris Skills - SEO, GEO and Growth Ops Setup](/hermes/skills/catalog/gingiris-skills-setup)
- [Infrasity Dev GTM Skills - SEO, GEO and Marketing Setup](/hermes/skills/catalog/infrasity-dev-gtm-skills-setup)
- [Sylphx AI Skills - Agent Methodology Standards Setup](/hermes/skills/catalog/sylphxai-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run start-here first and answer the five questions once; the founder brief is what every other skill reads.
- Give the agent your repo (README, commits, PR titles) so the brief is pre-filled with what you actually shipped.
- Ask for the roadmap after the brief and research; strategy-and-roadmap sequences the skills so you always know the next move.
- Use review-the-work as a gate before shipping anything; it stress-tests the piece as a skeptic.
- In a plain chat, paste a skill's text and say "apply this to my product: [one line]".

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
