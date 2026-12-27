---
title: "Atelier - Spec-Driven Agent Skills Setup"
description: "martinffx/atelier: 1.6K combined installs across 77 listings; spec-driven workflows, deep thinking and code quality skills for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/martinffx-atelier-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "spec-driven development", "code review", "code quality"]
---

# Atelier - Setup Guide

**Source:** [martinffx/atelier](https://www.skills.sh/martinffx/atelier) via skills.sh - 1.6K combined installs across 77 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 54 stars, MIT license, `main` branch, last pushed 2026-12-23, one skill per folder under `skills/` (SKILL.md plus references and scripts), 134 files.
**Category:** Spec-driven development workflows and code quality (planning, multi-agent review, debugging, commits, pull requests)
**Quality Tier:** 🟠 Orange. 20 of 77 sampled skills, 3 scanners each: 54 Pass, 5 Warn, 1 Fail.

Atelier is a personal development toolkit for AI agents from Martin Richards (MIT). It covers spec-driven development, code quality and deep thinking, giving an agent a disciplined path from an idea to reviewed, verified code without taking control away from the developer. Substantial work gets a durable spec, an implementation plan and tracked execution; bounded work gets a concise inline plan, and the developer approves before implementation begins.

The CLI configures four specialist agents (Sentinel, Oracle, Architect and Keymaker) across Claude Code, OpenCode, Codex, Antigravity CLI or Miso. skills.sh indexes 77 listings; the long tail comes from the companion python-skills and typescript-skills repositories and colon-prefixed alias listings that do not appear in the atelier tree.

## Installation

Initialize the CLI for a harness, then install the skills separately:

```bash
npx @martinffx/atelier@latest init --harness <claude|opencode|codex|antigravity|miso>
npx skills add martinffx/atelier
npx skills update martinffx/atelier
```

For OpenCode, installing the skills first also creates slash commands for every skill marked `user-invocable: true`. If you initialized OpenCode before installing the skills, run `npx @martinffx/atelier@latest update --harness opencode`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| spec-plan | 77 | Write approved implementation plans: an inline conversational plan or a spec-backed plan.json from an approved design.md. |
| code-review | 73 | Multi-agent code review by slice: triage, a reviewer per slice, and a verifier that drops unprovable findings. |
| spec-implement | 71 | Hand settled design tasks to a subagent, keeping design-sensitive work in the main thread. |
| spec-finish | 69 | Validate and finish a development branch before it is considered complete. |
| code-subagents | 69 | Dispatch implementation subagents with shared-tree patch snapshots and one combined review per batch. |
| spec-brainstorm | 65 | Conversational discovery that writes only design.md before planning. |
| code-commit | 61 | Generate and validate conventional commit messages per the conventionalcommits.org spec. |
| code-handoff | 55 | Compact the current conversation into a handoff document for another agent. |
| oracle-domain-modelling | 48 | Maintain the project domain language, CONTEXT.md and lightweight ADRs. |
| oracle-grill-me | 47 | Interview one question at a time until the important decisions are explicit, with recommended answers. |
| code-pull-request | 47 | Create, comment on, merge and respond to pull requests. |
| oracle-debug | 46 | Root-cause-first debugging with bug-pattern and technique references. |
| atelier-orchestrator | 45 | Route each request to the right mode and select the agent per step by the kind of work. |
| atelier-setup | 42 | Initialize the CLI and install the skills for a chosen harness. |
| oracle-codebase-design | 28 | Deep-module vocabulary and principles for module interfaces, seams, test levels and naming. |
| typescript-drizzle-orm | 26 | Type-safe SQL with Drizzle ORM in TypeScript, from the companion typescript-skills repo. |
| spec-loop | 26 | Unattended implementation loop with per-batch review. |

The remaining 60 indexed listings range from 5 to 25 installs.

## Why This Matters for Hermes Agents

Most agent harnesses let a request rush from idea to code with no durable record of decisions. Atelier inserts gates that cost little on small tasks but scale with the work: design.md and plan.json survive the conversation, implementation stays tied to an approved plan, and review requires reachable evidence before findings are accepted. For a Hermes builder, that is a repeatable way to get reviewed, verified output rather than faster guesses.

The multi-agent review skill is the strongest single piece: triage splits the diff into slices, a reviewer per slice hunts reachable failures in parallel, and a verifier drops what cannot be shown, so findings are classified by kind and blocking rather than vibes. The specialist-agent model also keeps cost sane by matching each step to a cheap reconnaissance or high-stakes analysis role instead of paying the strongest model for everything.

## Usage

| You say | What happens |
|---|---|
| "Plan substantial work before I implement it" | Loads spec-brainstorm to write design.md, then spec-plan to produce an approved plan.json. |
| "Review this diff" | Loads code-review, triages the diff and runs a reviewer per slice plus a verifier. |
| "Grill me on this migration plan" | Loads oracle-grill-me and interviews one question at a time until decisions are explicit. |
| "Commit this change" | Loads code-commit and writes a conventional commit message. |
| "Dispatch subagents for these settled tasks" | Loads code-subagents and dispatches parallel implementers with a combined review per batch. |
| "Hand this session off to another agent" | Loads code-handoff and writes a compact handoff document. |
| "Open a pull request and merge it" | Loads code-pull-request to create, comment on and merge the PR. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/martinffx/atelier/main/skills/spec-plan/SKILL.md | head -10
curl -fsSL https://raw.githubusercontent.com/martinffx/atelier/main/skills/code-review/SKILL.md | head -10
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| spec-plan | Pass | Pass | Pass |
| code-review | Pass | Pass | Fail |
| spec-implement | Pass | Pass | Pass |
| spec-finish | Pass | Pass | Warn |
| code-subagents | Pass | Pass | Pass |
| spec-brainstorm | Pass | Pass | Pass |
| code-commit | Pass | Pass | Pass |
| code-handoff | Pass | Pass | Pass |
| oracle-domain-modelling | Pass | Pass | Pass |
| oracle-grill-me | Pass | Pass | Pass |
| code-pull-request | Pass | Pass | Warn |
| oracle-debug | Pass | Pass | Pass |
| atelier-orchestrator | Pass | Pass | Pass |
| atelier-setup | Pass | Pass | Pass |
| oracle-codebase-design | Pass | Pass | Pass |
| typescript-drizzle-orm | Pass | Pass | Pass |
| spec-loop | Pass | Warn | Warn |
| spec-orchestrator | Pass | Pass | Pass |
| code-retro | Pass | Pass | Warn |
| python-architecture | Pass | Pass | Pass |

The sample covers 20 of 77 indexed listings, with 54 Pass, 5 Warn and 1 Fail across the three scanners. The single Fail cell is code-review (Snyk); the five Warn cells are spec-finish, code-pull-request and code-retro (Snyk) and spec-loop (Socket and Snyk). The other 57 listings were not sampled.

## Limitations

- Snapshot data, verified 2026-12-26: 1,636 combined installs across 77 indexed listings; 54 GitHub stars; MIT; last pushed 2026-12-23. Counts drift over time.
- skills.sh indexes 77 listings, far more than the in-tree skills; the Python and TypeScript companion repos (python-skills, typescript-skills) and colon-prefixed alias listings account for the gap.
- typescript-drizzle-orm lives in the companion typescript-skills repo, not the atelier tree.
- Only 20 of 77 listings carry a sampled security verdict above; the rest are unreviewed here.
- Many skills ship no frontmatter description; Use For cells are drawn from the README.
- The model and thinking defaults are starting configurations informed by Artificial Analysis, not measured winners for Atelier's roles.

## Related

- [Swain Skills - Spec-Driven AI Project Governance Setup](/hermes/skills/catalog/cristoslc-swain-setup)
- [Research-Plan-Implement Skills - Agent Workflow Setup](/hermes/skills/catalog/maibornwolff-acf-research-plan-implement-skills-setup)
- [Agent Teams Lite - Spec-Driven Development Skills Setup](/hermes/skills/catalog/gentleman-programming-agent-teams-lite-setup)
- [SDD Starter - Agent-Agnostic Spec-Driven Development Setup](/hermes/skills/catalog/robertodiasduarte-sdd-starter-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `npx @martinffx/atelier@latest --help` to see the full CLI command list before diving in.
- Let atelier-orchestrator pick the mode and agent; do not bypass it for substantial work.
- Approve the plan before implementation starts; the workflow is deliberately hard to rush.
- Keep Sentinel read-only and cheap, and reserve Oracle for requirements synthesis and high-stakes analysis.
- Restart the harness after changing skills so it reloads their definitions.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
