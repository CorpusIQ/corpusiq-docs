---
title: "Advertising Skills - Direct Response, Paid Ads Setup"
description: "realkimbarrett/advertising-skills: 4.7K combined installs across 12 listings; direct-response ads, paid funnels and copy systems for AI agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/realkimbarrett-advertising-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "advertising", "copywriting", "direct response", "paid ads"]
---

# Advertising Skills - Setup Guide

**Source:** [realkimbarrett/advertising-skills](https://www.skills.sh/realkimbarrett/advertising-skills) via skills.sh - 4.7K combined installs across 12 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 797 stars, no LICENSE file, `main` branch, last pushed 2026-03-26, skills under `skills/<category>/<skill-name>/SKILL.md` across copy-chief, foundations, operator-os, orchestrators and qa (20 files).
**Category:** Direct-response advertising and copywriting skills
**Quality Tier:** 🟡 Yellow. 12 of 12 sampled skills, 3 scanners each: 36 Pass, 0 Warn, 0 Fail.

Advertising Skills is Kim Barrett's direct-response and paid-media system for AI agents, published as reusable skills for Open Claw, Claude Code, Cursor, Windsurf, Codex and custom agent frameworks. It encodes copywriting and campaign thinking, not prompts, across paid acquisition (Meta, TikTok, YouTube), Eugene Schwartz-style copywriting, offer design and funnel architecture.

The library splits into five categories: Foundations (avatar and offer extraction), Copy Chief (Schwartz awareness mapping, mechanisms, headlines, objections), Operator OS (scroll-stopping creative, ad angles, conversion paths, performance diagnosis), QA (generic-language-killer), and Orchestrators (full-funnel-campaign-orchestrator). Skills are designed to chain: the README's example flow runs avatar-extraction through to objection-crusher to produce positioning, angles, ads and a funnel.

## Installation

The README's install guidance is Agent Skills pattern based, not `npx skills` based: it says to install into `.agents/skills/` and lists Claude Code, Cursor, Windsurf, Codex, custom agent frameworks and Open Claw as compatible. It carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add realkimbarrett/advertising-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| scroll-stopping-creative | 473 | Ad concepts that stop attention in the first 3 seconds (video ideas, thumbstoppers). |
| headline-matrix | 451 | High-performing headline variations across different angles and hooks. |
| offer-extraction | 407 | Turning a product or service into a compelling, high-converting offer. |
| objection-crusher | 399 | Identifying and neutralizing buyer objections and hesitation. |
| avatar-extraction | 392 | Defining exactly who the buyer is, what they want and what they have tried. |
| schwartz-awareness-mapper | 390 | Picking the awareness stage and messaging approach for cold vs warm audiences. |
| ad-angle-multiplier | 390 | Expanding one core idea into multiple distinct ad angles for testing. |
| generic-language-killer | 382 | Replacing vague, corporate or AI-sounding copy with specific human wording. |
| full-funnel-campaign-orchestrator | 364 | Coordinating every skill to build a complete campaign (ads plus funnel). |
| conversion-path-builder | 362 | Designing the optimal funnel from click to conversion. |
| mechanism-builder | 361 | Explaining why the solution works and why others failed. |
| performance-diagnosis | 359 | Diagnosing why campaigns underperform (high CPL, bad ads). |

No indexed listings fall below the threshold; all 12 appear above.

## Why This Matters for Hermes Agents

Direct-response advertising is a domain where generic AI output fails loudly: the same polished, forgettable copy every time. Advertising Skills encodes the thinking behind high-performing ads and funnels as chained skills, so an agent starts from audience definition and offer extraction before it ever writes a line, then routes through awareness mapping, mechanisms, headlines and objection handling.

For a Hermes agent building marketing systems, the value is the explicit workflow: each skill defines when to fire, what inputs it needs and what it must not do, and the skills chain into a full-funnel campaign. The QA layer (generic-language-killer) is a reusable de-fluffing step worth copying even outside advertising.

The publisher's framing is "better encoded thinking, not better prompts", which is exactly what makes skill packaging useful for repeatable, high-stakes copy and funnel work.

## Usage

| You say | What happens |
|---|---|
| "Build a booked-call campaign for my coaching offer" | Runs the chained flow: avatar-extraction, offer-extraction, schwartz-awareness-mapper, mechanism-builder, ad-angle-multiplier, scroll-stopping-creative, conversion-path-builder, objection-crusher, then generic-language-killer. |
| "Write 10 ad angles from this core idea" | Uses ad-angle-multiplier to expand one idea into distinct angles for creative testing. |
| "Why are my Meta campaigns underperforming?" | Runs performance-diagnosis on cost per lead and ad performance. |
| "This copy sounds generic" | Runs generic-language-killer to replace vague language with specific, human wording. |
| "What is the awareness stage for this cold audience?" | Uses schwartz-awareness-mapper to pick the right messaging approach. |
| "Kill the objections on this landing page" | Uses objection-crusher to identify and neutralize buyer objections. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/realkimbarrett/advertising-skills/main/skills/copy-chief/headline-matrix/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/realkimbarrett/advertising-skills/main/skills/foundations/offer-extraction/SKILL.md | head -12
```

After installing, confirm the skill folders appear under `.agents/skills/` (or your agent's skills directory).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| scroll-stopping-creative | Pass | Pass | Pass |
| headline-matrix | Pass | Pass | Pass |
| offer-extraction | Pass | Pass | Pass |
| objection-crusher | Pass | Pass | Pass |
| avatar-extraction | Pass | Pass | Pass |
| schwartz-awareness-mapper | Pass | Pass | Pass |
| ad-angle-multiplier | Pass | Pass | Pass |
| generic-language-killer | Pass | Pass | Pass |
| full-funnel-campaign-orchestrator | Pass | Pass | Pass |
| conversion-path-builder | Pass | Pass | Pass |
| mechanism-builder | Pass | Pass | Pass |
| performance-diagnosis | Pass | Pass | Pass |

The sample covers 12 of 12 indexed listings, with all 36 verdict cells reporting Pass across the Gen Agent Trust Hub, Socket and Snyk. The tree ships only markdown (SKILL.md plus references), with no executable scripts or dependencies to review.

## Limitations

- Snapshot data, verified 2026-12-18: 4,730 combined installs across 12 indexed listings; 797 GitHub stars; no LICENSE file; last pushed 2026-03-26. Counts drift over time.
- The README states an MIT license, but the repo tree has no LICENSE file and GitHub reports no license; treat licensing as unresolved before redistribution.
- The README's category lists name more skills (voice-of-customer-miner, proof-harvester, positioning-core, market-sophistication-analyzer, close-architect, landing-page-architect and others) than the 12 indexed listings; the skills.sh index trails the catalog the README describes.
- The README's example flow names skills in sequence without quoting each skill's full interface; the SKILL.md files are the source of truth.

## Related

- [Claude Marketing Skills - Marketer Agent Suite Setup](/hermes/skills/catalog/dgtldept-claude-marketing-setup)
- [Email Marketing Bible - Campaign Safety-Gate Setup](/hermes/skills/catalog/cosmoblk-email-marketing-bible-setup)
- [AI Marketing Skills - Growth, SEO and Content Ops Setup](/hermes/skills/catalog/ericosiu-ai-marketing-skills-setup)
- [Copywriting Skills - Direct Response Ads and Pages Setup](/hermes/skills/catalog/robpalmer99-claude-code-copywriting-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Follow the README's chained flow (avatar-extraction through objection-crusher) for a booked-call campaign rather than firing skills in isolation.
- Run generic-language-killer last, as a QA pass over the assembled copy.
- The skills install into `.agents/skills/` and work with any Agent Skills pattern agent, not only Claude Code.
- Treat the 12 indexed listings as a subset: the README names additional skills that may join the index later.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
