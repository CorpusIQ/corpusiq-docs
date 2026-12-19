---
title: "Strikethroo Skills - Spec-Driven Development Workflow Setup"
description: "e0ipso/strikethroo: 2.2K combined installs across 7 listings; spec-driven task management that turns requests into validated plans and atomic tasks."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/e0ipso-strikethroo-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "spec-driven development", "task management", "planning"]
---

# Strikethroo Skills - Setup Guide

**Source:** [e0ipso/strikethroo](https://www.skills.sh/e0ipso/strikethroo) via skills.sh - 2.2K combined installs across 7 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 61 stars, MIT license, `main` branch, last pushed 2026-12-10, seven skills at `skills/st-*/SKILL.md` with a TypeScript CLI, web viewer and test suite (651 files).
**Category:** Spec-driven development / task management for AI agents
**Quality Tier:** 🟡 Yellow. 7 of 7 sampled skills, 3 scanners each: 17 Pass, 4 Warn, 0 Fail.

Strikethroo is a spec-driven development workflow for AI coding assistants. It assumes the agent is an unreliable narrator of its own work, so you review the plan before any code exists instead of the diff after. A work order becomes a plan, the plan is reviewed and approved, and execution decomposes it into atomic tasks with a dependency-mapped blueprint.

The suite is harness-agnostic: one SKILL.md per stage on any harness that supports the Agent Skills format, with no API keys. A bundled CLI initializes a workspace, and plain-Markdown hooks and templates let each codebase inject its own conventions. An optional code review gate runs once in a clean session and reports findings without fixing anything.

## Installation

Bootstrap the shared workspace, then install the workflow skills:

```bash
npx strikethroo init --harnesses claude
npx skills add e0ipso/strikethroo
```

On re-init the `--harnesses` flag is optional; the CLI reuses the saved selection. Refresh the workspace and update installed skills in one step:

```bash
npx strikethroo@latest update
```

Requires Node.js 22+ and an assistant that supports the Agent Skills format. Start a fresh agent session after updating.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| st-generate-tasks | 328 | Decomposing an existing plan into atomic tasks with a dependency-mapped blueprint. |
| st-refine-plan | 327 | Reviewing, pressure-testing and improving an existing plan by ID before execution. |
| st-execute-task | 327 | Running one specific task ID within a plan, not a whole blueprint. |
| st-create-plan | 327 | Drafting, scoping and writing up a new plan from a work order. |
| st-full-workflow | 326 | Running the end-to-end plan-to-merge workflow for a work order in one shot. |
| st-execute-blueprint | 326 | Executing a plan or blueprint by ID, building the task blueprint and committing per phase. |
| st-code-review | 226 | Independent review of a plan's cumulative diff from a clean session. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

Strikethroo flips the review point from the diff to the plan, which matters because a plan correction costs a sentence while a diff correction costs a review cycle. For a builder wiring agent workflows, that is the difference between supervising code and supervising intent. Each stage runs with clean context: the planning agent sees only the work order, and each execution sub-agent receives only its task, so context stays small and focused.

The guarantees are compiled, not requested: a rule in TypeScript cannot be loosened by editing a hook, and an uncertified review is never reported as clean. Hooks and templates are plain Markdown, so team conventions inject without a plugin API. There are no API keys and no vendor lock, which keeps it portable across harnesses.

## Usage

| You say | What happens |
|---|---|
| "Plan and execute this feature end to end" | st-full-workflow runs the whole pipeline: plan, review, tasks, execution. |
| "Draft a plan for the auth migration" | st-create-plan writes a plan file under `.ai/strikethroo/plans/`. |
| "Execute blueprint 64" | st-execute-blueprint builds the task blueprint and commits working code per phase. |
| "Review the plan before we run it" | st-refine-plan pressure-tests the plan and returns edits for approval. |
| "Generate tasks for plan 64" | st-generate-tasks decomposes the plan into atomic tasks you can inspect. |
| "Run task 3 only" | st-execute-task runs that single task ID with its own context. |
| "Review the cumulative diff after execution" | st-code-review runs once in a clean session and reports schema-validated findings. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/e0ipso/strikethroo/main/skills/st-create-plan/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/e0ipso/strikethroo/main/skills/st-full-workflow/SKILL.md | head -20
```

After init, check the workspace for internal inconsistencies; the command reads only and writes nothing:

```bash
npx strikethroo validate
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| st-generate-tasks | Pass | Pass | Pass |
| st-refine-plan | Pass | Pass | Warn |
| st-execute-task | Pass | Pass | Pass |
| st-create-plan | Pass | Pass | Pass |
| st-full-workflow | Pass | Pass | Warn |
| st-execute-blueprint | Warn | Pass | Warn |
| st-code-review | Pass | Pass | Pass |

The sample covers 7 of 7 indexed listings with 17 Pass, 4 Warn and no Fails. The only Gen Agent Trust Hub Warn is st-execute-blueprint; the Snyk Warn findings sit on st-refine-plan, st-full-workflow and st-execute-blueprint. No skill carries a Socket finding.

## Limitations

- Snapshot data, verified 2026-12-18: 2,187 combined installs across 7 indexed listings; 61 GitHub stars; MIT license; last pushed 2026-12-10. Counts drift over time.
- Requires Node.js 22+ and an assistant that supports the Agent Skills format; older runtimes will not run the CLI.
- The optional code review gate reports findings but never fixes or blocks; it is not a correctness guarantee.
- The web viewer binds to `127.0.0.1:4317` by default, and binding a network address hands full workspace access to anyone who can reach that port.
- A green review gate is not a correctness guarantee; it reduces the same class of error a human PR approval reduces.

## Related

- [GSD Core - Spec-Driven Development Workflow Skills](/hermes/skills/catalog/gsd-core-setup)
- [dancorreia-swe Skills - Autonomous PR Workflow Setup](/hermes/skills/catalog/dancorreia-swe-skills-setup)
- [Kanon Repo - PR & Code Review Skills Setup](/hermes/skills/catalog/kanon-repo-setup)
- [Koru Works Skills - Document-Driven Coding Workflow](/hermes/skills/catalog/koruworks-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Review the plan, not the diff: approve before execution starts, since that is where a correction is cheapest.
- Run `npx strikethroo validate` as a CI step; it reads only and exits non-zero on the first finding.
- Keep the code review gate enabled for high-stakes work, and read its findings as input rather than a verdict.
- Use a network bind on the viewer only inside a trusted network; the default loopback bind is the safe choice.
- Start a fresh agent session after `update` so the new skill instructions take effect.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
