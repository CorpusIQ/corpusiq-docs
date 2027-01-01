---
title: "Marko UI - shadcn Components for Marko 6 Setup"
description: "svallory/marko-ui: 0.7K combined installs across 5 listings; shadcn-style copy-paste UI components for Marko 6 backed by Zag.js state machines."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/svallory-marko-ui-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "marko", "ui components", "zag.js"]
---

# Marko UI - Setup Guide

**Source:** [svallory/marko-ui](https://www.skills.sh/svallory/marko-ui) via skills.sh - 0.7K combined installs across 5 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 5 stars, MIT license, `main` branch, last pushed 2026-12-13, skills under `skills/<name>/SKILL.md` (marko6, marko-ui, marko-run, port-to-marko), 2,866 files.
**Category:** Marko 6 UI components (shadcn-style components backed by Zag.js state machines)
**Quality Tier:** 🟡 Yellow. 5 of 5 sampled skills, 3 scanners each: 14 Pass, 1 Warn, 0 Fail.

Marko UI is shadcn for Marko: 86 accessible, themeable components for Marko 6 in eight complete styles, installable with the marko-ui CLI, with interactive behavior from Zag.js state machines rather than hand-rolled event handlers. Components ship as readable `.marko` source compiled by your bundler, and every component streams server-rendered HTML with the correct ARIA and state attributes before JavaScript resumes, backed by a hydration-invariance test suite.

The repository also carries four agent skills: marko6 for the Marko 6 Tags API language, marko-ui for the component library, marko-run for the Marko Run app framework, and port-to-marko for porting a design system into the registry. A fifth indexed listing, marko-6-language, has no matching folder in the current tree.

## Installation

The marko-ui CLI scaffolds components.json plus a base theme, then adds components:

```bash
bunx marko-ui init
bunx marko-ui init --distribution copy --visual-style vega --base-color neutral
bunx marko-ui add button
bunx marko-ui add dialog select toast
```

The README documents the component CLI, not a skill installer; it carries no plain `npx skills add` line, so `npx skills add svallory/marko-ui` is the skills.sh listing form. Existing shadcn themes drop in unchanged, since marko-ui uses the canonical CSS variable names.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| marko6 | 234 | Write and review Marko 6 (Tags API) `.marko` files, covering syntax, reactivity and hydration issues. |
| marko-ui | 233 | Install, use and debug marko-ui shadcn-style components backed by Zag.js. |
| marko-run | 231 | Build Marko Run apps: routes, handlers, validation, data loading and the CLI. |
| port-to-marko | 3 | Port a UI library or design system to Marko 6 in the marko-ui registry format. |
| marko-6-language | 1 | Indexed listing with no matching folder in the current tree; the marko6 skill covers language syntax. |

No indexed listings fall below the table cutoff; all 5 appear above.

## Why This Matters for Hermes Agents

Marko's streaming model is what makes this suite interesting for agents: components render with the right ARIA and state before JavaScript arrives, then resume instead of re-running in the browser, which means a server-rendered UI works even when the client bundle fails. For a Hermes agent generating Marko, the marko6 skill pins the Tags API and the failure modes that matter (stale values, dead reactivity, hydration and serialization errors), while marko-ui and marko-run keep components and routing in separate, well-scoped skills. The accessibility claims are tested rather than asserted: WAI-ARIA keyboard contracts run as Playwright tests and every demo page passes an axe-core scan. That gives an agent a set of machine-checkable contracts to build against instead of prose guidance.

## Usage

| You say | What happens |
|---|---|
| "Add a dialog and a select to this Marko page" | Loads marko-ui to find and add the components with the CLI. |
| "Why is my Marko component not reactive" | Loads marko6 to diagnose stale values and dead reactivity. |
| "Build a route that loads data" | Loads marko-run for routes, handlers and data loading. |
| "Port this shadcn component to Marko" | Loads port-to-marko to port it into the registry format. |
| "Fix my component that renders but misbehaves" | Loads marko-ui to debug the Zag.js-backed behavior. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/svallory/marko-ui/main/skills/marko-ui/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/svallory/marko-ui/main/skills/marko6/SKILL.md | head -8
```

After installing, confirm the skills directory shows the expected folders and read each SKILL.md for its trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| marko6 | Pass | Pass | Pass |
| marko-ui | Pass | Pass | Warn |
| marko-run | Pass | Pass | Pass |
| port-to-marko | Pass | Pass | Pass |
| marko-6-language | Pass | Pass | Pass |

The sample covers all 5 indexed listings, with 14 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn cell is Snyk on marko-ui; the other four listings are clean on all scanners.

## Limitations

- Snapshot data, verified 2027-01-01: 702 combined installs across 5 indexed listings; 5 GitHub stars; MIT; last pushed 2026-12-13. Counts drift over time.
- The marko-6-language listing has no matching folder in the current tree, so it is not described in the repository's skill files.
- The repository is young (5 stars) and large (2,866 files), so treat it as an early-stage project.
- The README documents the component CLI, not a skill installer, so the skills are installed through the skills.sh listing form rather than a documented command.

## Related

- [shadcn-svelte Skill - Svelte UI Components for Agents](/hermes/skills/catalog/shadcn-svelte-skill-setup)
- [Stately Skills - XState State Machines Suite Setup](/hermes/skills/catalog/statelyai-skills-setup)
- [AI Design Components - Full-Stack Skill Suite Setup](/hermes/skills/catalog/ai-design-components-setup)
- [Anthony Fu Skills - Vue, Vite and TS Tooling Setup](/hermes/skills/catalog/antfu-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use `bunx marko-ui init` non-interactively with explicit flags when scripting setup.
- Pick a style early; each component is re-styled, not re-skinned, across eight styles.
- Keep marko6, marko-ui and marko-run as separate skills so the agent routes syntax, components and routing distinctly.
- Use port-to-marko when contributing a library back to the registry, and check for parity drift against upstream.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
