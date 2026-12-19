---
title: "Mobile Design Skills - Professional Mobile UI Setup"
description: "rubenglez/mobile-design: 0.8K combined installs across 1 listing; professional mobile UI design, implementation and review for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rubenglez-mobile-design-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "mobile design", "ui", "ux"]
---

# Mobile Design - Setup Guide

**Source:** [rubenglez/mobile-design](https://www.skills.sh/rubenglez/mobile-design) via skills.sh - 0.8K combined installs across 1 indexed listing; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 16 stars, MIT license, `main` branch, last pushed 2026-12-16, SKILL.md at the repo root with 19 reference files under `references/` plus `evals/` and `research/` (33 files).
**Category:** Mobile UI/UX design and review
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Mobile Design is an agent skill that works like a senior mobile product designer for iOS and Android, whatever the stack: native, cross-platform or a mobile web app. It shapes briefs, designs screens and flows, critiques and polishes existing UI, hardens states and edge cases, and adapts designs across platforms and window sizes.

The output is design decisions (structure, specs, tokens, copy, motion and critique) in platform-neutral terms, so they apply to any implementation. Version 1.0 is framework-agnostic: it no longer ships React Native, Expo, SwiftUI or Compose code, and the agent translates the decisions into your project's own stack.

## Installation

```bash
npx skills add RubenGlez/mobile-design
```

Then ask your agent for mobile design work. `SKILL.md` lives at the repo root, so `npx skills add` copies the whole repository into the consumer's skill folder; agents load only `SKILL.md` and the references a task needs.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| mobile-design | 760 | Shaping briefs, designing screens and flows, critiquing and polishing UI, hardening states and edge cases, and adapting designs across platforms. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Mobile UI is where generic, AI-generated output is most obvious, and Mobile Design attacks that directly. It encodes a craft floor in three tiers: a non-negotiable Floor (access, platform integrity, state safety, honesty), Reflexes (the tells of generated mobile UI, each paired with a better starting point) and Finish checks, so "make this home screen feel like our product" produces specific decisions instead of a template.

The structured critique path is the standout for builders: first impression, a specificity verdict, five ordered lenses, a trunk test, Nielsen scoring, cognitive load, personas, a goodwill meter, P0-P3 severity and stable rule IDs. That makes review repeatable and diffable, which is exactly what a design review inside an agent loop needs. Motion, accessibility and UX writing are treated as first-class design surfaces rather than afterthoughts.

## Usage

| You say | What happens |
|---|---|
| "Use mobile-design to critique this onboarding flow" | It runs the structured critique and returns a severity-scored report with rule IDs. |
| "This home screen looks generic. Make it feel like our product" | It applies the specificity playbook (design read, material inventory, signature object, mirror test). |
| "Design the empty, loading and error states for the transactions list" | It hardens the four data states plus loading timing and offline. |
| "Adapt this iPhone design for Android tablets" | It translates the design across platform and window sizes. |
| "Give me a motion spec for this transition" | It writes a motion spec with springs, gesture phases and haptics. |

## Verification

Confirm the skill file exists on `main` before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/RubenGlez/mobile-design/main/SKILL.md | head -20
```

After installing, confirm the skill landed in your agent's skills folder and that `references/` (19 files) came along; agents load only SKILL.md and the references a task needs.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| mobile-design | Pass | Pass | Pass |

The single sampled skill passes all three scanners. The skill ships documentation only (SKILL.md plus markdown references, evals and research; no executable scripts), which is consistent with the clean verdicts.

## Limitations

- Snapshot data, verified 2026-12-19: 760 combined installs across 1 indexed listing; 16 GitHub stars; MIT license; last pushed 2026-12-16. Counts drift over time.
- The output is design decisions in platform-neutral terms, not implementation code; the agent translates them into your project's stack.
- The interactive showcase and fictional product cases live in a separate repository, intentionally kept out of the installed skill.
- A small repo (16 stars) with a single maintainer; check the evals/ and research/ folders for the reasoning behind v1.0.

## Related

- [NestJS Skills - Seven Agent Skills for NestJS Setup](/hermes/skills/catalog/amirtaherkhani-nestjs-skills-setup)
- [Liuchiawei Agent Skills - Frontend and 3D Craft Setup](/hermes/skills/catalog/liuchiawei-agent-skills-setup)
- [rar-skills (robsonrung) - Agent Engineering Skills Setup](/hermes/skills/catalog/rar-skills-setup)
- [ScreensDesign MCP - Mobile App Research Skill Setup](/hermes/skills/catalog/screensdesign-com-screensdesign-agent-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Offer an optional DESIGN.md when a task makes durable decisions, and read it when it is present.
- Run the design read (material inventory, signature object, mirror test) before proposing changes so the output is not interchangeable.
- Keep the craft floor in mind: the Floor is non-negotiable, then Reflexes, then Finish.
- Ask for the critique with rule IDs when you want a review you can diff later.
- Use the Harden mode for states and edge cases before shipping anything user-facing.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
