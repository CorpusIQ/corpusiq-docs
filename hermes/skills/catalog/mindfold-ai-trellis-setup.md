---
title: "Trellis - Agent Harness and Spec-Driven Dev Setup"
description: "mindfold-ai/trellis: 3.6K combined installs across 43 listings; a spec-driven agent harness for planning, task lifecycle, and quality checks."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mindfold-ai-trellis-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "spec-driven development", "agent harness", "task lifecycle"]
---

# Trellis - Setup Guide

**Source:** [mindfold-ai/trellis](https://www.skills.sh/mindfold-ai/trellis) via skills.sh - 3.6K combined installs across 43 indexed listings; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 15,222 stars, AGPL-3.0 license, `main` branch, last pushed 2026-09-29, skills under `.agents/skills/<name>/SKILL.md` mirrored across `.claude/skills/`, `.cursor/skills/`, `.opencode/skills/`, `.omp/skills/` and `.pi/skills/`, 2,569 files.
**Category:** Spec-driven development harness (planning, task lifecycle, quality verification, multi-agent collaboration, session memory)
**Quality Tier:** 🟠 Orange. 20 of 43 sampled skills, 3 scanners each: 57 Pass, 2 Warn, 1 Fail.

mindfold-ai/trellis is a spec-driven agent harness whose skills.sh listing describes it as "the best agent harness". skills.sh indexes 43 listings, and the repository ships the skills across several platform mirrors - Claude Code (`.claude/`), Codex (`.codex/`), Cursor (`.cursor/`), OpenCode (`.opencode/`), OMP (`.omp/`) and Pi (`.pi/`) - alongside a `.trellis/` directory that holds specs, tasks, scripts and a CLI under `packages/`.

The suite spans the full task lifecycle: brainstorming and spec bootstrapping, a before-dev check that injects project conventions, quality verification, finish-work wrap-up, session resume, and cross-session memory through the `trellis mem` CLI. The GitHub README fetch returned a 503 at snapshot time, so the install guidance below follows the skills.sh listing and the repository tree rather than the README.

## Installation

Install every skill with the skills CLI:

```bash
npx skills add mindfold-ai/trellis
```

The repository README carries no install command (the GitHub README fetch returned a 503 at snapshot time), so the command above is the skills.sh listing command. The skills live under `.agents/skills/<name>/SKILL.md` with platform mirrors under `.claude/skills/`, `.cursor/skills/`, `.opencode/skills/`, `.omp/skills/` and `.pi/skills/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| trellis-meta | 414 | Understand and customize the local Trellis architecture: platform hooks, settings, agents, skills, commands, workflows, the channel runtime, and bundled runtime agents. |
| trellis-brainstorm | 178 | Collaborative requirements discovery before implementation: seeds a PRD, asks high-value questions one at a time, and converges on MVP scope. |
| trellis-check | 158 | Comprehensive quality verification: spec compliance, lint, type-check, tests, cross-layer data flow, code reuse, and consistency checks. |
| trellis-finish-work | 156 | Wrap up the session: verify the quality gate passed, remind to commit, archive completed tasks, and record progress to the developer journal. |
| trellis-continue | 154 | Resume work on the current task: loads the workflow Phase Index and figures out which phase or step to pick up next. |
| trellis-before-dev | 147 | Discovers and injects project-specific coding guidelines from .trellis/spec/ before implementation begins. |
| trellis-start | 141 | Initialize a session: reads workflow guides, developer identity, git status, active tasks, and project guidelines from .trellis/, then routes to brainstorm, direct edit, or task workflow. |
| trellis-update-spec | 138 | Captures executable contracts and coding conventions into .trellis/spec/ documents for future sessions. |
| trellis-break-loop | 136 | Deep bug analysis to break the fix-forget-repeat cycle: root cause category, why fixes failed, and prevention mechanisms captured into specs. |
| python-design | 123 | Python design patterns for CLI scripts and utilities: type-first development, deep modules, complexity management, and red flags. |
| first-principles-thinking | 122 | Systematic first-principles thinking for any problem domain: decompose to fundamentals instead of relying on analogies, conventions, or best practices. |
| trellis-session-insight | 120 | Reach into past AI conversation history through the `trellis mem` CLI to recall prior decisions, debugging, and task progress. |
| trellis-spec-bootstrap | 114 | Bootstrap project-specific Trellis coding specs with a platform-neutral single-agent workflow backed by real codebase analysis. |
| contribute | 114 | Contribute to Trellis documentation and marketplace: add spec templates, marketplace skills, docs pages, and submit PRs. |

The remaining 29 indexed listings range from 6 to 110 installs.

## Why This Matters for Hermes Agents

Agent work falls apart when context evaporates between sessions and when requirements drift from what was actually specified. Trellis packages a five-phase discipline - brainstorm, document, plan, execute, track - into small, task-scoped skills a Hermes agent can pick per job, so the spec, not the conversation, becomes the source of truth.

The suite closes the two loops builders care about most. trellis-check verifies spec compliance, lint, type-check and tests before a commit, while trellis-update-spec and trellis-break-loop capture what a debugging session taught so the next one does not repeat it. trellis-session-insight and trellis-mem reach back into past conversation history, which keeps long-running projects from re-deriving decisions.

Because the skills are mirrored across Claude Code, Codex, Cursor, OpenCode, OMP and Pi directories, the same workflow works whether the agent runs in one harness or another. For teams that value traceability, the spec-and-task files live in the repository, not in chat logs.

## Usage

| You say | What happens |
|---|---|
| "Let's plan a new feature" | Loads trellis-brainstorm, seeds a PRD, and asks scoping questions one at a time until MVP scope converges. |
| "Start work on this task" | Loads trellis-start, reads workflow guides and git status, and routes to brainstorm, direct edit, or the task workflow. |
| "Review my code before I commit" | Loads trellis-check and runs spec compliance, lint, type-check, and tests in one pass. |
| "What should I do next on this task?" | Loads trellis-continue, reads the Phase Index, and reports the next phase or step. |
| "We hit this bug before - what did we learn?" | Loads trellis-session-insight and searches past conversation history through `trellis mem`. |
| "Wrap up this session" | Loads trellis-finish-work, verifies the quality gate, archives completed tasks, and records journal progress. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mindfold-ai/trellis/main/.agents/skills/trellis-check/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/mindfold-ai/trellis/main/.agents/skills/trellis-brainstorm/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| trellis-meta | Pass | Pass | Pass |
| trellis-brainstorm | Pass | Pass | Pass |
| trellis-check | Pass | Pass | Pass |
| trellis-finish-work | Pass | Pass | Pass |
| trellis-continue | Pass | Pass | Pass |
| trellis-before-dev | Pass | Pass | Pass |
| trellis-start | Pass | Pass | Pass |
| trellis-update-spec | Pass | Pass | Pass |
| trellis-break-loop | Pass | Pass | Pass |
| python-design | Pass | Pass | Pass |
| first-principles-thinking | Pass | Pass | Warn |
| trellis-session-insight | Fail | Pass | Pass |
| trellis-spec-bootstrap | Pass | Pass | Pass |
| contribute | Pass | Pass | Pass |
| trellis-channel | Pass | Pass | Pass |
| ts-sdk-author | Pass | Pass | Pass |
| create-manifest | Pass | Pass | Warn |
| gitnexus-refactoring | Pass | Pass | Pass |
| gitnexus-guide | Pass | Pass | Pass |
| gitnexus-impact-analysis | Pass | Pass | Pass |

The sample covers 20 of 43 indexed listings, with 57 Pass, 2 Warn and 1 Fail across the three scanners. The single Fail cell is trellis-session-insight (Gen Agent Trust Hub); the two Warn cells are first-principles-thinking and create-manifest (both Snyk). The other 23 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-27: 3,578 combined installs across 43 indexed listings; 15,222 GitHub stars; AGPL-3.0; last pushed 2026-09-29. Counts drift over time.
- Only 20 of the 43 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The GitHub README fetch returned a 503 at snapshot time, so install and usage guidance here follows the skills.sh listing and the repository tree rather than the README.
- This is a full harness monorepo (CLI, specs, tasks, platform adapters) with 2,569 files; the indexed skills are one slice of it.
- AGPL-3.0 applies to the repository; review copyleft obligations before redistributing any part of it.

## Related

- [Atelier - Spec-Driven Agent Skills Setup](/hermes/skills/catalog/martinffx-atelier-setup)
- [Strikethroo Skills - Spec-Driven Development Workflow Setup](/hermes/skills/catalog/e0ipso-strikethroo-setup)
- [GSD Core - Spec-Driven Development Workflow Skills](/hermes/skills/catalog/gsd-core-setup)
- [Agentic SDD Kit - Spec-Driven Development Harness Setup](/hermes/skills/catalog/alejandro-cedeno-10-agentic-sdd-kit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with the skills CLI; the full repository is a harness monorepo, not a small collection.
- Ask for the result, not the skill name: the harness routes by intent across brainstorm, edit, and task workflows.
- Let trellis-update-spec capture what each debugging session teaches so the next one starts faster.
- Run trellis-check before committing so spec compliance, lint, type-check and tests are verified in one pass.
- Use trellis mem (via trellis-session-insight) instead of re-deriving decisions across sessions.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
