---
title: "Starwind UI Skills - Astro and React Component Setup"
description: "starwind-ui/skills: 0.6K combined installs across 2 listings; agent skills for Starwind UI v3 components and Starwind Pro blocks."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/starwind-ui-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "starwind ui", "astro", "react", "svelte"]
---

# Starwind UI Skills - Setup Guide

**Source:** [starwind-ui/skills](https://www.skills.sh/starwind-ui/skills) via skills.sh - 0.6K combined installs across 2 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-11-27, two skills at `skills/starwind-ui/SKILL.md` and `skills/starwind-pro/SKILL.md` with rules, CLI, MCP and migration docs (399 files).
**Category:** UI components / Starwind
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 2 Warn, 0 Fail.

Starwind UI Skills provides agent skills for Starwind UI v3 in Astro, React, Vue and Svelte, plus Starwind Pro blocks for Astro. The repo is the skills package for the Starwind component system, carrying two SKILL.md files and a large `evals/` harness of repeatable forward tests.

The starwind-ui skill covers the full lifecycle: initialize or migrate, add and update styled components (Chart included), choose Primitive or Runtime layers, compose framework-correct UI with RTL support, and customize Tailwind CSS v4 themes. The starwind-pro skill discovers, installs and adapts Pro blocks while respecting license boundaries.

## Installation

```bash
npx skills add starwind-ui/skills
```

The skills prefer current Starwind sources over stale local copies: starwind.dev/llms.txt and llms-full.txt, the ai-manifest.json, per-page docs, and installed package docs in node_modules/@starwind-ui/ (version 1.6.0 and newer).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| starwind-ui | 400 | Manage Starwind UI v3 in Astro, React, Vue and Svelte: init, migrate, add and update components, theme, debug and RTL. |
| starwind-pro | 184 | Discover, install and adapt Starwind Pro blocks (Astro components), respecting license access. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Component libraries are where generic agents produce the most boilerplate drift: wrong framework syntax, stale imports, and hand-rolled components that ignore the design system. The starwind-ui skill pins the agent to current sources (llms.txt, ai-manifest.json, installed package docs) so it generates components that match the installed version instead of guessing.

The two-skill split mirrors a real licensing boundary: starwind-ui is the free core, while starwind-pro handles paid blocks and enforces license access, including keeping Pro license values in environment files rather than committed source. The evals/ directory is a strong signal that both skills are tested against real fixtures across Astro, React, Vue and Svelte.

## Usage

| You say | What happens |
|---|---|
| "Add a Chart component to my Astro app" | starwind-ui initializes or adds the styled Chart component for the framework. |
| "Migrate from Starwind v2 to v3" | starwind-ui runs the V2-to-V3 migration steps. |
| "Set up a dark theme with Tailwind v4" | starwind-ui customizes the Tailwind CSS v4 theme and RTL layout. |
| "Find a free pricing block" | starwind-pro searches Pro blocks and distinguishes free from paid availability. |
| "Adapt this Pro block to my project" | starwind-pro installs the exact command and adapts the Astro block. |
| "Upgrade from the Vue beta" | starwind-ui runs the Vue beta upgrade path. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/starwind-ui/skills/main/skills/starwind-ui/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/starwind-ui/skills/main/skills/starwind-pro/SKILL.md | head -12
```

After installing, confirm both skills appear in the agent skills directory and check that Pro license values live in `.env.local`, never in committed source.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| starwind-ui | Pass | Pass | Warn |
| starwind-pro | Pass | Pass | Warn |

Across the 2 sampled skills the scanners returned 4 Pass, 2 Warn and 0 Fail verdicts. Both skills are Pass on the Gen Agent Trust Hub and Socket, with Warn on Snyk.

## Limitations

- Snapshot data, verified 2026-12-20: 584 combined installs across 2 indexed listings; 1 GitHub star; MIT license; last pushed 2026-11-27. Counts drift over time.
- The skills target Starwind UI v3 specifically; older v2 projects need the migration path before new components apply.
- Starwind Pro blocks are licensed; the skill enforces access and expects Pro license values in environment files, not source.
- Only two skills are indexed, so the security sample is thin (2 of 2); re-check the skills.sh pages before production use.

## Related

- [DeepSeek Stack - Agent Skills Collection Setup](/hermes/skills/catalog/aicodeking-deepseek-stack-setup)
- [DeerFlow Skills - Deep Research Agent Setup](/hermes/skills/catalog/deer-flow-skills-setup)
- [Digital Marketing Pro - AI Marketing OS Setup](/hermes/skills/catalog/digital-marketing-pro-setup)
- [FuDesign2008 Open Skills - Jira, Git and Workflow Setup](/hermes/skills/catalog/fudesign-open-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let the skill read starwind.dev/llms.txt and the installed package docs before generating any component.
- Keep Pro license values in `.env.local`; the skill treats committed license values as a boundary violation.
- Use the MCP server (@starwind-ui/mcp 0.6.0 or newer) when available for current metadata.
- For charts, use the built-in Chart component rather than a hand-rolled SVG layer.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
