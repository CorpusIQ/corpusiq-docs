---
title: "Dylanfeltus Skills - Research and Design Library Setup"
description: "dylanfeltus/skills: 2.0K combined installs across 10 listings; a library of AI agent skills for research, design, and content creation."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dylanfeltus-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "research", "design", "product hunt"]
---

# Dylanfeltus Skills - Setup Guide

**Source:** [dylanfeltus/skills](https://www.skills.sh/dylanfeltus/skills) via skills.sh - 2.0K combined installs across 10 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 180 stars, MIT license, `main` branch, last pushed 2026-09-17, one folder per skill at the repo root with `<name>/SKILL.md` plus a README, 23 files.
**Category:** Research and design agent skills (app intelligence, design systems, motion, content quality)
**Quality Tier:** 🟡 Yellow. 10 of 10 sampled skills, 3 scanners each: 25 Pass, 5 Warn, 0 Fail.

dylanfeltus/skills is a library of reusable AI agent skills for research, intelligence gathering, design and content creation, built by Stratus Labs. Each folder drops into an agent's skills directory and works with Claude Code, Cursor and other LLM tools.

The ten skills span four groups: research and intelligence (Hacker News search, Product Hunt, app store intel, USPTO trademark search), agent commerce (Privacy.com virtual cards), design (motion patterns, design tokens, creative direction, visual QA) and content quality (a recursive improvement loop).

## Installation

```bash
npx skills add dylanfeltus/skills
npx skills add dylanfeltus/skills --skill visual-qa
```

The first command installs every skill; the second installs a single skill. The CLI auto-detects the agent. For a manual install, copy a skill folder into the agent's skills directory and reference its SKILL.md.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| visual-qa | 524 | Use vision models to self-review screenshots against design intent, catching spacing, alignment, color and accessibility gaps. |
| trademark-search | 271 | Search the USPTO trademark database for name availability and registration details. |
| creative-direction | 257 | Image prompt templates, model selection and anti-generic patterns for visual assets. |
| producthunt | 235 | Search Product Hunt launches, products and makers via the GraphQL V2 API. |
| design-tokens | 201 | Generate type scales, color palettes, spacing systems, WCAG contrast checks and dark mode derivations. |
| motion-design-patterns | 178 | Framer Motion animation patterns: springs, staggers, layout animations, micro-interactions and page transitions. |
| recursive-improvement | 107 | Iterate output against explicit scoring criteria: generate, evaluate, diagnose, improve, repeat. |
| appstore-intel | 98 | Look up app details, ratings, reviews and search the iOS and Mac App Store and Google Play. |
| hn-search | 89 | Search and monitor Hacker News stories, comments and users via the Algolia API. |
| privacy-cards | 14 | Create and manage Privacy.com virtual cards for agent spending with a spending limit. |

No indexed listings fall below the threshold; all 10 appear above.

## Why This Matters for Hermes Agents

These skills hand an agent a set of read-only research surfaces that are tedious to wire up by hand: the Hacker News Algolia API, Product Hunt GraphQL V2, app store lookups and the USPTO trademark database. Loading them turns "check this name" or "how is this product doing" into one step instead of a custom API client.

The design skills pair well with an agent that produces UI: design-tokens generates the token math, motion-design-patterns supplies the Framer Motion recipes, and visual-qa closes the loop by reviewing screenshots against design intent before shipping.

Two skills carry an explicit caution: privacy-cards spends money through Privacy.com, and producthunt needs a developer token, so both are better gated than always-on.

## Usage

| You say | What happens |
|---|---|
| "Is this name trademarked?" | trademark-search checks the USPTO database for availability. |
| "Search HN for mentions of our tool" | hn-search queries the Algolia API and monitors for new posts. |
| "Give me a type scale and palette" | design-tokens generates tokens with WCAG contrast checks. |
| "Add a spring animation to this card" | motion-design-patterns loads the Framer Motion recipe. |
| "How is this app rated on the App Store?" | appstore-intel pulls ratings and reviews. |
| "Review this screenshot against the mockup" | visual-qa flags spacing, alignment and color gaps. |
| "Make this headline better, iteratively" | recursive-improvement loops against scoring criteria. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/dylanfeltus/skills/main/visual-qa/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| visual-qa | Pass | Pass | Pass |
| trademark-search | Pass | Pass | Warn |
| creative-direction | Pass | Pass | Pass |
| producthunt | Pass | Pass | Warn |
| design-tokens | Pass | Pass | Pass |
| motion-design-patterns | Pass | Pass | Pass |
| recursive-improvement | Pass | Pass | Pass |
| appstore-intel | Pass | Pass | Warn |
| hn-search | Pass | Pass | Warn |
| privacy-cards | Pass | Pass | Warn |

The sample covers all 10 listings: 25 Pass, 5 Warn, 0 Fail. The five Warns are all on Socket and track the skills that call external services (trademark-search, producthunt, appstore-intel, hn-search, privacy-cards).

## Limitations

- Snapshot data, verified 2026-12-24: 1,974 combined installs across 10 indexed listings; 180 GitHub stars; MIT; last pushed 2026-09-17. Counts drift over time.
- Several skills need credentials: producthunt (developer token) and privacy-cards (Privacy.com API key); the rest are keyless.
- privacy-cards creates spendable cards, so it is the highest-risk skill in the set and should run only with explicit approval.
- The skills are single-folder drops; there is no shared runtime or packaging beyond the SKILL.md and README per skill.

## Related

- [Frontend Design Skills - UI Composition and UX Review](/hermes/skills/catalog/hueyexe-frontend-agent-skills-setup)
- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)
- [Mobbin Skills - UI Reference Research Setup](/hermes/skills/catalog/mobbin-skills-setup)
- [Tesseract Video Skills - Agent Creative Suite Setup](/hermes/skills/catalog/tesseract-video-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install a single skill at a time to keep the always-on catalog small if you only need one surface.
- Gate privacy-cards and producthunt behind explicit approval; they spend money or carry tokens.
- Pair visual-qa with any screenshot-producing workflow to add a pre-ship review pass.
- Use recursive-improvement for copy where quality matters: headlines, CTAs and landing copy.
- The keyless research skills (hn-search, appstore-intel, trademark-search) are safe to load broadly.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
