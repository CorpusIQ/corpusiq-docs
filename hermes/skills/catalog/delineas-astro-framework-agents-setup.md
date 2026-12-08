---
title: "Astro Framework Agents - Astro Build Skills Setup"
description: "delineas/astro-framework-agents: 2.4K combined installs across 2 listings; agent skills for building fast, content-driven websites with Astro."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/delineas-astro-framework-agents-setup/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skill setup", "astro", "web development"]
---

# Astro Framework Agents - Setup Guide

**Source:** [delineas/astro-framework-agents](https://www.skills.sh/delineas/astro-framework-agents) via skills.sh - 2.4K combined installs across 2 indexed listings; first seen December 8, 2026 (Dec 8 morning sweep)

**GitHub:** [delineas/astro-framework-agents](https://github.com/delineas/astro-framework-agents), 51 stars, MIT license, branch main, last pushed 2026-04-01, not archived. Skills live under `skills/<name>/SKILL.md` (astro-framework and learning-astro); astro-framework also ships references/ (14 files) and rules/ (9 files), while learning-astro ships concepts/, guides/ (3 lessons), reflect/, and help/.

**Category:** Agent skills for building with Astro: islands architecture, content collections, SSR adapters, and view transitions.

**Quality Tier:** 🟢 Green. 6 Pass, 0 Warn, 0 Fail across 2 sampled skills.

delineas/astro-framework-agents is a two-skill repo from Dani Primo (Web Reactiva) that packages Astro expertise for agents supporting the Agent Skills specification: Claude Code, Cursor, Cline, OpenAI Codex, and others. astro-framework is a reference skill for experienced developers writing Astro code; learning-astro is an interactive tutorial that teaches Astro from scratch by building a personal blog.

Install volume is concentrated in astro-framework (2,312 of the 2,402 combined installs), with learning-astro at 90. The reference skill covers islands architecture, content collections, SSR adapters, view transitions, server islands, sessions, actions, i18n routing, and integrating React/Vue/Svelte/Solid, backed by a references/ directory and context-specific rules/ files.

## Installation

The README documents per-skill installs via the skills CLI:

```bash
npx skills add https://github.com/delineas/astro-framework-agents --skill astro-framework
npx skills add https://github.com/delineas/astro-framework-agents --skill learning-astro
```

Manual install: clone the repo and copy the desired skill folder to your agent's skills directory:

```bash
git clone https://github.com/delineas/astro-framework-agents.git
cp -r astro-framework-agents/skills/astro-framework ~/.claude/skills/
cp -r astro-framework-agents/skills/learning-astro ~/.claude/skills/
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| astro-framework | 2,312 | Astro reference for islands architecture, content collections, SSR adapters, view transitions, and integrating React/Vue/Svelte/Solid. |
| learning-astro | 90 | Interactive guided tutorial that walks you through building a personal blog with Astro step by step. |

Every indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Astro is a good fit for content-driven sites because it ships zero JavaScript by default and lets you compose islands from React, Vue, Svelte, or Solid. astro-framework turns that model into a consultable skill: an agent writing Astro code can pull decision frameworks and patterns for hydration directives, server islands, the Content Layer API, SSR adapters, and view transitions instead of guessing. The rules/ directory shows a useful packaging pattern, glob-scoped rule files that load only when matching files are in context, which keeps the skill out of the way until it is relevant. learning-astro is a different kind of artifact: a three-lesson guided tutorial that adapts to the learner's experience level and follows a discover-build-reflect rhythm, a transferable template for onboarding skills. The main limitation is freshness: the repo has not been pushed since April 2026, so the Astro guidance may trail newer framework releases.

## Usage

| You say | What happens |
|---|---|
| Build a new Astro page with islands | astro-framework loads component, hydration, and islands guidance for the task. |
| Configure content collections for my blog | astro-framework applies Content Layer API and content collection rules. |
| Add SSR with a deployment adapter | astro-framework consults the SSR adapter and server islands references. |
| Teach me how to build with Astro | learning-astro starts the guided blog tutorial and adapts to your experience level. |
| Wire view transitions into my site | astro-framework applies view transition patterns. |
| Use React or Svelte components inside Astro | astro-framework applies the integration guidance for React/Vue/Svelte/Solid. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/delineas/astro-framework-agents/main/README.md | head -40
curl -sL https://raw.githubusercontent.com/delineas/astro-framework-agents/main/skills/astro-framework/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/delineas/astro-framework-agents
```

The README, the astro-framework SKILL.md (branch main, under skills/), and the skills.sh source page all resolve; both raw paths and the source page return 200.

## Security

skills.sh verdicts for sampled skills (verified December 8, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| astro-framework | Pass | Pass | Pass |
| learning-astro | Pass | Pass | Pass |

Both sampled skills pass all three scanners (6 Pass cells); 2 of 2 listings were sampled.

## Limitations

- Snapshot data, verified December 8, 2026: 2,402 combined installs across 2 indexed listings; 51 GitHub stars; MIT license; last pushed 2026-04-01. Counts drift over time.
- The repo has not been pushed since 2026-04-01, more than eight months before this snapshot; treat it as dormant rather than actively maintained.
- Only two skills ship here; this is a focused Astro resource, not a broad engineering suite.
- Install volume is concentrated in astro-framework (2,312 of 2,402); learning-astro is much smaller at 90 installs.
- The skill descriptions reference Astro 5+/6+; confirm specific API details against the current Astro docs before relying on them.

## Related

- [Frontend Design - Dark-First UI Aesthetic Skill](/hermes/skills/catalog/frontend-design-setup)
- [Material UI Skills - React Component Library Setup](/hermes/skills/catalog/material-ui-setup)
- [Pro Workflow - Developer Workflow Suite Setup](/hermes/skills/catalog/pro-workflow-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install astro-framework for reference-driven Astro work, and learning-astro when you want the guided tutorial rather than both.
- Consult the references/ directory for deep dives; the SKILL.md is the entry point and the rules/ files load only for matching globs.
- Use the manual copy path when your agent does not support the skills CLI.
- Pair astro-framework with learning-astro to onboard developers who are new to Astro.
- Check the Astro docs for changes after 2026-04-01; this repo has not tracked them since.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
