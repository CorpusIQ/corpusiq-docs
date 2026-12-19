---
title: "UI UX Pro Max Skills - Design Intelligence Setup"
description: "likaia/nginxpulse: 1.3K combined installs across 1 listing; the ui-ux-pro-max UI/UX design intelligence skill for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/likaia-nginxpulse-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "ui design", "ux", "frontend"]
---

# UI UX Pro Max - Setup Guide

**Source:** [likaia/nginxpulse](https://www.skills.sh/likaia/nginxpulse) via skills.sh - 1.3K combined installs across 1 indexed listing; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 2,727 stars, MIT license, `main` branch, last pushed 2026-11-04, the single indexed skill lives at `.codex/skills/ui-ux-pro-max/SKILL.md` with data and scripts under `.shared/ui-ux-pro-max/` (427 files).
**Category:** UI/UX design (skill hosted in the NginxPulse repo)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

The likaia/nginxpulse repository is primarily the NginxPulse project, a lightweight Nginx access-log analysis and visualization panel. Its one skills.sh-indexed skill is ui-ux-pro-max, a UI/UX design intelligence skill kept at `.codex/skills/ui-ux-pro-max/SKILL.md` with supporting data and scripts under `.shared/ui-ux-pro-max/`.

ui-ux-pro-max bundles 50 styles, 21 palettes, 50 font pairings, 20 charts and 8 stacks (React, Next.js, Vue, Svelte, SwiftUI, React Native, Flutter, Tailwind). Its action set spans plan, build, create, design, implement, review, fix, improve, optimize, enhance, refactor and check across websites, landing pages, dashboards, admin panels, e-commerce, SaaS, portfolios, blogs and mobile apps.

## Installation

The NginxPulse README documents the log-panel deployment (Docker, Docker Compose, single binary) and carries no `npx skills add` line for the skill; the skills.sh listing command is:

```bash
npx skills add likaia/nginxpulse
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ui-ux-pro-max | 1,344 | UI/UX design intelligence: styles, palettes, font pairings, charts and stack-specific guidance for planning, building and reviewing UI code. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Design output from an agent is only as good as the vocabulary it can draw on. ui-ux-pro-max gives an agent a concrete catalog of 50 styles, 21 palettes and 50 font pairings plus per-stack data (React, Vue, Svelte, SwiftUI, Flutter, Tailwind and more), so "make this dashboard feel like our product" resolves into a specific direction instead of a generic template.

The skill is self-contained: its data lives as CSV files (charts, colors, typography, stacks) with a search script, so an agent can query the catalog instead of guessing. For a builder wiring UI work into a coding agent, this is a low-friction way to add a design layer without a separate design tool.

The hosting quirk matters for discoverability: the skill ships inside the NginxPulse repo, so the skills.sh listing points at a repo whose README is about log analytics, not the skill. Install by source and read the skill's own SKILL.md for behavior.

## Usage

| You say | What happens |
|---|---|
| "Design a landing page for a SaaS product" | The skill picks a style, palette and type pairing and plans the layout. |
| "Make this dashboard look less generic" | It applies the style and palette catalog plus stack guidance to rework the UI. |
| "Review this component's UI/UX" | It checks the UI against the style, spacing and accessibility topics it covers. |
| "Build a mobile app screen in Flutter" | It applies the Flutter stack data and mobile-app elements to the design. |
| "Give me a color palette for this brand" | It pulls from the 21 palettes and color data. |

## Verification

Confirm the skill file exists on `main` before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/likaia/nginxpulse/main/.codex/skills/ui-ux-pro-max/SKILL.md | head -20
```

The supporting data lives under `.shared/ui-ux-pro-max/data/` (charts, colors, landing, products, prompts, styles, typography, ux-guidelines and per-stack CSVs), so confirm that directory is present if you copy the repo manually.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ui-ux-pro-max | Fail | Pass | Pass |

The single sampled skill fails the Gen Agent Trust Hub and passes Socket and Snyk. The skill ships its catalog as CSV data plus Python core and search scripts, so review the SKILL.md and those scripts before production use.

## Limitations

- Snapshot data, verified 2026-12-19: 1,344 combined installs across 1 indexed listing; 2,727 GitHub stars; MIT license; last pushed 2026-11-04. Counts drift over time.
- The repo is primarily the NginxPulse log-analytics project; the ui-ux-pro-max skill is a secondary artifact in the same repository, and the README does not document the skill.
- The skill is organized as a Codex skill (`.codex/skills/`) with shared data and scripts under `.shared/`; other hosts may need a manual copy.
- The Gen Agent Trust Hub verdict is Fail for this skill; review the SKILL.md and scripts before production use.

## Related

- [Emil Kowalski Skills - Design Engineering Suite Setup](/hermes/skills/catalog/emilkowalski-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install by source and read the skill's own SKILL.md; the repo README covers the NginxPulse panel, not the skill.
- Point agents at the `.shared/ui-ux-pro-max/data/stacks/` CSVs for stack-specific guidance.
- Treat the style and palette catalog as a starting vocabulary, then refine with the skill's check action.
- Copy the `.shared/ui-ux-pro-max/` directory alongside the SKILL.md if you install manually outside Codex.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
