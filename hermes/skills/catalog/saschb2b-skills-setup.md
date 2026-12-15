---
title: "Sascha Skills - React, Design and Quality Checklists Setup"
description: "saschb2b/skills: 1.4K combined installs across 27 listings; checklist skills for React, code quality, UX, game design and MCP work."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/saschb2b-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "react", "code quality", "checklists"]
---

# Sascha Skills - Setup Guide

**Source:** [saschb2b/skills](https://www.skills.sh/saschb2b/skills) via skills.sh - 1.4K combined installs across 27 indexed listings; first seen Dec 15, 2026 (morning sweep)
**GitHub:** 23 stars, MIT license, `main` branch, last pushed 2026-12-14, skills under `skills/engineering/` and `skills/productivity/` with signed CARD.md trust cards
**Category:** Engineering and quality checklists distilled from blog posts
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 55 Pass, 4 Warn, 1 Fail.

`saschb2b/skills` packages expert engineering practice as checklists a coding agent can run end to end, distilled from posts on saschb2b.com/blog. The 27 indexed listings span React and TypeScript maintainability, code and test quality, UX, game design, MCP server building, and portable agent knowledge via OKF and ODSF bundles.

The top indexed skill, react-stinky, carries 519 installs and detects React and TypeScript maintainability smells across a whole component or module. react-compiler follows at 176 installs for writing React as if the compiler is enabled, then game-design at 116. Most skills turn one blog post into a step-through checklist, while godot, android-compose and javascript-ecosystem are living reference snapshots that re-verify as they age.

## Installation

The README installs all skills at once or one at a time through the skills.sh CLI:

```bash
npx skills@latest add saschb2b/skills
```

Individual skills install by slug:

```bash
npx skills@latest add saschb2b/skills --skill react-stinky
npx skills@latest add saschb2b/skills --skill mcp-server
```

Browse the rendered docs at saschb2b.com/skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| react-stinky | 519 | Detect React and TypeScript maintainability smells across component, hook and module, with a fix and source link per smell. |
| react-compiler | 176 | Write and review React as if the React Compiler is enabled, skipping manual memoization by default. |
| game-design | 116 | Analyze, design, critique and rework game mechanics, systems and interface against a cross-game pattern catalog. |
| no-slop | 95 | Write and revise human-facing prose in a plain register, stripping the tells that mark text as AI-generated. |
| okf | 92 | Create, inspect, author, audit and maintain portable Open Knowledge Format (OKF) bundles for agents. |
| autopilot | 46 | Work autonomously on a project, picking and shipping one high-value low-risk improvement per loop. |
| visual-consistency | 42 | Detect and fix visual and layout consistency defects in rendered UI, from card heights to focus rings. |
| theme-colors | 41 | Audit and refactor UI code so every color comes from the theme instead of hex or rgba literals. |
| odsf | 28 | Author and validate a design system for AI agents as an Open Design System Format (ODSF) bundle. |
| javascript-ecosystem | 28 | Default to current stable JS and TS framework versions and paradigms instead of stale LLM-training defaults. |
| godot | 24 | Develop in Godot against the current stable release, with version-tagged pitfalls. |
| ask-ux | 22 | Force UX questioning before any UI work, refactor or redesign. |
| android-compose | 21 | Build Android apps Compose-first with Material 3 Expressive as the design direction. |
| comment-stinky | 20 | Detect code-comment smells in any language and gate the comment before it lands. |
| test-stinky | 18 | Detect test-suite quality smells and propose fixes, countering coverage-chasing agents. |
| codegen-api | 18 | Set up typesafe API code generation preferring framework-agnostic options over generated hooks. |
| tauri-stinky | 15 | Detect Rust and Tauri maintainability smells across the backend crate and IPC boundary. |
| mcp-server | 15 | Build, extend and maintain an MCP server across its lifecycle against the current spec. |
| breadcrumbs | 15 | Heal codebase understanding gaps exposed during implementation with the smallest durable repair. |
| audit-actions | 15 | Audit GitHub Actions workflows for unsafe pull_request_target usage and supply chain risk. |

The remaining 7 indexed listings range from 3 to 14 installs.

## Why This Matters for Hermes Agents

This suite is a collection of checklists that stop an agent from shipping the default. The -stinky family (react, comment, test, tauri) audits for maintainability smells and proposes a fix with a source link, which turns a vague "clean this up" into a structured review pass.

react-compiler, codegen-api, javascript-ecosystem and theme-colors attack a common failure mode: LLMs trained on pre-2024 corpora reach for manual memoization, generated hooks, stale framework versions and inlined hex colors. Each skill is a counterweight that nudges output toward current practice.

For builders, the okf and odsf skills are the interesting infrastructure play: they package agent knowledge and design systems as portable, validator-checked bundles that travel between tools instead of staying locked in one vendor's catalog.

## Usage

| You say | What happens |
|---|---|
| "Review this React component for smells" | react-stinky walks the maintainability pillars and rates each finding with a fix. |
| "Write this component for the React Compiler" | react-compiler skips manual memoization and audits for stale useMemo and useCallback. |
| "Audit my GitHub Actions workflows" | audit-actions greps for pull_request_target misuse and walks the severity checklist. |
| "Make this copy sound less like AI" | no-slop restructures and rewrites the prose in a plain professional register. |
| "Package my design system for an agent" | odsf authors an ODSF bundle with tokens and runnable examples. |
| "Work on this repo without me" | autopilot picks, ships and commits one high-value low-risk improvement per loop. |

## Verification

Probe the skills before installing. The react-stinky and no-slop skills and the README return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/saschb2b/skills/main/skills/engineering/react-stinky/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/saschb2b/skills/main/skills/productivity/no-slop/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/saschb2b/skills/main/README.md | head -20
```

Skills live under `skills/engineering/<name>/SKILL.md` and `skills/productivity/<name>/SKILL.md`, each with a signed CARD.md trust card and a permissions.yaml. Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| react-stinky | Pass | Pass | Pass |
| react-compiler | Pass | Pass | Warn |
| game-design | Pass | Pass | Warn |
| no-slop | Pass | Pass | Fail |
| okf | Pass | Pass | Pass |
| autopilot | Pass | Warn | Pass |
| visual-consistency | Pass | Pass | Pass |
| theme-colors | Pass | Pass | Pass |
| odsf | Pass | Pass | Pass |
| javascript-ecosystem | Pass | Pass | Warn |
| godot | Pass | Pass | Pass |
| ask-ux | Pass | Pass | Pass |
| android-compose | Pass | Pass | Pass |
| comment-stinky | Pass | Pass | Pass |
| test-stinky | Pass | Pass | Pass |
| codegen-api | Pass | Pass | Pass |
| tauri-stinky | Pass | Pass | Pass |
| mcp-server | Pass | Pass | Pass |
| breadcrumbs | Pass | Pass | Pass |
| audit-actions | Pass | Pass | Pass |

The sample covers 20 of 27 indexed listings. no-slop is the notable flag with a Snyk Fail, and react-compiler, game-design and javascript-ecosystem carry Snyk Warn verdicts plus a Socket Warn on autopilot, so review those before production use.

## Limitations

- Snapshot data, verified 2026-12-15: 1,429 combined installs across 27 indexed listings; 23 GitHub stars; MIT license; last pushed 2026-12-14. Counts drift over time.
- The 20-row security sample leaves 7 indexed listings unscanned (to-story, fable-mode, storybook-pentest, trust-card, reverse-engineering, proof, scaffold-mcp).
- The dated reference snapshots (godot, android-compose, javascript-ecosystem) age and must be re-verified against official docs.
- Skills are personal checklists distilled from blog posts, so they encode one author's opinions and defaults.
- Editing a skill's content requires regenerating and re-signing its CARD.md, or `pnpm cards:check` fails in CI.

## Related

- [React Doctor - React Codebase Diagnostics Setup](/hermes/skills/catalog/react-doctor-setup)
- [Checklist Design Skills - UI Review Checklists Setup](/hermes/skills/catalog/checklist-design-skills-setup)
- [Mobile Taste Skills - Anti-Slop React Native Design](/hermes/skills/catalog/mobile-taste-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one at a time with --skill rather than the whole 27-skill suite; most tasks touch only one or two.
- Run audit-actions on every repo once, and again after each supply chain headline.
- Pair react-stinky with react-compiler and theme-colors; each defers to the others rather than overlapping.
- The dated snapshots (godot, android-compose, javascript-ecosystem) check the project's installed version first, so mention your versions.
- Regenerate and re-sign a skill's CARD.md after any edit, or the CI cards check will fail.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
