---
title: "Gluestack Agent Skills - UI Component Styling Setup"
description: "gluestack/agent-skills - 2.6K combined installs: opinionated gluestack-ui v4 and v5 styling, component, and validation skills for React Native agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gluestack-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "gluestack-ui", "react native", "tailwind css"]
---

# Gluestack Agent Skills - Setup Guide

**Source:** [gluestack/agent-skills](https://www.skills.sh/gluestack/agent-skills) via skills.sh - 2.6K combined installs across 9 indexed listings; first seen December 7, 2026 (Dec 7 evening sweep)

**GitHub:** [gluestack/agent-skills](https://github.com/gluestack/agent-skills), 1 star, MIT license, branch main, last pushed 2026-11-17, not archived. Skills live under .agents/skills/gluestack-ui-v4/ and .agents/skills/gluestack-ui-v5/, each a SKILL.md, with a package.json and a LICENSE at the repo root.

**Category:** UI Component Library (gluestack-ui)

**Quality Tier:** 🟢 Green - 6 Pass, 0 Warn, 0 Fail across 2 parsed skills; gluestack-ui-v4:creating-components returned no parsed verdicts on all three scanners.

gluestack/agent-skills is the vendor-maintained skill collection for gluestack-ui, an open-source React Native and web component library. It packages two skill families, gluestack-ui-v5 (Tailwind CSS v4, NativeWind v5 / UniWind) and gluestack-ui-v4, each split into sub-skills for setup, components, creating-components, styling, variants, performance, and validation, so an agent loads only the slice of guidance a given task needs. Each top-level skill is an overview that coordinates its sub-skills.

The two families are sized for token efficiency: the README lists per-file line counts so an agent can budget context before loading a sub-skill. Install counts are heavily concentrated in the two top-level skills (gluestack-ui-v5 at 1,617 and gluestack-ui-v4 at 802), while the seven v4 sub-skills sit between 17 and 25 installs. The guidance is vendor-authored and tracks the library's own changes across the v4 to v5 transition.

## Installation

Install all skills from the repo:

```bash
npx skills add gluestack/agent-skills
```

Install only a specific skill:

```bash
npx skills add gluestack/agent-skills --skill gluestack-ui-v5
npx skills add gluestack/agent-skills --skill gluestack-ui-v4
```

After installation the skills are available to your agent and are used when relevant tasks are detected.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| gluestack-ui-v5 | 1,617 | enforcing gluestack-ui v5 styling patterns: semantic tokens, Tailwind CSS v4, NativeWind v5 / UniWind |
| gluestack-ui-v4 | 802 | enforcing gluestack-ui v4 styling patterns: semantic tokens, component usage, spacing, dark mode |
| gluestack-ui-v4:creating-components | 25 | step-by-step v4 component creation: planning, structure, styling, and TypeScript |
| gluestack-ui-v4:performance | 22 | v4 performance and cross-platform patterns: native/web, memoization, animations |
| gluestack-ui-v4:validation | 21 | v4 validation checklist and anti-patterns for code review |
| gluestack-ui-v4:setup | 20 | installing gluestack-ui v4 via the official CLI and manual paths |
| gluestack-ui-v4:components | 19 | v4 component usage: selection, props vs className, compound patterns, icons |
| gluestack-ui-v4:styling | 18 | v4 styling: colors, spacing, dark mode, tva variants, className merging |
| gluestack-ui-v4:variants | 17 | creating custom v4 component variants with tva |

All 9 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

gluestack-ui has a large API surface with strong opinions, and an agent that guesses props, styling, or component structure will produce non-idiomatic code. These skills encode the library's own conventions, semantic tokens, props over className, copy-paste composition, compound sub-components, and tva variants, so an agent follows the vendor's patterns instead of improvising. The overview-plus-sub-skills structure is the operational win: rather than loading one large instruction file, an agent pulls only the slice a task needs (setup for installs, variants for a new button), which keeps context small and focused. It is a clean template for structuring any component-library skill collection, with the README's per-file line counts as a token budget. Adoption is a single skills CLI command, and because the guidance is vendor-maintained, it tracks breaking changes between v4 and v5 that a third-party source would lag.

## Usage

| You say | What happens |
|---|---|
| "Build a button with variants" | Uses gluestack-ui-v5 or v4 plus the variants sub-skill to create tva variants |
| "Set up gluestack-ui in this project" | Uses the setup sub-skill for the CLI and NativeWind / UniWind install path |
| "Create a new component" | Uses creating-components for planning, structure, styling, and TypeScript |
| "Review this component code" | Uses validation to run the checklist and flag anti-patterns |
| "Optimize this screen for performance" | Uses performance for memoization and cross-platform guidance |
| "Fix the dark mode styling" | Uses styling for semantic tokens, dark mode, and className merging |

## Verification

Confirm the README and a representative skill body resolve on the main branch before installing:

```bash
curl -sL https://raw.githubusercontent.com/gluestack/agent-skills/main/README.md | head -30
curl -sL https://raw.githubusercontent.com/gluestack/agent-skills/main/.agents/skills/gluestack-ui-v5/SKILL.md | head -30
```

The skills.sh listing resolves too:

```bash
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/gluestack/agent-skills
```

All URLs return 200.

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| gluestack-ui-v5 | Pass | Pass | Pass |
| gluestack-ui-v4 | Pass | Pass | Pass |
| gluestack-ui-v4:creating-components | not parsed | not parsed | not parsed |

The two top-level skills pass all three scanners; gluestack-ui-v4:creating-components carries not parsed on all three. 3 of the 9 indexed listings were sampled; the rest were not.

## Limitations

- Snapshot data, verified December 7, 2026: 2,561 combined installs across 9 indexed listings; 1 GitHub star; MIT license; last pushed 2026-11-17. Counts drift over time.
- Install counts are concentrated in the two top-level skills; the seven v4 sub-skills are indexed as colon-named entries (gluestack-ui-v4:setup and so on) and range from 17 to 25 installs.
- The migrate-to-v5 skill exists in the tree (.agents/skills/gluestack-ui-v4/migrate-to-v5/SKILL.md) but has no separate indexed listing.
- Only 3 of 9 listings carry a skills.sh security verdict, and one of those (gluestack-ui-v4:creating-components) was not parsed by the scanners.
- The repository is new and lightly adopted (1 star); the guidance quality is high but the install base is still small.

## Related

[HeroUI Skills - React & React Native UI Component Setup](/hermes/skills/catalog/heroui-skills-setup) | [Assistant UI Skills - AI Chat Interface Dev Suite Setup](/hermes/skills/catalog/assistant-ui-skills-setup) | [Frontend Design - Dark-First UI Aesthetic Skill](/hermes/skills/catalog/frontend-design-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the two top-level skills together (or use the all-skills default) so the overview can dispatch to sub-skills.
- For a v4 to v5 migration, fetch the migrate-to-v5 skill directly from the repo tree; it is not separately indexed.
- Load only the sub-skill a task needs (setup, styling, or variants) to keep context small; the README lists per-file line counts.
- Prefer v5 guidance for new projects (Tailwind CSS v4, NativeWind v5 / UniWind) and reserve v4 for existing v4 codebases.
- Run the validation sub-skill after any component work; it is a ready-made code-review checklist.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
