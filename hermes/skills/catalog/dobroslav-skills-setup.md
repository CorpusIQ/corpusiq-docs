---
title: "Dobroslav Skills - Frontend and Agent Workflow Setup"
description: "dobroslavradosavljevic/skills: 3,731 combined installs across 96 indexed listings, personal agent skills for frontend and agent workflow setup."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dobroslav-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "frontend", "agent workflow", "tanstack", "tailwind"]
---

# Dobroslav Skills - Setup Guide

**Source:** [dobroslavradosavljevic/skills](https://www.skills.sh/dobroslavradosavljevic/skills) via skills.sh - 3,731 combined installs across 96 indexed listings; first seen 2026-12-05 (morning sweep).

**GitHub:** [DobroslavRadosavljevic/skills](https://github.com/DobroslavRadosavljevic/skills), 4 stars, MIT license, branch main, last pushed 2026-12-04, not archived. 126 SKILL.md files under `skills/<name>/` in a 1,035-file tree.

**Category:** Agent Skills - a personal set of frontend and agent workflow skills for development.

**Quality Tier:** 🟡 Yellow - 20 sampled skills: 58 Pass, 2 Warn, 0 Fail. Snyk returned a Warn on research and base-ui.

dobroslavradosavljevic/skills is a personal collection of agent skills the author uses in day-to-day development workflows. The repo ships 126 SKILL.md files under `skills/<name>/` in a 1,035-file tree, with 96 listings indexed on skills.sh. Each skill is a plain Markdown folder with a `SKILL.md` entrypoint plus, where needed, focused `references/` files, scripts, and assets; the README notes the instructions are written to work across agent harnesses instead of depending on one tool.

The collection splits into three clusters. Frontend skills cover Tailwind CSS v4.3, Base UI, Motion for React, and the TanStack family (Table, Store, Start, Router, Form, Query, and more). Workflow skills cover subagent orchestration, planning (ultraplan, create-durable-plan), brainstorming, handoff, and code-quality passes such as unsmell and deduplicate. Tooling skills cover Oxc (oxlint, oxfmt), Vitest, Bun, Drizzle ORM, Zod, and similar libraries.

## Installation

```bash
# List available skills without installing
npx skills add DobroslavRadosavljevic/skills --list

# Install a single skill
npx skills add DobroslavRadosavljevic/skills --skill motion

# Install several skills at once
npx skills add DobroslavRadosavljevic/skills --skill motion --skill ultraplan

# Install every skill in the repo
npx skills add DobroslavRadosavljevic/skills --skill '*'
```

Useful options include `-g, --global` to install globally, `-a, --agent <name>` to target a specific agent such as codex or claude-code, `--copy` to copy files instead of symlinking them, and `-y, --yes` to skip prompts.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| subagents | 63 | Orchestrator/subagent coordination for tasks that split into disjoint work; prefer subagents for harder tasks, broad research, multi-file changes, and separable lanes. |
| effect | 62 | Build, review, debug, plan, or migrate Effect 4.x TypeScript apps, enforcing consistent Effect usage with thin adapters for non-Effect libraries. |
| ultraplan | 60 | Exhaustive planning interrogation that turns vague or complex requests into precise, implementation-ready plans before any code. |
| brainstorm | 59 | Read-only brainstorming for ideas, plans, architecture, and debugging approaches without mutating the codebase until asked. |
| unsmell | 56 | Find and fix maintainability problems across a codebase or scoped area, including TypeScript type-safety issues. |
| motion | 56 | Build, review, debug, or migrate UI animation with Motion for React, scoped to product UI rather than film or video. |
| tailwind | 55 | Build, review, debug, configure, or migrate Tailwind CSS v4.3 projects with current docs, including v3-to-v4 upgrades. |
| elysia | 55 | Build, review, debug, test, secure, or deploy Elysia apps, and plan Elysia 1.4 to Elysia 2 beta migrations. |
| research | 54 | Evidence-first research for external sources and internal codebase investigation before recommending next steps. |
| plain-language | 53 | Always-on ASD-STE100 Simplified Technical English for agent prose plus readable names; applied by default every turn. |
| base-ui | 53 | Build, review, migrate, or debug React interfaces using Base UI unstyled accessible primitives. |
| handoff | 52 | Produce or consume agent-to-agent handoff context so another session can resume work without re-deriving decisions and state. |
| deduplicate | 52 | Collapse duplicated logic, types, schemas, constants, UI, and tests into one source of truth and share it across call sites. |
| bullmq | 52 | Build, review, debug, test, operate, or migrate BullMQ 6.x Node.js/TypeScript job queues, including v5-to-v6 migration. |

The remaining 82 indexed listings range from 5 to 51 installs.

## Why This Matters for Hermes Agents

For a Hermes agent this collection is a deep, plain-Markdown capability layer for two jobs that dominate modern work: building frontends and running multi-agent workflows. Every skill is a SKILL.md with only name and description in frontmatter and longer guidance pushed to references/, so the agent reads a short contract before acting instead of a monolithic document. The frontend cluster, spanning Tailwind CSS v4.3, Base UI, Motion for React, and the TanStack family, gives the agent current, version-pinned API knowledge it can apply directly to code. The workflow cluster, spanning subagents, ultraplan, brainstorm, and handoff, gives the agent a controlled path from vague request to implementation-ready plan to coordinated subagent execution. Tooling skills such as oxlint, oxfmt, vitest, and bun keep the agent aligned with a specific modern TypeScript toolchain. Because the README documents one npx skills command shape for list, single, multi, and install-all cases, activation is cheap to try and easy to verify.

## Usage

| You say | What happens |
|---|---|
| "Split this task across subagents" | subagents identifies disjoint work and coordinates subagent results. |
| "Let's brainstorm this before writing code" | brainstorm explores ideas, plans, and alternatives read-only until you ask to implement. |
| "Turn this vague request into a real plan" | ultraplan asks detailed questions and produces an implementation-ready plan. |
| "Clean up this codebase" | unsmell finds and fixes maintainability and type-safety problems across the scope. |
| "Add animation to this React screen" | motion applies Motion for React patterns with accessibility and performance in mind. |
| "Migrate this project to Tailwind v4" | tailwind walks through v3-to-v4 upgrades with current docs. |

## Verification

```bash
# Confirm a skill landed (skills.sh default agent location)
ls ~/.claude/skills/motion/SKILL.md

# Fetch the raw SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/DobroslavRadosavljevic/skills/main/skills/motion/SKILL.md | head -n 5

# Confirm the README the install commands come from
curl -s https://raw.githubusercontent.com/DobroslavRadosavljevic/skills/main/README.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| subagents | Pass | Pass | Pass |
| effect | Pass | Pass | Pass |
| ultraplan | Pass | Pass | Pass |
| brainstorm | Pass | Pass | Pass |
| unsmell | Pass | Pass | Pass |
| motion | Pass | Pass | Pass |
| tailwind | Pass | Pass | Pass |
| elysia | Pass | Pass | Pass |
| research | Pass | Pass | Warn |
| plain-language | Pass | Pass | Pass |
| base-ui | Pass | Pass | Warn |
| handoff | Pass | Pass | Pass |
| deduplicate | Pass | Pass | Pass |
| bullmq | Pass | Pass | Pass |
| tanstack-table | Pass | Pass | Pass |
| tanstack-store | Pass | Pass | Pass |
| tanstack-start | Pass | Pass | Pass |
| tanstack-router | Pass | Pass | Pass |
| tanstack-form | Pass | Pass | Pass |
| oxfmt | Pass | Pass | Pass |

Of the 60 sampled cells, 58 are Pass, 2 are Warn, and 0 are Fail; no sampled skill carries a Fail.

## Limitations

- Snapshot data, verified 2026-12-05: 3,731 combined installs across 96 indexed listings; 4 GitHub stars; MIT license; last pushed 2026-12-04. Counts drift over time.
- The repo is a personal collection, not an official vendor skill set; individual skills reflect the author's own workflows and preferences.
- Security verdicts cover only 20 of the 96 indexed listings; the remaining 76 listings are not sampled by the table.
- The README is a few lines long and documents only npx skills commands; there is no .claude-plugin/marketplace.json in the tree.
- 82 of the 96 listings carry 51 or fewer installs, so most skills are lightly used relative to the top skills.

## Related

- [Tailwind 4 Docs Skill - Local Docs Snapshot Setup](/hermes/skills/catalog/tailwind-4-docs-skill-setup) - Tailwind reference skills.
- [Frontend Design - Dark-First UI Aesthetic Skill](/hermes/skills/catalog/frontend-design-setup) - a frontend design skill.
- [Design Motion Principles Skill - Motion & Interaction Setup](/hermes/skills/catalog/design-motion-principles-skill-setup) - motion and interaction guidance.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install the whole set with `npx skills add DobroslavRadosavljevic/skills --skill '*'`, then trim to the skills you actually use.
- Load plain-language first; it hard-enforces ASD-STE100 prose every turn, which pairs with the collection's own writing style.
- Pair subagents with ultraplan: plan first, then split the implementation into disjoint lanes.
- Use `-a, --agent` to target codex or claude-code, and `--copy` if you want copied files instead of symlinks.
- Re-check the security pages on skills.sh before production use; only 20 of 96 skills carry sampled verdicts.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
