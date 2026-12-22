---
title: "Duolingo Skills - Product Playbook Skill Pack Setup"
description: "hktitan/duolingo: 2.0K combined installs across 45 listings; a router over 44 skills distilling the Duolingo playbook for building products."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/hktitan-duolingo-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "product", "gamification", "retention", "growth"]
---

# Duolingo Skills - Setup Guide

**Source:** [hktitan/duolingo](https://www.skills.sh/hktitan/duolingo) via skills.sh - 2.0K combined installs across 45 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 14 stars, MIT license, `main` branch, last pushed 2026-09-22, a `duolingo` router plus 44 skills under `skills/duo-*/SKILL.md` with a `docs/` and `scripts/` folder (566 files).
**Category:** Product strategy / growth and retention playbooks
**Quality Tier:** 🟡 Yellow. 20 of 45 sampled skills, 3 scanners each: 58 Pass, 2 Warn, 0 Fail.

Duolingo Skills is a skill router over 44 granular agent skills distilled from 750 English posts on the Duolingo blog plus the Duolingo Handbook. Type `/duolingo`, describe a problem, and the router maps it to the one or two skills that own it. The point is not skills about Duolingo; Duolingo is the case study and your product is the target.

Each skill is self-contained: the figure, mechanism and tradeoff live in the node, never behind a link, and citations are stamped with the date they were true. A CI check fails any node that tells the agent to go read a live site, so the suite works offline and will survive Duolingo reorganizing its blog again. Skills cover gamification, design, retention, voice, growth, experimentation, streaks, memory and decay, difficulty calibration, motivation, progression and monetization.

## Installation

```bash
# everything (router + all skills)
npx skills add HKTITAN/duolingo

# just the router and one skill
npx skills add HKTITAN/duolingo --skill duolingo --skill duo-streak-mechanics
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| duo-gamification | 136 | Add Duolingo-style play to any product: XP, juicy feedback, leagues, celebrations and the anti-grind discipline. |
| duo-design | 91 | UI patterns from the Duolingo design system: motion, design tokens, sound, accessibility and error-as-delight. |
| duo-retention | 66 | Retention engineering: habit loops, streaks, leagues, churn diagnostics and day-N drop-off. |
| duo-voice | 55 | Write product copy in the Duolingo voice: wholesome but unhinged, character-driven, screenshot-worthy. |
| duo-growth | 55 | Growth that does not break retention: viral loops, brand-as-acquisition, referrals and localization. |
| duo-experimentation | 55 | Experimentation as a decision protocol: hypothesis design, metrics, guardrails, sample size and kill criteria. |
| duo-product | 54 | Make product decisions the Duolingo way: long view, ruthless prioritization and ship-and-learn. |
| duo-culture | 52 | Build a team the way Duolingo did: talent density, candor protocol and no process unless it improves decisions. |
| duo-streak-mechanics | 48 | Design an unbroken-chain commitment counter: daily bar, slack, pauses and what it quietly certifies. |
| duo-character-systems | 48 | Build a reusable cast, illustration style and avatar system a small team can produce at volume. |
| duo-difficulty-calibration | 46 | Put each user at the edge of what they can do with a joint item-user difficulty model. |
| duo-perceived-progress | 43 | Make effort feel like it is going somewhere: progress granularity, honest timelines and can-do framing. |
| duo-memory-and-decay | 43 | Decide when to resurface material and treat capability as rotting rather than banked. |
| duolingo | 42 | Router over the whole suite: pick the skill that fits a problem and the order to run them. |
| duo-learner-motivation | 42 | Keep people attempting a skill they believe they are bad at by lowering the cost of being wrong. |
| duo-progression-design | 41 | Decide what a product teaches, in what order, and design the removal of support on a schedule. |

The remaining 29 indexed listings range from 35 to 40 installs.

## Why This Matters for Hermes Agents

Most company-playbook content stops at the anecdote: Duolingo has a streak, therefore add a streak. That is trivia and does not survive contact with a product that is not a language app. This suite extracts the mechanism under each move, the numbers that justify it, and the precondition it needs, then makes you check whether you actually share that precondition.

For agent builders, the router is the interesting part: a single `/duolingo` entry point that inspects a problem and dispatches to the right specialist skill, in order. That is a reusable pattern for packaging a large skill library behind one dispatch surface instead of forcing the user to remember 45 names.

The offline, self-contained design also matters. Every node carries its own evidence and stamped citations, so a Hermes agent can cite a mechanism without a network round-trip and without chasing a link that may have rotted.

## Usage

| You say | What happens |
|---|---|
| "How do I make onboarding actually teach instead of overwhelm?" | The router maps to duo-progression-design and duo-attention-budget for sequencing and load. |
| "Diagnose why my B2B tool churns in week two" | Routes to duo-retention plus duo-return-triggers for habit and win-back mechanics. |
| "Should I add a streak to my product?" | duo-streak-mechanics checks whether the precondition holds before recommending a streak at all. |
| "Rewrite these push notifications to feel human" | duo-voice rewrites the strings in the Duolingo voice, threat copy included. |
| "Our north-star metric is being gamed" | duo-metric-design inspects the metric for the ways it can be gamed. |
| "What should be free versus paid?" | duo-freemium-monetization places the paid line without killing the free tier. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/HKTITAN/duolingo/main/skills/duo-gamification/SKILL.md | head -12
```

The router also ships a self-test: the run that produced its worked examples doubles as an end-to-end check and caught two stale router files, now a CI check.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| duo-gamification | Pass | Pass | Pass |
| duo-design | Pass | Pass | Pass |
| duo-retention | Pass | Pass | Pass |
| duo-voice | Pass | Pass | Warn |
| duo-growth | Pass | Pass | Pass |
| duo-experimentation | Pass | Pass | Pass |
| duo-product | Pass | Pass | Pass |
| duo-culture | Pass | Pass | Pass |
| duo-streak-mechanics | Pass | Pass | Pass |
| duo-character-systems | Pass | Pass | Pass |
| duo-difficulty-calibration | Pass | Pass | Pass |
| duo-perceived-progress | Pass | Pass | Pass |
| duo-memory-and-decay | Pass | Pass | Pass |
| duolingo | Pass | Pass | Warn |
| duo-learner-motivation | Pass | Pass | Pass |
| duo-progression-design | Pass | Pass | Pass |
| duo-return-triggers | Pass | Pass | Pass |
| duo-motivation-and-attachment | Pass | Pass | Pass |
| duo-attention-budget | Pass | Pass | Pass |
| duo-freemium-monetization | Pass | Pass | Pass |

The sample covers 20 of 45 indexed listings. All 20 pass the Gen Agent Trust Hub and Socket, and 18 carry a full Pass across all three scanners; duo-voice and the duolingo router carry a Warn on Snyk. No sampled skill carries a Fail.

## Limitations

- Snapshot data, verified 2026-12-21: 1,979 combined installs across 45 indexed listings; 14 GitHub stars; MIT license; last pushed 2026-09-22. Counts drift over time.
- The install index lists 45 listings but the README describes a router over 44 skills; the difference is a single extra indexed listing at the low end.
- The suite leans on Duolingo as the source case study, so the value depends on translating each mechanism to a product that is not a language app.
- Skills are instruction-first and run with zero tools; they reason over your product context rather than pulling live data.
- The design system source, design.duolingo.com, now redirects to a blog hub; the suite works around this by keeping every figure inside the node.

## Related

- [ComfyUI Expert Skills - Video Production Setup](/hermes/skills/catalog/comfyui-expert-setup)
- [Roblox Agent Skills - Production Roblox Skill Suite](/hermes/skills/catalog/roblox-agent-skills-setup)
- [NestJS Skills - Seven Agent Skills for NestJS Setup](/hermes/skills/catalog/amirtaherkhani-nestjs-skills-setup)
- [Microsoft Fabric Skills - Power BI Agent Suite](/hermes/skills/catalog/microsoft-fabric-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with the `duolingo` router rather than browsing 44 names; it dispatches and orders the skills for you.
- Check the precondition before applying a mechanism; several skills will honestly answer "no, and here is why" for a product that does not fit.
- Cite the stamped dates when you quote a mechanism; every node records when a source was true.
- Route design and UI craft to the design-engineering companion rather than duo-design's rationale layer.
- Keep the suite offline-friendly: it is built to run without the network, so do not add links back to live Duolingo pages.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
