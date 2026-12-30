---
title: "Lucian UX/UI Skills - Interactive UI Elements Setup"
description: "seokwoooo/lucian-uxui: 2.0K combined installs across 1 listing; build sites and components from the dependency-free Lucian UX/UI library."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/seokwoooo-lucian-uxui-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "ui components", "lucian uxui", "frontend"]
---

# Lucian UX/UI Skills - Setup Guide

**Source:** [seokwoooo/lucian-uxui](https://www.skills.sh/seokwoooo/lucian-uxui) via skills.sh - 2.0K combined installs across 1 indexed listing; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 91 stars, MIT license, `main` branch, last pushed 2026-11-23, one skill at `skills/lucian-uxui/SKILL.md` with a references porting guide and a dependency-free `scripts/lucian-uxui.mjs` CLI, 9 files.
**Category:** Frontend UI building (dependency-free interactive UI elements for sites, pages and components)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

seokwoooo/lucian-uxui is a single agent skill that builds sites, pages and components from the Lucian UX/UI Prompt library (lucianlabs.dev/uxui-prompt), a growing collection of polished, dependency-free interactive UI elements. It works inside Claude Code, Codex, Cursor and other agents that support the Agent Skills format.

The skill searches the library, fetches only the chosen elements and ports them into the project's framework and theme. Elements come in English and Korean, with light and dark themes, pointer, touch and keyboard support, and reduced motion. The library holds 480 elements today and keeps growing, with new elements reaching the skill without a skill update.

## Installation

```bash
npx skills add Seokwoooo/lucian-uxui
```

As a Claude Code plugin, run `/plugin marketplace add Seokwoooo/lucian-uxui` then `/plugin install lucian-uxui@lucian-uxui`. For a manual install, copy `skills/lucian-uxui` into `~/.claude/skills/` for Claude Code or `~/.agents/skills/` for Codex, or into `.claude/skills/` / `.agents/skills/` for a single project. Requirements: Node.js 18 or later and network access to lucianlabs.dev, with a fallback to raw.githubusercontent.com.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| lucian-uxui | 2,027 | Build sites, pages and components from the Lucian UX/UI library: buttons, toggles, inputs, menus, tabs, cards, sign-in forms, toasts, loaders, charts and app-level tools like editors, dashboards and kanban boards, plus website sections and motion such as heroes, pricing and scroll animations. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Building polished, interactive UI by hand is slow and error-prone: accessibility, keyboard and touch handling, reduced motion, and light/dark theming all need to be right before a component is production-ready. This skill lets a Hermes agent pull exact, dependency-free elements from a maintained library instead of re-deriving them per project, then port them into the project's framework and theme.

Because every element is plain HTML, CSS and JS with a one-line license comment, the port maps cleanly onto React/Next, Vue, Svelte, Astro or plain HTML, and the `--ux-*` color tokens map onto the host theme. The CLI caches the catalog and elements by content hash, so repeat runs download almost nothing and keep working offline.

For builders, the important property is scope control: the skill covers only the interactive parts while the agent owns page layout and backend work, and the CLI never sends project details to the library, only a versioned user agent. That keeps an otherwise heavy UI task light, local and reviewable.

## Usage

| You say | What happens |
|---|---|
| "Build a landing page for my coffee subscription with lucian-uxui" | The agent reads the project, splits the page into UI parts, searches the library for each, and ports the chosen elements into the framework and theme. |
| "Add a sign-in screen with lucian-uxui, keep my auth handlers" | The agent fetches the sign-in and sign-up elements and ports them around the existing handlers. |
| "Use element #056 for the pricing section" | The agent fetches that specific element by number and adds it to the pricing section. |
| "Build a sign-in screen in Korean" | The agent uses the Korean element copy, matching the language of the site. |
| "List the button categories" | The CLI lists categories so the agent can browse before picking an element. |
| "/lucian-uxui build a pricing table" | Direct invocation loads the skill and starts the port flow. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/seokwoooo/lucian-uxui/main/skills/lucian-uxui/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| lucian-uxui | Pass | Pass | Warn |

The single sampled skill carries 2 Pass and 1 Warn across the three scanners, with the Warn landing in Snyk. Re-check the skills.sh security page before relying on it in production.

## Limitations

- Snapshot data, verified 2026-12-29: 2,027 combined installs across 1 indexed listing; 91 GitHub stars; MIT; last pushed 2026-11-23. Counts drift over time.
- The skill needs Node.js 18 or later, or it falls back to curl for element downloads.
- The CLI downloads data files from lucianlabs.dev; the element library is not vendored into the repository.
- The install command uses the capital-S `Seokwoooo` casing while the skills.sh source and URL use lowercase `seokwoooo`.

## Related

- [affectUI - React UI for AI Agents Setup](/hermes/skills/catalog/flohoeller-affectui-setup)
- [Claude Code UI UX Skill - AI Design Intelligence Setup](/hermes/skills/catalog/nicohodt-claude-code-ui-ux-skill-setup)
- [beUI Skills - Animated Component Library Setup](/hermes/skills/catalog/starc007-ui-components-setup)
- [Dimensional Drawing - Apple-Style Component Drawing Setup](/hermes/skills/catalog/enesozturk-dimensional-drawing-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Name the skill in the request ("use lucian-uxui") so the agent routes to it instead of inventing UI.
- Approve the element report with its live demo links before the agent writes layout around them.
- Keep the one-line license comment on every ported element; the MIT license requires it.
- Let the CLI's 6-hour catalog cache and content-hash caching keep repeat runs fast and offline-friendly.
- Ask for Korean copy explicitly when you want it; English is the default.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
