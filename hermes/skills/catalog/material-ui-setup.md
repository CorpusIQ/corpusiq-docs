---
title: "Material UI Skills - React Component Library Setup"
description: "mui/material-ui - 3.0K combined installs: Material Design React component library skills for styling, theming, Next.js integration, and Tailwind CSS."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/material-ui-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "material-ui", "react", "design-system"]
---

# Material UI Skills - Setup Guide

**Source:** [mui/material-ui](https://www.skills.sh/mui/material-ui) via skills.sh - 3.0K combined installs across 5 indexed listings; first seen December 7, 2026 (Dec 7 evening sweep)
**GitHub:** [mui/material-ui](https://github.com/mui/material-ui), 99,465 stars, MIT license, master branch, last pushed 2026-12-08, not archived. The skills are a small slice of the MUI monorepo: styling, theming, Next.js, and Tailwind skills live in skills/<name>/SKILL.md, while material-ui-review lives under .agents/skills/ and .claude/skills/, and both plugin marketplaces (.agents/plugins/marketplace.json and .claude-plugin/marketplace.json) point their plugin source at ./skills.
**Category:** React UI Component Library (Material Design)
**Quality Tier:** 🟢 Green - 9 Pass, 0 Warn, 0 Fail across 3 sampled skills, and the repository carries an MIT license.

mui/material-ui is the MUI monorepo behind Material UI, one of the most widely used React component libraries and an independent implementation of Google's Material Design. Its agent skills cover styling approach selection (sx vs styled vs theme overrides vs global CSS), theming and design tokens, Next.js App and Pages router integration, and Tailwind CSS interoperability, plus an opt-in review skill that audits the current diff for regressions and correctness bugs.

The skills ship in a top-level skills/ directory and are published through both a Claude Code plugin marketplace manifest and a .agents plugin marketplace manifest, each pointing their plugin source at ./skills. Material UI is MIT licensed and free forever, and the skills inherit that license. The repository's last push of 2026-12-08 lands one day after this catalog's snapshot date.

## Installation

The repository README is the product-level README for the MUI library and does not document a skills install command. The skills are distributed as plugins: .claude-plugin/marketplace.json defines a Claude Code plugin named material-ui (display name "Material UI", source ./skills, category development, MIT license), and .agents/plugins/marketplace.json defines the matching .agents plugin. Install through either marketplace, or read the skill files directly from the tree:

```text
skills/material-ui-styling/SKILL.md
skills/material-ui-theming/SKILL.md
skills/material-ui-nextjs/SKILL.md
skills/material-ui-tailwind/SKILL.md
.agents/skills/material-ui-review/SKILL.md
```

## What It Provides

All 5 indexed listings appear in the table.

| Skill | Installs | Use For |
|---|---|---|
| material-ui-styling | 877 | choosing sx, styled, theme overrides, or global CSS when styling @mui/material components |
| material-ui-nextjs | 826 | integrating MUI with Next.js App and Pages routers, the Emotion cache, and next/font |
| material-ui-theming | 808 | building themes and design tokens with createTheme, ThemeProvider, and color schemes |
| material-ui-tailwind | 416 | combining MUI with Tailwind CSS v4 cascade layers and v3 interoperability |
| material-ui-review | 105 | opt-in diff review for regressions, correctness bugs, tests, and docs issues |

No indexed listings fall below the cutoff; all 5 appear above.

## Why This Matters for Hermes Agents

The material-ui-review skill is the standout pattern: it is opt-in only and refuses to trigger on a plain "review my changes" prompt, guarding against an agent silently swapping a focused review workflow in where a simple answer was wanted. The styling skill encodes a decision procedure (sx vs styled vs overrides vs global CSS) that prevents an agent from reaching for one mechanism and misapplying it. The theming skill covers the design-token surface, including CSS variables and color schemes, which is where React theming mistakes cluster. For a builder, the repository shows how a large monorepo can ship a handful of skills as a plugin by pointing two marketplace manifests at a single ./skills source directory. Because this is the full MUI monorepo rather than a dedicated skills repo, the skills are a thin layer over a very large codebase.

## Usage

| You say | What happens |
|---|---|
| Style this button with the sx prop | Uses material-ui-styling to pick the right styling approach |
| Set up MUI in my Next.js app | Uses material-ui-nextjs to wire the Emotion cache and router integration |
| Add a dark mode toggle | Uses material-ui-theming to add colorSchemes and switch light/dark |
| Make Tailwind utilities override MUI | Uses material-ui-tailwind to fix the cascade layer order |
| Customize the theme palette | Uses material-ui-theming to extend createTheme and tokens |
| /material-ui-review | Runs the opt-in review skill against the current diff |

## Verification

Confirm the skill files resolve on the master branch before installing:

```bash
curl -sL https://raw.githubusercontent.com/mui/material-ui/master/skills/material-ui-styling/SKILL.md | head -30
curl -sL https://raw.githubusercontent.com/mui/material-ui/master/.agents/skills/material-ui-review/SKILL.md | head -30
```

Both URLs return 200.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-07) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| material-ui-styling | Pass | Pass | Pass |
| material-ui-nextjs | Pass | Pass | Pass |
| material-ui-theming | Pass | Pass | Pass |

All 3 sampled skills pass Gen Agent Trust Hub, Socket, and Snyk; 3 of 5 indexed listings were sampled, the rest were not.

## Limitations

- Snapshot data, verified 2026-12-07: 3,032 combined installs across 5 indexed listings; 99,465 GitHub stars; MIT license; last pushed 2026-12-08. Counts drift over time.
- The last push (2026-12-08) postdates the catalog snapshot date of 2026-12-07.
- The README is the MUI product README, not a skills install guide; installation goes through the two plugin marketplace manifests.
- material-ui-review is not in the top-level skills/ directory; it ships only under .agents/skills/ and .claude/skills/.
- mui-release exists in the tree under .agents/skills/ and .claude/skills/ but is not among the 5 indexed listings.
- Only 3 of the 5 listings carry an indexed description; the material-ui-tailwind and material-ui-review descriptions were read from their SKILL.md files.

## Related

[HeroUI Skills - React & React Native UI Component Setup](/hermes/skills/catalog/heroui-skills-setup) | [Assistant UI Skills - AI Chat Interface Dev Suite Setup](/hermes/skills/catalog/assistant-ui-skills-setup) | [Frontend Design - Dark-First UI Aesthetic Skill](/hermes/skills/catalog/frontend-design-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Invoke material-ui-review only by name (/material-ui-review or $material-ui-review); a plain review request should not trigger it.
- Use material-ui-styling before writing custom style code to decide between sx, styled, and theme overrides.
- Both marketplace manifests point at ./skills, so install the whole set rather than copying individual files.
- Pass --comment or --fix to material-ui-review to post findings as a PR comment or apply them directly.
- For Tailwind v4, let material-ui-tailwind set the @layer order so MUI styles are not overridden by utilities.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
