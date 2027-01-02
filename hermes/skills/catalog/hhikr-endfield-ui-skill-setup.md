---
title: "Endfield UI Skill - Industrial Precision Design System Setup"
description: "hhikr/endfield-ui-skill: 0.1K combined installs across 1 listing; an Arknights Endfield inspired industrial design system skill for UI."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/hhikr-endfield-ui-skill-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "design system", "ui", "css"]
---

# Endfield UI Skill - Setup Guide

**Source:** [hhikr/endfield-ui-skill](https://www.skills.sh/hhikr/endfield-ui-skill) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 352 stars, NOASSERTION license, `main` branch, last pushed 2026-12-29, a root `SKILL.md` with references, templates and assets, 116 files.
**Category:** UI and design systems (industrial precision design language)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

hhikr/endfield-ui-skill is an open Agent Skills package for building authentic, non-templated UI inspired by Arknights: Endfield across web, mobile web, desktop consoles, iOS, Android, Flutter, React Native and mini programs. It uses no game assets and is an unofficial, fan-made design language with no affiliation to the game or its developer.

The skill ships a root SKILL.md with a four-step method plus geometry, typography, terrain and motion guidance, a full design-system spec, seven platform guides, design tokens, zero-dependency CSS primitives, a roughly 3 KB terrain contour engine, a variable Saira font, and mechanical motion with prefers-reduced-motion fallbacks. The primary documentation and README are written in Chinese.

## Installation

Install with the skills CLI, or target one agent:

```bash
npx skills add hhikr/endfield-ui-skill
npx skills add hhikr/endfield-ui-skill -a codex
```

For Claude Code or Codex, clone it into a global skills directory. For rule-file tools (AGENTS.md, .cursorrules, GEMINI.md), vendor the repository and add a line that tells the agent to read the SKILL.md first, then follow its steps and asset conventions.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| endfield-ui | 115 | Builds Arknights Endfield inspired industrial precision UI across web, mobile, desktop and Flutter. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A design system that is mostly rules and tokens is exactly the kind of constraint an agent applies reliably: the skill gives exact geometry (2px to 6px indents, sharp cards, pill and morph buttons), a dual light and dark concrete palette with WCAG AA auto-calibration, and a set of mechanical easing curves, so an agent produces a coherent look instead of a generic template.

The standout asset is the terrain contour engine: a roughly 3 KB runtime that generates irregular ridges, saddles and closed peak rings from fBm noise and Marching Squares, cut to any crop and zoom. That gives a Hermes agent a distinctive, deterministic background motif it can actually ship in a web page or a Flutter screen.

For builders targeting multiple surfaces, the platform guides and the shared tokens.json mean one design language carries across web, mobile web, iOS, Android, Flutter and mini programs without hand-translating values per platform.

## Usage

| You say | What happens |
|---|---|
| "Make this dashboard in Endfield style" | Applies the dual concrete palette, geometry and mechanical motion to the layout. |
| "Build a mobile app screen" | Follows the mobile-web or iOS platform guide with the bottom Dock and Bottom Sheet. |
| "Generate a terrain background" | Runs the contour engine to produce a ridge and saddle backdrop. |
| "Create a Flutter screen with the design tokens" | Uses the Flutter reference kit with the Saira font and token values. |
| "Add the mechanical motion to my UI" | Applies the damping curves with a prefers-reduced-motion fallback. |

## Verification

Confirm the skill and its token reference exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/hhikr/endfield-ui-skill/main/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/hhikr/endfield-ui-skill/main/references/tokens.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| endfield-ui | Pass | Pass | Warn |

The sample covers the single indexed listing, with 2 Pass, 1 Warn and 0 Fail across the three scanners (Snyk Warn).

## Limitations

- Snapshot data, verified 2027-01-02: 115 combined installs across 1 indexed listing; 352 GitHub stars; NOASSERTION license; last pushed 2026-12-29. Counts drift over time.
- GitHub reports NOASSERTION while the README states PolyForm Noncommercial 1.0.0, which allows non-commercial use only; treat it as source-available for non-commercial work.
- It is a single skill with a single indexed listing and no related skills in the suite.
- The primary documentation and README are written in Chinese, so English readers lean on the code, tokens and demos.
- The project is unofficial and fan-made; it is not affiliated with the game or its developer and ships no official assets.

## Related

- [UI Skills - Design Engineer Skill Registry Setup](/hermes/skills/catalog/ibelick-ui-skills-setup)
- [daisyUI Skills - Tailwind Component Tokens](/hermes/skills/catalog/daisyui-skills-setup)
- [Swiss Design Skill - Swiss Style Tailwind System Setup](/hermes/skills/catalog/swiss-design-skill-setup)
- [Mobile App UI Design Skill - Mobile Interface Setup](/hermes/skills/catalog/mobile-app-ui-design-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let the agent read the SKILL.md before assets, so the four-step method drives the build.
- Use the demo pages as a live reference for viewport, polarity and industry theme switching.
- Keep the reduced-motion fallback on; the damping curves degrade cleanly when it is enabled.
- Prefer the shared tokens.json over hardcoding values so the palette stays consistent across platforms.
- Review the licence terms before commercial use; the project states PolyForm Noncommercial.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
