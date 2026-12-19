---
title: "Next.js App Architecture Skill - RSC App Setup Guide"
description: "aurorascharff/nextjs-app-architecture-skill: 0.5K combined installs across 2 listings; build and audit Next.js 16+ App Router apps."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aurorascharff-nextjs-app-architecture-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "nextjs", "react server components", "architecture"]
---

# Next.js App Architecture Skill - Setup Guide

**Source:** [aurorascharff/nextjs-app-architecture-skill](https://www.skills.sh/aurorascharff/nextjs-app-architecture-skill) via skills.sh - 0.5K combined installs across 2 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 122 stars, MIT license, `main` branch, last pushed 2026-12-18, one skill at the repo root `SKILL.md` with 10 `references/` files and a `metadata.json` (14 files).
**Category:** Next.js and React Server Components architecture
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 0 Warn, 1 Fail.

This skill encodes Aurora Scharff's preferred architecture for Next.js 16+ App Router apps, drawn from the Next Beats music player and the Component Architecture for React Server Components post. It is used to build a new app, add or refactor a feature with the architecture, or audit existing routes against it.

The core rule is that pages describe the loading experience rather than act as route loaders: pages and layouts are synchronous composition surfaces, feature components own their server reads and receive IDs or parsed values rather than raw route props, and Suspense boundaries live at the page level with skeletons co-located next to their components.

## Installation

```bash
npx skills add aurorascharff/nextjs-app-architecture-skill
```

The overview `SKILL.md` is always loaded; the references split into a core zone (feature folders, queries and actions, components, pages and Suspense, testing, an example) and an opt-in instant-apps zone (instant navigation, cache components, single-page applications, UX patterns).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| nextjs-app-architecture | 540 | Build new Next.js 16+ App Router apps, refactor features, or audit routes against an RSC architecture. |
| friction-log | 4 | Indexed listing with no counterpart directory in the current tree; not described in the README or metadata. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Next.js is the most common framework an agent is asked to build in, and the App Router rewards a specific mental model that most agents get wrong. This skill pins the model: pages compose, features fetch, and loading state is designed by Suspense placement rather than scattered spinners.

The invariants are concrete and checkable. Queries live in `<domain>-queries.ts` with `import 'server-only'`, actions in `<domain>-actions.ts`, and client boundaries are leaf nodes. An agent can follow the eleven invariants as a checklist, which is far more reliable than re-deriving them per task.

The audit mode is the practical payoff: it reports each deviation with its location and a suggested correction, which makes it a review tool as much as a build tool.

## Usage

| You say | What happens |
|---|---|
| "Scaffold a new App Router app" | Starts from `create-next-app` and applies the architecture invariants throughout. |
| "Add a feature that fetches its own data" | Places server reads in a feature folder with co-located queries and actions. |
| "Audit these routes against the architecture" | Checks each route and feature, reporting deviations with locations and fixes. |
| "Fix a loading waterfall" | Loads the queries-actions reference for dedup, server actions and cache invalidation. |
| "Make this app feel instant" | Loads the opt-in instant-navigation and cache-components references. |
| "Write end-to-end tests for the loading sequence" | Loads the testing reference for the loading order and hidden routes. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/aurorascharff/nextjs-app-architecture-skill/main/SKILL.md | head -5
curl -fsSL https://raw.githubusercontent.com/aurorascharff/nextjs-app-architecture-skill/main/metadata.json | head -5
```

After installing, confirm the skill is present in the agent skills directory, then run an audit on a route to see the deviation report before committing to a full refactor.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| nextjs-app-architecture | Pass | Pass | Pass |
| friction-log | Pass | Pass | Fail |

Both listings are sampled: 5 Pass, 0 Warn and 1 Fail. The main skill clears all three scanners; the friction-log listing carries a Snyk Fail. The skill is documentation plus references with no runtime dependencies, so the scanner risk is low.

## Limitations

- Snapshot data, verified 2026-12-18: 544 combined installs across 2 indexed listings; 122 GitHub stars; MIT license; last pushed 2026-12-18. Counts drift over time.
- The friction-log listing carries 4 installs but has no counterpart directory in the current tree, and neither the README nor metadata.json describes it.
- The skill encodes one author's preferred conventions; it is opinionated by design and not a vendor-neutral style guide.
- The architecture targets Next.js 16+, so older App Router apps may not match every invariant.
- The references link out to published Next.js docs, which can drift from the bundled docs of a specific installed version.

## Related

- [Purrfold Scaffold - Frontend App Generation Skills](/hermes/skills/catalog/c3sc0-scaffold-setup)
- [Confluent Agent Skills - Kafka and Flink Skill Suite](/hermes/skills/catalog/confluent-agent-skills-setup)
- [OpenSearch Agent Skills - Search and Observability](/hermes/skills/catalog/opensearch-project-opensearch-agent-skills-setup)
- [UI/UX Agent Skill System - Vendor-Neutral Skill Suite Setup](/hermes/skills/catalog/ui-ux-agent-skill-system-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the project's `AGENTS.md` and the installed `next` version before choosing an API or config flag; the skill's rules change with the version.
- Run an audit before a refactor; the report gives you the exact deviations and fixes to work from.
- Load only the reference zone the task needs (core versus instant-apps) so the agent reads the minimal detail.
- Use Next Beats as the reference implementation when a rule is ambiguous; the skill points at its source files.
- Confirm the skill's `friction-log` listing still has no tree counterpart before citing it, since it may be re-added.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
