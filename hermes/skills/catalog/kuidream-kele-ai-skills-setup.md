---
title: "Kuidream Kele AI Skills - Vibe Coding Scaffold Setup"
description: "kuidream/kele-ai-skills: 0.4K combined installs across 2 listings; a vibe-coding scaffold that initializes a project skeleton and code-quality hooks."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kuidream-kele-ai-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "vibe coding", "project scaffolding", "code hooks"]
---

# Kuidream Kele AI Skills - Setup Guide

**Source:** [kuidream/kele-ai-skills](https://www.skills.sh/kuidream/kele-ai-skills) via skills.sh - 0.4K combined installs across 2 indexed listings; first seen Dec 31, 2026 (morning sweep)
**GitHub:** 28 stars, no LICENSE file, `main` branch, last pushed 2026-12-17, one skill per folder under `skills/` (kele with references and scripts, dune-init with a scripts helper), 25 files.
**Category:** Vibe-coding project scaffolding and code-quality hooks for Cursor, Claude Code and Antigravity
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 0 Warn, 2 Fail.

kuidream/kele-ai-skills is a small initialization library for vibe-coding projects, built for Cursor, Claude Code and Antigravity. Two skills ship: kele, which runs when the user types `/kele`, and dune-init, which only runs when named. The suite scaffolds a project skeleton and installs code-quality guardrails, while leaving routine work untouched until asked.

The kele skill makes small edits directly (copy, styles, small defects, renames), routes Plan-mode and larger work through a read-only plan that is not applied until approved, and offers independent passes for reconciling old-project requirements, configuring or upgrading hooks guardrails, and generating a sandbox test prompt for a second agent. The dune-init skill strips redundant comments and standalone explanation strings on initialization and wires the same check to the current agent's end hook plus a git pre-commit hook.

## Installation

One command installs the repository skills plus a curated upstream set:

```bash
npx kele-ai
```

By default this installs kele and dune-init plus upstream skills including grill-with-docs, improve-codebase-architecture, poteto-mode, architect, interrogate, create-verification-skill, maintain-verification-skill and tdd. It does not install gstack or the self-triggering grilling. To install only this repository's two skills:

```bash
npx kele-ai --minimal
```

Add gstack's guard with `npx kele-ai --with-gstack`. Update everything with `npx kele-ai update`. The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add kuidream/kele-ai-skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| kele | 210 | Runs on /kele: direct small edits, a read-only plan for larger work, and independent passes for requirement reconciliation, hooks guardrails and sandbox test prompts. |
| dune-init | 208 | Runs only when named: strips redundant comments and explanation strings on init and wires the same check to the current agent's end hook plus git pre-commit. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

The library treats "do not disturb" as the default: kele stays out of sight until the user types `/kele`, and dune-init runs only when explicitly named. That is the useful discipline for a Hermes agent in a long-running project, where an over-eager scaffolder rewrites files nobody asked it to touch.

The dune-init hook design is equally careful: the same comment check is attached only to the agent currently in use plus git pre-commit, and the end hook asks once about newly-appeared comments rather than re-flagging the same lines every run. For builders, that means a leaner repository (redundant comments and boilerplate stripped at initialization) without a nag loop. The sandbox test prompt generated after a change is meant to be handed to a separate agent, keeping the testing pass independent of the code that wrote it.

## Usage

| You say | What happens |
|---|---|
| "/kele" | Loads kele, runs a health check and proposes a short list before acting. |
| "/kele add tests only" | Loads kele and limits the pass to filling in tests. |
| "/kele <requirement>" in Plan mode | Returns a mechanical, layered plan and changes no files before approval. |
| "configure hooks" | Runs the hooks-guardrail pass independently, with a red-blue drill, without a full initialization. |
| "name dune-init" | Runs the comment-stripping pass and wires the check to the current agent's end hook. |
| "/kele generate a sandbox test prompt" | Emits a prompt to hand to a second agent, without re-running the change. |

## Verification

Confirm the two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/kuidream/kele-ai-skills/main/skills/kele/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/kuidream/kele-ai-skills/main/skills/dune-init/SKILL.md | head -8
```

After installing, confirm the skills are present in the agent's skills directory and read the SKILL.md frontmatter. The skill bodies are written in Chinese, so review them in a translator if the language is a barrier.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| kele | Pass | Pass | Fail |
| dune-init | Pass | Pass | Fail |

Both skills were sampled, with 4 Pass, 0 Warn and 2 Fail across the three scanners. The two Fail cells are Snyk for both kele and dune-init, so re-check the Snyk advisory pages on skills.sh before production use.

## Limitations

- Snapshot data, verified 2026-12-31: 418 combined installs across 2 indexed listings; 28 GitHub stars; no LICENSE file; last pushed 2026-12-17. Counts drift over time.
- There is no LICENSE file in the repository, so treat the code as source-available pending your own review.
- The README and both skill bodies are written in Chinese; the `/kele` workflow and dune-init behavior are documented in Chinese only.
- Installation routes through the custom `npx kele-ai` installer rather than the skills CLI; the README carries no `npx skills add` command.
- The default install pulls in upstream skills beyond this repository's two listings, which the snapshot counts do not cover.

## Related

- [IBL AI Base - Vibe Coding App Skill Suite Setup](/hermes/skills/catalog/iblai-base-setup)
- [Vibe Coding CN - AI Pair Programming Skills Setup](/hermes/skills/catalog/2025emma-vibe-coding-cn-setup)
- [Agent Skills for Vibe Coding CLI - Setup Guide](/hermes/skills/catalog/agent-skills-4-vibe-coding-cli-setup)
- [Absolute Skills - AI Coding Workflow Engine Setup Guide](/hermes/skills/catalog/absolute-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with `npx kele-ai --minimal` to install only kele and dune-init, then add upstream skills later.
- Use `/kele` in Plan mode to get a reviewable plan before any file change.
- Run `npx kele-ai update` to refresh both repository skills into Cursor, Claude Code and Antigravity.
- Name dune-init only after an update so its hooks install into the current project.
- Hand the sandbox test prompt to a separate agent rather than re-running the change yourself.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
