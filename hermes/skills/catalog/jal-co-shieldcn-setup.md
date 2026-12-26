---
title: "Shieldcn Skills - README Badges and Charts Setup"
description: "jal-co/shieldcn: 0.3K combined installs across 1 listing; the shieldcn-badges skill for shadcn/ui-styled README badges, charts and headers."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jal-co-shieldcn-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "readme", "badges", "developer tooling"]
---

# Shieldcn Skills - Setup Guide

**Source:** [jal-co/shieldcn](https://www.skills.sh/jal-co/shieldcn) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 980 stars, MIT license, `main` branch, last pushed 2026-12-25, skill under `skills/shieldcn-badges/SKILL.md` in a multi-package repo (web app, CLI, engine and action), 777 files.
**Category:** README and developer tooling (badges, charts, headers and sponsor grids rendered as shadcn/ui components)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

jal-co/shieldcn is a shields.io alternative that renders badges, charts, headers and sponsor walls as real shadcn/ui components. The one indexed skill, `shieldcn-badges`, teaches a coding agent to add these to a README: badges, badge groups, download charts, header banners, contributor and sponsor grids, and full hero sections. It is part of a larger project that includes a hosted badge engine, a web Studio and a GitHub Action for star-history charts.

The skill is meant to be dropped into any project README so the agent adds polished, on-brand visuals without a human hand-crafting each badge. Badges render from the hosted shieldcn.dev service, so no local build is required.

## Installation

```bash
npx skills add jal-co/shieldcn
```

The README also shows per-agent flags:

```bash
npx skills add jal-co/shieldcn -a claude-code
npx skills add jal-co/shieldcn -a cursor
```

Badges render from the hosted service, for example `https://shieldcn.dev/npm/react.svg` and `https://shieldcn.dev/github/vercel/next.js/stars.svg`, so using the skill needs no local build step.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| shieldcn-badges | 315 | Add shadcn/ui-styled badges, badge groups, charts, headers, sponsor grids and README hero sections to a project README. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A README is the front door of an open-source project, and the difference between a stock badge row and a styled header is the first impression a repo makes. The shieldcn-badges skill packages that craft so an agent can add badges, charts and sponsor walls without hand-editing SVG. Because badges render from the hosted shieldcn.dev service, the skill is mostly about composing the right URLs and layout, which is a small, well-bounded task an agent can do reliably. For Hermes builders it is a good example of a single-purpose skill that stays in scope and returns quickly. The MIT license and active development make it low-friction to adopt.

## Usage

| You say | What happens |
|---|---|
| "Add badges to my README" | Loads shieldcn-badges and adds npm, stars and status badges as shadcn/ui-styled components. |
| "Make a header banner for this repo" | Composes a shieldcn header with the project title and subtitle. |
| "Add a download chart" | Embeds a chart badge from the shieldcn.dev chart endpoint. |
| "Show my contributors and sponsors" | Adds contributor and sponsor grids from the hosted service. |
| "Match the badges to my dark-mode site" | Applies the light/dark variants and theme options the skill documents. |
| "Give my README a full hero section" | Builds a hero with title, subtitle and badges as one block. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/jal-co/shieldcn/main/skills/shieldcn-badges/SKILL.md | head -8
```

After installing, ask the agent to add a badge to a scratch README and confirm it renders a shieldcn.dev URL.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| shieldcn-badges | Pass | Pass | Warn |

The single sampled skill passes the Gen Agent Trust Hub and Socket scanners and returns one Warn from Snyk. There is one indexed listing and it was sampled, so no unsampled listings remain to re-check.

## Limitations

- Snapshot data, verified 2026-12-25: 315 combined installs across 1 indexed listing; 980 GitHub stars; MIT; last pushed 2026-12-25. Counts drift over time.
- Badges render from the hosted shieldcn.dev service, so README visuals depend on that service being up.
- The skill is one component of a larger project (web app, CLI, engine and GitHub Action); this guide covers only the skill.
- The README fetch returned a 503 at snapshot time, so install commands here come from the raw README fetched separately.

## Related

- [Frontend Design - Dark-First UI Aesthetic Skill](/hermes/skills/catalog/frontend-design-setup)
- [components.build - UI Component Standards Setup](/hermes/skills/catalog/vercel-components-build-setup)
- [Ibelick Skills - UI Design and Taste Setup Guide](/hermes/skills/catalog/ibelick-skills-setup)
- [unslop-ui - De-AI Interface Copy and Chart Cleaner](/hermes/skills/catalog/unslop-ui-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the branded and dark/light variants the skill documents so badges match the project theme.
- Keep the README badge row minimal; a small, consistent set reads better than a wall of them.
- The star-history GitHub Action commits a light/dark SVG pair, which keeps charts working offline.
- For PR mode in the Action, grant contents and pull-requests write permissions in repository settings.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
