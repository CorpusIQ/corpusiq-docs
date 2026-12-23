---
title: "Cursor Plugins - Official Plugin Collection Setup"
description: "poteto/plugins: 12.0K combined installs across 66 listings; official Cursor plugins for developer tools, code review, CI, and agent workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/poteto-plugins-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "cursor", "code review", "agent workflows"]
---

# Cursor Plugins - Setup Guide

**Source:** [poteto/plugins](https://www.skills.sh/poteto/plugins) via skills.sh - 12.0K combined installs across 66 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 705 stars, no top-level LICENSE file (each plugin directory ships its own MIT LICENSE and the README states MIT), `main` branch, last pushed 2026-10-27, multi-plugin marketplace layout with per-plugin `.cursor-plugin/plugin.json` and `skills/<name>/SKILL.md`, 285 files.
**Category:** Cursor plugins / developer tools (code review, CI, PR workflows, agent orchestration)
**Quality Tier:** 🟠 Orange. 20 of 66 sampled skills, 3 scanners each: 56 Pass, 2 Warn, 2 Fail.

poteto/plugins is the official Cursor plugins repository: a multi-plugin marketplace where each plugin is a standalone directory at the repository root with its own `.cursor-plugin/plugin.json` manifest. It publishes tools the Cursor team and community use, including the pstack agent-workflow suite by Lauren Tan, cursor-team-kit (internal Cursor team workflows), thermos, orchestrate, create-plugin, pr-review-canvas, docs-canvas and cursor-sdk.

The top listings are the pstack skills that encode poteto's agent style and engineering principles: unslop, how, why, architect, arena and a large principle-* family. They push an agent toward deliberate subagents, verified work, concise responses and simple code, with the CI, code-review and PR workflow skills from cursor-team-kit sitting just below them.

## Installation

These are Cursor plugins distributed through the Cursor plugin marketplace, so the README carries no install command of its own; each plugin directory documents its setup separately. The skills.sh listing command is:

```bash
npx skills add poteto/plugins
```

To use them as intended, add the repository in Cursor's plugin marketplace and install the individual plugin you want (pstack, cursor-team-kit, thermos, orchestrate and so on). Each plugin directory carries its own README and LICENSE.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| unslop | 517 | Cut AI tells from any writing; the repo marks it must-always-apply. |
| poteto-mode | 248 | poteto's agent style: concise detailed responses, deliberate subagents, unslopped prose, simple code, verified work. |
| how | 243 | Explain subsystem architecture, runtime flow and ownership for code walkthroughs and layering questions; can critique architecture. |
| typescript-best-practices | 239 | TypeScript best practices for reading or editing any .ts or .tsx file. |
| why | 238 | Discover design rationale and tradeoffs by querying source control, issues, docs, chat and observability in parallel, returning a cited read. |
| principle-prove-it-works | 235 | Verify against the real artifact (run the feature, read the value, inspect the diff) before declaring done. |
| principle-type-system-discipline | 233 | Make illegal states unrepresentable, brand semantic primitives, parse external data at boundaries, exhaust variants. |
| architect | 232 | Sketch types, signatures and module structure before code, then stay in the loop while implementation fills in. |
| principle-laziness-protocol | 225 | Bias toward deletion and the smallest change when refactoring or tempted to add abstractions. |
| arena | 225 | Spawn N parallel candidates at the same task, pick a base, and graft the strongest parts of the losers into it. |
| principle-subtract-before-you-add | 223 | Remove dead weight and redundant validators first, then build on the simpler base. |
| interrogate | 221 | Run multiple LLM reviewers that challenge changes from independent angles for adversarial or multi-model review. |
| principle-boundary-discipline | 221 | Concentrate guards at system boundaries (CLI, config, network, external APIs); trust internal types. |
| principle-redesign-from-first-principles | 219 | Redesign as if a new requirement had been foundational from day one instead of bolting it on. |
| principle-fix-root-causes | 217 | Trace each symptom to its root cause and fix it there; reproduce first, resist nil-check guards. |
| principle-minimize-reader-load | 217 | Count layers between question and answer and shrink mutable scope when shaping hard-to-trace code. |

The remaining 50 indexed listings range from 122 to 216 installs.

## Why This Matters for Hermes Agents

The pstack principle-* family is a ready-made engineering standard: each skill is one crisp rule about types, boundaries, laziness or verification, so an agent can load the few that apply instead of carrying a large style guide in context. The style skills (unslop, poteto-mode, how, why) shape how an agent reasons and writes, not just what it produces, which is exactly the layer most generic tooling leaves untouched.

The cursor-team-kit skills cover the parts of shipping code that slow agents down most: fixing CI, reviewing PRs, resolving merge conflicts and running smoke tests. Because every skill is a standalone directory under a plugin, a Hermes agent can pull a single workflow without inheriting the whole marketplace.

## Usage

| You say | What happens |
|---|---|
| "Rewrite this without the AI tells" | Loads unslop and strips filler, hedging and padding from the text. |
| "Architect this module before I code it" | Sketches types, signatures and structure, then stays in the loop through implementation. |
| "How does this subsystem work?" | Explains architecture, runtime flow and ownership, and can critique the design. |
| "Why did we pick this design?" | Queries source control, issues, docs and observability and returns a cited rationale. |
| "Adversarially review this change" | Runs multiple reviewers that challenge the change from independent angles. |
| "Prove this works" | Verifies against the real artifact rather than a proxy or self-report. |
| "Throw it in the arena" | Spawns parallel candidates and grafts the strongest parts into a chosen base. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/poteto/plugins/main/pstack/skills/unslop/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/poteto/plugins/main/pstack/skills/architect/SKILL.md | head -12
```

After installing, confirm the plugin directory you want exists at the repository root and read its `skills/<name>/SKILL.md` frontmatter `description` to confirm the trigger scenario.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| unslop | Pass | Pass | Pass |
| poteto-mode | Pass | Pass | Fail |
| how | Pass | Pass | Pass |
| typescript-best-practices | Pass | Pass | Pass |
| why | Pass | Warn | Warn |
| principle-prove-it-works | Pass | Pass | Pass |
| principle-type-system-discipline | Pass | Pass | Pass |
| architect | Pass | Pass | Pass |
| principle-laziness-protocol | Pass | Pass | Pass |
| arena | Pass | Pass | Pass |
| principle-subtract-before-you-add | Pass | Pass | Pass |
| interrogate | Pass | Pass | Fail |
| principle-boundary-discipline | Pass | Pass | Pass |
| principle-redesign-from-first-principles | Pass | Pass | Pass |
| principle-fix-root-causes | Pass | Pass | Pass |
| principle-minimize-reader-load | Pass | Pass | Pass |
| principle-make-operations-idempotent | Pass | Pass | Pass |
| principle-foundational-thinking | Pass | Pass | Pass |
| figure-it-out | Pass | Pass | Pass |
| principle-separate-before-serializing-shared-state | Pass | Pass | Pass |

The sample covers 20 of 66 indexed listings. Two listings carry a Snyk Fail (poteto-mode and interrogate) and one carries two Warns (why); everything else passes. These are prompt-and-workflow skills with no installable dependencies, so the flagged risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-22: 12,000 combined installs across 66 indexed listings; 705 GitHub stars; no top-level LICENSE file (per-plugin MIT LICENSEs); last pushed 2026-10-27. Counts drift over time.
- GitHub reports no repository license even though the README states MIT and every plugin directory carries its own LICENSE; treat the repo root as unlicensed unless you install a specific plugin.
- The collection targets Cursor's plugin format (`.cursor-plugin/plugin.json`, rules, agents, hooks); several skills describe Cursor subagents and hooks, which a Hermes agent can read as guidance but should not treat as native integration hooks.
- Skills are spread across per-plugin directories, so a single `npx skills add` of the whole repo pulls a marketplace rather than one cohesive skill set.

## Related

- [SonarQube Agent Plugins - Code Quality Skills Setup](/hermes/skills/catalog/sonarsource-sonarqube-agent-plugins-setup)
- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [Claude Night Market - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/athola-claude-night-market-setup)
- [Hash OpenSpec Schema - tempa-spec Workflow Setup](/hermes/skills/catalog/hash-id-openspec-schema-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install a single plugin at a time instead of the whole repo; each plugin is self-contained with its own README and LICENSE.
- Start with unslop and poteto-mode for writing style, then add principle-* skills only for the engineering rules your current task needs.
- Let architect and arena own the shape of non-trivial work before you commit to an implementation.
- For PR work, reach for cursor-team-kit skills like make-pr-easy-to-review and pr-review-canvas rather than hand-rolling review loops.
- Read each SKILL.md frontmatter `description` before relying on a skill, since the trigger wording is what loads it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
