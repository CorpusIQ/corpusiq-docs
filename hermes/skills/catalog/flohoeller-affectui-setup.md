---
title: "affectUI - React UI for AI Agents Setup"
description: "flohoeller/affectui: 0.2K combined installs across 1 listing; React UI components for agent trees, tool calls, traces, handoffs and approvals."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/flohoeller-affectui-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "react", "ui components", "agent ui", "shadcn"]
---

# affectUI - Setup Guide

**Source:** [flohoeller/affectui](https://www.skills.sh/flohoeller/affectui) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 2,957 stars, MIT license, `main` branch, last pushed 2026-12-28, skill under `skills/affectui/SKILL.md` plus a React component library in `components/`, `blocks/`, `illustrations/` and `motion/`, 726 files.
**Category:** React UI components for agent interfaces (agent trees, tool calls, traces, handoffs, approvals, charts and screens)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

affectUI is a React component library for AI products, described in the GitHub README as UI for AI agents. It ships components for what agents actually do (agent trees, tool calls, traces with cost per step, handoffs, approvals, context windows, memory) plus inputs, menus, charts, screens, illustrations and motion for the rest of an app. Every item is one .tsx file with its styles inside, so there is no Tailwind, no CSS setup and no animation library to wire up.

It installs through the shadcn CLI or via an MCP server that lets Claude Code, Cursor, Codex or v0 discover and add items. The repository is MIT licensed and counts 2,957 stars; a paid affectUI Pro tier adds 266 more components that are not in this repo.

## Installation

The GitHub README installs per item through the shadcn CLI using each item's registry URL:

```bash
npx shadcn@latest add https://www.affectui.com/r/reaction-bar.json
```

`npx skills add flohoeller/affectui` is the skills.sh listing command; the GitHub README carries none. Register a namespace once in `components.json` to use short names (`npx shadcn@latest add @affectui/reaction-bar`), or copy files directly from `components/`, `illustrations/` or `motion/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| affectui | 184 | Finding and applying React components and screens for AI products, from agent runs and tool calls to AI chat and SaaS data. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Most agent UIs are either static mockups or hand-rolled traces that take days to make legible. affectUI gives builders the live-state components for exactly what a Hermes agent produces: a tree of sub-agents with cost per branch, a tool call in one line, a trace waterfall that shows where time and money went, and approval cards for human-in-the-loop steps.

The components are one file each with styles inside, so they drop into any React 19 project without a CSS pipeline, and the MCP server plus llms.txt let a coding assistant discover and add the right item for the task. For a builder wiring a dashboard, that turns "build an agent trace view" from a project into a component selection.

The permission model stays explicit: the components render state and expose callbacks, while your application enforces who can do what, which keeps the UI layer safe to drop in front of real agent runs.

## Usage

| You say | What happens |
|---|---|
| "Add a tool call card to my agent UI" | Loads affectui and drops in the tool-call-card component. |
| "Show my agent's run as a trace" | Applies the trace waterfall components with cost per step. |
| "Build a human-in-the-loop approval flow" | Uses the approvals and permissions components with callbacks. |
| "Add an agent tree" | Renders the sub-agent tree with status and cost per branch. |
| "Match affectUI to our brand" | Applies the theming and reveal commands for brand colors. |
| "Review my project for affectUI fits" | Runs affectui review to spot where components fit. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/flohoeller/affectui/main/skills/affectui/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| affectui | Pass | Pass | Fail |

The single sampled listing carries Pass from Gen Agent Trust Hub and Socket, and Fail from Snyk. Re-check the Snyk findings on skills.sh before relying on it in production.

## Limitations

- Snapshot data, verified 2026-12-29: 184 combined installs across 1 indexed listing; 2,957 GitHub stars; MIT; last pushed 2026-12-28. Counts drift over time.
- The installs count (184) is tiny relative to 2,957 stars because the primary install path is shadcn and MCP, not the skills CLI.
- The Snyk scanner returned Fail for the single skill; re-check before production use.
- Many showcase components (Agent Tree, Agent Inbox, Trace Waterfall) are affectUI Pro and not in this repository.
- Requires React 19 and, for the shadcn CLI, the @/* import alias.

## Related

- [Vercel Labs UI SDK - Agent UI Behavior Library](/hermes/skills/catalog/vercel-labs-ui-setup)
- [Traceway - OpenTelemetry Observability Setup](/hermes/skills/catalog/tracewayapp-traceway-setup)
- [Langfuse Agent Skills - LLM Observability Setup](/hermes/skills/catalog/langfuse-agent-skills-setup)
- [Oodle Agent Skills - Observability for Agents Setup](/hermes/skills/catalog/oodle-ai-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Register the @affectui namespace once in components.json so every item is a short command.
- Let the MCP server or llms.txt drive discovery so coding assistants pick the right item.
- Copy-paste is fully supported; every component is a single .tsx file with its styles inline.
- Pick the free components first; Pro items like Agent Tree are not in this repo.
- Use affectui review to find where components fit before installing.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
