---
title: "C-Suite Skills - Executive Agent Team Setup"
description: "pollow/c-suite-skills: 0.5K combined installs across 10 listings; an executive team of agents that plans strategy, research, and deliverables."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pollow-c-suite-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "business strategy", "executive agents", "planning"]
---

# C-Suite Skills - Setup Guide

**Source:** [pollow/c-suite-skills](https://www.skills.sh/pollow/c-suite-skills) via skills.sh - 0.5K combined installs across 10 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 17 stars, Apache-2.0 license, `main` branch, last pushed 2026-03-07, one skill per role under `skills/` plus a `_role-template/`, 21 files.
**Category:** Business strategy / executive agents (planning, finance, marketing, product, operations)
**Quality Tier:** 🟡 Yellow. 10 of 10 sampled skills, 3 scanners each: 25 Pass, 5 Warn, 0 Fail.

c-suite-skills packs a full executive team into a git repo: a CEO that runs point and dispatches, plus CFO, CTO, CMO, CPO, COO, CHRO, and VP of Sales specialists, an onboarding skill that interviews you about your project, and a board-meeting skill for status reviews.

Every role is an operator, not a consultant: it produces deliverables (web research, competitive analyses, financial models, execution plans) saved to `docs/`, with the CEO challenging assumptions and delegating to the right specialists. The org chart starts and ends with you; everyone else is a prompt away.

## Installation

Install the skills with the skills CLI:

```bash
npx skills add pollow/c-suite-skills
```

Then run `/c-suite-onboarding` to build a company profile, and `/ceo` with a question or objective. It works with Claude Code or any tool that supports the Agent Skills standard.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cfo | 76 | Evaluate financial decisions, pricing, unit economics, budgeting, runway and investment trade-offs. |
| chro | 63 | Plan hiring, org structure, job descriptions, compensation benchmarks and onboarding. |
| ceo | 57 | Make business decisions, strategize, evaluate opportunities and dispatch cross-functional input. |
| cmo | 54 | Research markets and competitors, plan acquisition, create content and build positioning. |
| cto | 49 | Evaluate technology choices, architecture, build-vs-buy decisions and technical debt. |
| coo | 49 | Design operational processes, workflows, tooling, team structure and execution plans. |
| cpo | 46 | Scope product features, define MVPs, prioritize roadmaps and evaluate product-market fit. |
| vp-sales | 45 | Design the sales process, outreach, pipeline strategy and go-to-market motion. |
| c-suite-onboarding | 42 | Run a guided survey to capture the founder's knowledge and build the company profile. |
| board-meeting | 41 | Run a status review, read what you have done, and hand out the next action items. |

No indexed listings fall below the threshold; all 10 appear above.

## Why This Matters for Hermes Agents

The useful idea here is structured multi-perspective planning: instead of one agent answering a business question with a single view, the CEO role forces cross-functional input and dispatches the specialist that owns each domain. A Hermes agent can borrow that pattern to split a strategy question into finance, product, and marketing lenses and synthesize them.

The deliverables model is also worth copying: each role writes its output to `docs/` and updates `HUMAN_AGENDA.md`, so the work product is inspectable rather than lost in the conversation. The board-meeting skill then reads what you have done and hands back prioritized next actions, closing the loop.

The caveat is scope: these are role-playing prompts that produce advice and plans, not operators that execute on your behalf, so treat their output as counsel to verify rather than decisions made.

## Usage

| You say | What happens |
|---|---|
| "/ceo We're launching in 6 weeks, what do we cut?" | The CEO challenges the assumptions and dispatches the right specialists. |
| "/cmo Who are our top 5 competitors?" | The CMO returns competitor intel, positioning and go-to-market research. |
| "/cfo Walk me through unit economics" | The CFO produces pricing and runway numbers and explains what they mean. |
| "/cto Monolith or microservices?" | The CTO argues architecture and build-vs-buy with no resume-driven development. |
| "/cpo What's in the MVP?" | The CPO scopes the MVP, cuts bloat and writes the user stories. |
| "/c-suite-onboarding" | Interviews you about the project and briefs the whole team. |
| "/board-meeting" | Reads what you have done and hands out the next action items. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/pollow/c-suite-skills/main/skills/ceo/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/pollow/c-suite-skills/main/skills/cfo/SKILL.md | head -12
```

After installing, run `/c-suite-onboarding` to generate the `company-profile.md` every role reads, and confirm the SKILL.md files sit under `skills/` at the repo root.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cfo | Pass | Pass | Warn |
| chro | Pass | Pass | Pass |
| ceo | Pass | Pass | Pass |
| cmo | Pass | Pass | Warn |
| cto | Pass | Pass | Warn |
| coo | Pass | Pass | Warn |
| cpo | Pass | Pass | Warn |
| vp-sales | Pass | Pass | Pass |
| c-suite-onboarding | Pass | Pass | Pass |
| board-meeting | Pass | Pass | Pass |

The sample covers all 10 indexed listings. No skill carries a Fail; five carry a single Snyk Warn (cfo, cmo, cto, coo, cpo). These are prompt-only skills with no installable dependencies, so the risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 522 combined installs across 10 indexed listings; 17 GitHub stars; Apache-2.0 license; last pushed 2026-03-07. Counts drift over time.
- These are role-playing prompts that produce advice and plans; they do not act on your behalf or execute financial, legal, or personnel decisions.
- The team writes to `docs/`, `company-profile.md`, `HUMAN_AGENDA.md`, and `JOURNAL.md` in your repo; review those files before committing.
- Last pushed 2026-03-07, so the guidance may not reflect recent platform or market changes.

## Related

- [NextStage Skills - Spec-Driven Development Suite Setup](/hermes/skills/catalog/nextstage-brasil-skills-setup)
- [Nonlooped Roblox Suite - Production Luau Skills Setup](/hermes/skills/catalog/nonlooped-roblox-suite-setup)
- [ScraperAPI Skills - Web Scraping and Proxy Suite](/hermes/skills/catalog/scraperapi-skills-setup)
- [Adeonir Agent Skills - Coding Agent Suite Setup](/hermes/skills/catalog/adeonir-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `/c-suite-onboarding` first so every role reads the same company profile.
- Mark completed items in `HUMAN_AGENDA.md` before running `/board-meeting` for an accurate status review.
- Add `NOTE:` to agenda items to push context back to the team.
- Let `/ceo` dispatch the right specialist instead of calling each role directly.
- Use `skills/_role-template/` to add a new role by dropping a SKILL.md under `skills/`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
