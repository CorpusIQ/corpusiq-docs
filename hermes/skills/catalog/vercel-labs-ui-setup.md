---
title: "Vercel Labs UI SDK - Agent UI Behavior Library"
description: "vercel-labs/ui: 8.1K combined installs. UI behaviors for agents to build and drive interfaces in React, Vue, Svelte, Solid and web components."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vercel-labs-ui-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "ui-sdk", "react", "vue", "web components"]
---

# Vercel Labs UI SDK - Setup Guide

**Source:** [vercel-labs/ui](https://www.skills.sh/vercel-labs/ui) via skills.sh - 8.1K combined installs across 1 indexed listing; first seen 2026-11-29 (Nov 29 morning sweep)

**GitHub:** [vercel-labs/ui](https://github.com/vercel-labs/ui) - 7,953 stars, Apache-2.0 license, branch main, last pushed 2026-11-29; the indexed skill lives at `packages/core/skills/ui-sdk/SKILL.md`, with four helper skills under `.agents/skills/ui-sdk-*/SKILL.md` and per-framework behavior references under `.agents/experts/{react,solid,svelte,vue,web}/`.

**Category:** Development - UI component and behavior library for building agent-driven interfaces

**Quality Tier:** 🟡 Yellow - ui-sdk passes Gen Agent Trust Hub and Socket but carries a Warn cell on Snyk; no Fail cells.

Vercel Labs ships a single indexed agent skill, ui-sdk, inside a large repository of framework behavior references. The repo holds the ui-sdk component library, its five framework adapters (React, Vue, Svelte, Solid and web components), per-framework docs, and per-framework expert references under `.agents/experts/` with decisions, expert and knowledge files for each framework. The skill itself is one SKILL.md at `packages/core/skills/ui-sdk/SKILL.md`.

When the skill runs, the agent reads the docs shipped with the installed package (`docs/llms.txt` plus per-component pages) and the skill's own `references/` files rather than carrying the behavior knowledge inline, so the skill stays thin while the framework references live alongside the library they describe. skills.sh indexes one listing, ui-sdk, at 8,106 installs.

## Installation

UI SDK is in beta. Install core and the adapter for your framework, then give the agent the skill:

```bash
npm install @ui-sdk/react @ui-sdk/core
```

For other frameworks, swap `@ui-sdk/react` for `@ui-sdk/vue`, `@ui-sdk/svelte`, `@ui-sdk/solid` or `@ui-sdk/web`.

```bash
npx skills@latest add vercel-labs/ui --skill ui-sdk
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ui-sdk | 8,106 | Build interfaces with ui-sdk in React, Vue, Svelte, Solid or web components: compose its components, build components or behaviors it does not ship from @ui-sdk/core, make the interface usable by agents via createAgent, agent tools and WebMCP, and test keyboard, focus, ARIA, server rendering and right-to-left. |

All 1 indexed listing clears the 500-install threshold and appears in the table above.

## Why This Matters for Hermes Agents

The notable pattern here is a thin SKILL.md that points at version-matched docs. The skill reads the docs shipped in the installed package rather than a live website, so the guidance always matches the project's exact ui-sdk version. The agent-ready path (createAgent, agent tools and WebMCP) is a worked example of making a rendered interface usable by another agent, which maps directly to building agent-facing surfaces. The composition model (every component built from shared behaviors such as focus, selection and dismissal, rendering no styles of its own) is a reference for structuring a component library an agent can reason about. One skill covers five frameworks because the parts and behaviors are identical across React, Vue, Svelte, Solid and web components, so a Hermes builder can reuse the same approach for a multi-runtime skill. The four helper skills under .agents/skills/ (expert-review, unslop, write-code, write-docs) show a publisher splitting review, writing and code-generation concerns around one library.

## Usage

| You say | What happens |
|---|---|
| "Build a settings page with ui-sdk" | Reads the installed docs/llms.txt and references/build-interface.md, then composes the page from ui-sdk components. |
| "Make this interface usable by an agent" | Follows references/agent-ready.md to wire createAgent, agent tools and WebMCP. |
| "Build a stepper ui-sdk does not ship" | Follows references/create-component.md to build the component from @ui-sdk/core behaviors. |
| "Add keyboard and focus support to my component" | Applies the focus, keyboard and ARIA behavior from @ui-sdk/core and tests it. |
| "Test server rendering and right-to-left" | Runs the skill's testing path to verify SSR and right-to-left behavior. |
| "Install the ui-sdk skill" | Runs npx skills@latest add vercel-labs/ui --skill ui-sdk. |

## Verification

The skill lives at `packages/core/skills/ui-sdk/SKILL.md` on branch main. Fetch it directly to review its frontmatter and instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/vercel-labs/ui/main/packages/core/skills/ui-sdk/SKILL.md
```

The repo also ships four helper skills under `.agents/skills/` (ui-sdk-expert-review, ui-sdk-unslop, ui-sdk-write-code, ui-sdk-write-docs) and per-framework expert references under `.agents/experts/`; those are not separate skills.sh listings, only the single ui-sdk skill is indexed.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ui-sdk | Pass | Pass | Warn |

The single listing carries a Warn on Snyk and passes the other two auditors, so this guide is Yellow.

## Limitations

- Snapshot data, verified 2026-11-29: 8,106 combined installs across 1 indexed listing; 7,953 GitHub stars; Apache-2.0; last pushed 2026-11-29. Counts drift over time.
- skills.sh indexes a single skill, but the repo also ships four helper skills under .agents/skills/ and per-framework expert references under .agents/experts/ that carry no separate listing.
- UI SDK is in beta and subject to Vercel's beta terms; the framework, APIs and behavior may change before general availability.
- The skill is reference-driven: most behavior knowledge lives in the installed package docs (docs/llms.txt and per-component pages) and the skill's references/, not in the SKILL.md itself.
- The repo tree is large (8,533 files), dominated by docs, playground fixtures and tests; only one entry is an indexed skill.

## Related

- [Vercel Agent Skills - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/vercel-agent-skills-setup)
- [shadcn Skill - shadcn/ui Component Workflows Setup](/hermes/skills/catalog/shadcn-ui-setup)
- [Emil Kowalski Skills - Design Engineering Suite Setup](/hermes/skills/catalog/emilkowalski-skills-setup)
- [Uizze UI Skills - Anti-UI-Slop Design Quality Setup](/hermes/skills/catalog/uizze-ui-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the SKILL.md before installing; the curl path above gives the whole skill plus its reference file list.
- Prefer the installed package docs over the online docs; the skill reads node_modules/@ui-sdk/<framework>/docs/llms.txt so guidance matches the project version.
- Do not read the whole docs/ folder or compiled dist/*.js; the skill instructs the agent to read only the pages the task needs.
- Because the four helper skills are not indexed listings, add them explicitly from the repo if you want the review, writing and unslop helpers.
- Pin the beta status: UI SDK is pre-general-availability, so expect API churn between releases.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*