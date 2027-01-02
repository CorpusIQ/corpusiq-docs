---
title: "TanStack Skills Extracted - Unofficial Agent Guides Setup"
description: "lukasa1993/tanstack-skills-extracted: 2.5K combined installs across 96 listings; unofficial TanStack agent guides for Query, Router, Table and more."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lukasa1993-tanstack-skills-extracted-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "tanstack", "react", "typescript", "data fetching"]
---

# TanStack Skills Extracted - Setup Guide

**Source:** [lukasa1993/tanstack-skills-extracted](https://www.skills.sh/lukasa1993/tanstack-skills-extracted) via skills.sh - 2.5K combined installs across 96 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2027-01-01, one skill per folder under `skills/` (`skills/<skill>/SKILL.md`), 3,599 files.
**Category:** TanStack agent guides (Query, Router, Table, Form, Charts, DB, Store, AI and more)
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 53 Pass, 6 Warn, 1 Fail.

lukasa1993/tanstack-skills-extracted is an unofficial, community-built mirror that turns TanStack documentation into Agent Skills. It is not affiliated with or endorsed by TanStack. The exporter inspects published `@tanstack/*` packages and official docs, converts nested skills to the flat Agent Skills format, groups them by product and task, removes duplicate guidance, validates links, records source provenance, and preserves upstream licenses.

The normal picker exposes 18 product skills in five groups (Framework, Data and state, UI and UX, Performance, Tooling). The remaining indexed listings stay hidden from the picker but remain installable by exact name, which is why skills.sh counts 96 listings against 18 visible products.

## Installation

Run the interactive installer and pick a product, or install one by exact name:

```bash
npx skills add lukasa1993/tanstack-skills-extracted
npx skills add lukasa1993/tanstack-skills-extracted --skill tanstack-query
npx skills add lukasa1993/tanstack-skills-extracted --skill tanstack-table
```

Update existing installations with `npx skills update`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| tanstack-table | 116 | Headless table and data-grid guidance with shared Table Core features and framework-specific adapters. |
| tanstack-form | 114 | Type-safe form guidance for fields, validation, composition, submission, SSR, devtools and adapters. |
| tanstack-charts | 112 | Typed chart grammar for marks, scales, layouts, interaction, accessibility, rendering and adapters. |
| tanstack-query | 111 | Server-state guidance for queries, mutations, caching, optimistic updates, SSR and official adapters. |
| tanstack-router | 109 | Type-safe routing for navigation, URL state, data loading, authentication, SSR and adapters. |
| tanstack-devtools | 109 | Devtools guidance for setup, framework adapters, plugins, event instrumentation and production builds. |
| tanstack-pacer | 108 | Execution-control guidance for debounce, throttle, rate limit, queue, batch and async retry. |
| tanstack-markdown | 108 | Markdown parsing, extensions, rendering, production pipeline and framework-adapter guidance. |
| tanstack-highlight | 108 | Syntax-highlighting guidance for language support, selective loading, Markdown pipelines and themes. |
| tanstack-ai | 108 | Provider-agnostic AI guidance for chat, tools, structured output, persistence, memory and MCP. |
| tanstack-store | 107 | Reactive store guidance for state, atoms, selectors, batching, async state and adapters. |
| tanstack-start | 107 | Full-stack application guidance for TanStack Start, server functions, middleware and deployment. |
| tanstack-intent | 107 | Guidance for discovering, installing, generating, validating and maintaining package-owned Agent Skills. |
| tanstack-hotkeys | 107 | Type-safe keyboard shortcut guidance for registration, sequences, scopes, recording and adapters. |
| tanstack-virtual | 106 | Virtualization guidance for large lists, grids, dynamic measurement, reverse feeds and adapters. |
| tanstack-db | 106 | Reactive collection guidance for live queries, optimistic mutations, persistence and sync engines. |
| tanstack-config | 106 | Library-maintenance guidance for package structure, dependencies, ESLint, Vite, publishing and CI/CD. |
| tanstack-cli | 106 | Project scaffolding and maintenance guidance for app creation, add-ons, ecosystem integration and docs. |

The remaining 78 indexed listings range from 6 to 8 installs.

## Why This Matters for Hermes Agents

TanStack ships a lot of moving parts, and the documentation is spread across per-package sites, release notes and PRs. This mirror flattens that into one installable skill per product, so an agent answers from release-matched guidance instead of its training memory, which drifts fast for fast-moving libraries like Query and Router.

The per-product split matters for routing: a request about server state loads Query, a request about navigation loads Router, and neither pulls in unrelated reference bloat. Each installed guide records its package version and source status, so the agent can tell pinned, verified examples apart from synthesized ones.

Builders who pay for token usage benefit from the flat format too. Topic indexes and short guides let the agent load only the section a task needs rather than a whole product book, and the hidden atomic subskills keep the default picker short.

## Usage

| You say | What happens |
|---|---|
| "Set up TanStack Query in my React app" | Loads tanstack-query and walks through queries, mutations, caching and optimistic updates. |
| "Add type-safe routing to this project" | Loads tanstack-router and wires navigation, URL state and data loading. |
| "Build a virtualized list for 100k rows" | Loads tanstack-virtual and applies dynamic measurement and reverse-feed guidance. |
| "Give me a headless data grid" | Loads tanstack-table and covers Table Core features plus the framework adapter. |
| "Add keyboard shortcuts to my editor" | Loads tanstack-hotkeys and registers scoped, type-safe sequences. |
| "Refresh all my TanStack skills" | Runs npx skills update to pull changed guidance from the mirror. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/lukasa1993/tanstack-skills-extracted/main/skills/tanstack-query/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/lukasa1993/tanstack-skills-extracted/main/skills/tanstack-table/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| tanstack-table | Pass | Pass | Pass |
| tanstack-form | Pass | Pass | Pass |
| tanstack-charts | Pass | Pass | Pass |
| tanstack-query | Pass | Pass | Pass |
| tanstack-router | Pass | Pass | Pass |
| tanstack-devtools | Pass | Pass | Warn |
| tanstack-pacer | Pass | Pass | Pass |
| tanstack-markdown | Pass | Pass | Pass |
| tanstack-highlight | Pass | Pass | Pass |
| tanstack-ai | Pass | Pass | Warn |
| tanstack-store | Pass | Pass | Pass |
| tanstack-start | Pass | Pass | Fail |
| tanstack-intent | Pass | Pass | Warn |
| tanstack-hotkeys | Pass | Pass | Pass |
| tanstack-virtual | Pass | Pass | Pass |
| tanstack-db | Pass | Pass | Warn |
| tanstack-config | Pass | Pass | Warn |
| tanstack-cli | Pass | Pass | Warn |
| tanstack-table-core | Pass | Pass | Pass |
| tanstack-table-devtools | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings, with 53 Pass, 6 Warn and 1 Fail across the three scanners. The single Fail is tanstack-start (Snyk); the six Warn cells are Snyk findings on tanstack-devtools, tanstack-ai, tanstack-intent, tanstack-db, tanstack-config and tanstack-cli. The other 76 listings were not sampled, so check their skills.sh pages before relying on them.

## Limitations

- Snapshot data, verified 2027-01-01: 2,489 combined installs across 96 indexed listings; 1 GitHub star; MIT; last pushed 2027-01-01. Counts drift over time.
- Only 20 of the 96 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The mirror is unofficial and unaffiliated with TanStack; several product skills are synthesized from release-matched documentation rather than shipped upstream.
- The picker shows 18 product skills while skills.sh indexes 96 listings, so the picker and catalog sizes differ by source.
- This is a new mirror (1 star, first push Jan 1, 2027); treat it as early and verify behavior before depending on it.

## Related

- [TanStack Skills - React Server State & Router Suite Setup](/hermes/skills/catalog/tanstack-skills-setup)
- [TanStack Agent Skills - Query and Router Setup](/hermes/skills/catalog/deckardger-tanstack-agent-skills-setup)
- [React Native Community Skills - Upgrade and Strict API Setup](/hermes/skills/catalog/react-native-community-skills-setup)
- [HeroUI Skills - React & React Native UI Component Setup](/hermes/skills/catalog/heroui-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one product at a time with --skill so the agent's skill list stays short and routing stays reliable.
- Prefer the product skills (tanstack-query, tanstack-table); atomic subskills are hidden from the picker and best reached by exact name.
- Run npx skills update after upstream refreshes to pick up changed guidance.
- Check the per-skill source status note in each installed SKILL.md before trusting a synthesized guide over a pinned, tested example.
- Query and Form framework docs can target different adapter majors; read the version note before mixing adapters.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
