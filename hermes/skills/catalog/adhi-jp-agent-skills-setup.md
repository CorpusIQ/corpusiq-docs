---
title: "Adhi.jp Agent Skills - Workflow and Eval Suite Setup"
description: "adhi-jp/agent-skills: 2.2K combined installs across 24 listings; workflow-focused coding skills and evaluation suites, plus Minecraft modding."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/adhi-jp-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "workflow", "evaluation", "minecraft"]
---

# Adhi.jp Agent Skills - Setup Guide

**Source:** [adhi-jp/agent-skills](https://www.skills.sh/adhi-jp/agent-skills) via skills.sh - 2.2K combined installs across 24 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-12-22, `skills/<name>/SKILL.md` layout with 264 files.
**Category:** Coding workflow and skill evaluation
**Quality Tier:** 🟠 Orange. 20 of 24 sampled skills, 3 scanners each: 50 Pass, 8 Warn, 2 Fail.

adhi-jp/agent-skills is a workflow-focused collection that walks a coding agent through investigation, planning, implementation and review, backed by a matching set of evaluation suites. The README centers on `vibe-coding`, a multi-phase entry point that carries a request through the phases it needs and pauses when it hits a decision that needs you, a blocker, or a requested checkpoint.

The suite also ships skills for evaluating and improving skills themselves (skill-eval, skill-quality), plus a Minecraft Java Edition modding workbench for Fabric, NeoForge and Architectury. The top listings are the vibe-* planning and coding skills, led by vibe-plan-execution (175 installs) and vibe-planning (168).

## Installation

The README carries no install command; it assumes the skills are already present in the host and shows invocation examples. The skills.sh listing command is:

```bash
npx skills add adhi-jp/agent-skills
```

Once installed, invoke the umbrella workflow with `$vibe-coding <request>` in Codex or `/vibe-coding <request>` in Claude Code, or call a focused skill directly such as `$vibe-code-research` / `/vibe-code-research`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| vibe-plan-execution | 175 | Execute, implement or continue an existing plan, specification or task list. |
| vibe-planning | 168 | Create or revise an implementation plan with requirements and runnable acceptance checks. |
| vibe-coding | 158 | Multi-phase coding workflow that carries a task through investigation, planning, implementation and review. |
| vibe-requirements-spec | 152 | Draft, revise or approve requirements for a rough or underspecified coding goal. |
| vibe-writing | 146 | Draft or revise development text, docs, changelogs, PR descriptions and UI copy. |
| vibe-review | 142 | Review the current Git-backed implementation, diffs, branches or base refs with cascade-safe fixes. |
| vibe-commit | 142 | Select and stage changes, verify the staged set and create scoped commits with durable messages. |
| vibe-brainstorm | 136 | Explore implementation ideas, alternatives and project conventions. |
| vibe-code-research | 133 | Locate, trace or assess existing code in read-only mode. |
| vibe-debug | 131 | Diagnose and repair bugs or runtime mismatches and verify fixes. |
| minecraft-modding-workbench | 120 | Build, debug, port or inspect Minecraft Java Edition mods for Fabric, NeoForge or Architectury. |
| vibe-plan-review | 119 | Walk through a saved implementation plan one item at a time before coding. |
| vibe-orchestrate | 106 | Coordinate subagents for research, implementation, debugging or review while preserving scope and consent. |
| vibe-goal-alignment | 100 | Confirm or correct the agent's understanding before ambiguous or risky work. |
| vibe-agent-instructions | 54 | Create, update or localize agent instruction files such as AGENTS.md and CLAUDE.md. |
| review-scope-guard | 36 | Indexed listing with no counterpart in the current repo tree; not described in the README. |
| codex-review-cycle | 36 | Indexed listing with no counterpart in the current repo tree; not described in the README. |

The remaining 7 indexed listings range from 11 to 35 installs.

## Why This Matters for Hermes Agents

This collection models a disciplined coding loop: align on the goal, gather evidence, plan, execute, review and commit, with each phase a standalone skill. An agent that loads only the phase it is in avoids the drift and scope creep the workflow is designed to prevent.

The orchestration and review skills are the most valuable for multi-step work. vibe-orchestrate coordinates subagents while preserving scope and consent boundaries, and vibe-review binds findings to the reviewed inputs rather than loose observations. The eval suites (skill-eval, skill-quality) are a rare asset for builders who want to measure whether a skill actually improves output.

For a Hermes agent, the read-only skills (vibe-code-research) are safe to trigger directly, while the state-changing workflows (vibe-coding, vibe-commit) own their own commit and consent boundaries.

## Usage

| You say | What happens |
|---|---|
| "vibe-coding: Add CSV export to the reports page" | Runs the multi-phase workflow, pausing at risky decisions, blockers and checkpoints. |
| "Plan this feature before I code it" | Uses vibe-planning to create an implementation plan with runnable acceptance checks. |
| "Review my current branch" | Uses vibe-review to review the Git-backed implementation and scope triage. |
| "Why is this feature still broken?" | Uses vibe-debug to diagnose and repair, testing fixes against the reported observations. |
| "Trace how this feature works" | Uses vibe-code-research to locate and explain existing code without changing it. |
| "Commit my changes" | Uses vibe-commit to select, stage and create a scoped commit with a durable message. |
| "Draft requirements for this vague idea" | Uses vibe-requirements-spec to turn the goal into a structured spec before planning. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/adhi-jp/agent-skills/main/skills/vibe-plan-execution/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/adhi-jp/agent-skills/main/skills/vibe-coding/SKILL.md | head -12
```

After installing, check that the chosen skill directory exists under the agent's skills folder, then read its `SKILL.md` frontmatter to confirm the trigger description.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| vibe-plan-execution | Pass | Pass | Warn |
| vibe-planning | Pass | Pass | Fail |
| vibe-coding | Pass | Pass | Warn |
| vibe-requirements-spec | Pass | Pass | Warn |
| vibe-writing | Pass | Pass | Pass |
| vibe-review | Pass | Pass | Warn |
| vibe-commit | Pass | Pass | Pass |
| vibe-brainstorm | Pass | Pass | Warn |
| vibe-code-research | Pass | Pass | Pass |
| vibe-debug | Pass | Pass | Fail |
| minecraft-modding-workbench | Pass | Pass | Pass |
| vibe-plan-review | Pass | Pass | Pass |
| vibe-orchestrate | Pass | Pass | Warn |
| vibe-goal-alignment | Pass | Pass | Pass |
| vibe-agent-instructions | Pass | Pass | Warn |
| review-scope-guard | Pass | Pass | Pass |
| codex-review-cycle | Pass | Pass | Warn |
| writing-style-guide | Pass | Pass | Pass |
| vibe-debug-fix | Pass | Pass | Pass |
| review-fix-cascade-guard | Pass | Pass | Pass |

The sample covers 20 of 24 indexed listings. Two listings carry a Snyk Fail (vibe-planning and vibe-debug) and eight Warn verdicts sit on Snyk across seven listings; everything else passes. The state-changing workflows (planning, debugging, orchestration) are where review matters most before production use.

## Limitations

- Snapshot data, verified 2026-12-22: 2,190 combined installs across 24 indexed listings; 1 GitHub star; MIT license; last pushed 2026-12-22. Counts drift over time.
- Seven indexed listings have no counterpart in the current tree: review-scope-guard, codex-review-cycle, writing-style-guide, vibe-debug-fix, review-fix-cascade-guard, vibe-commit-message and vibe-planning-guard.
- The README states the repository does not accept external contributions.
- The minecraft-modding-workbench is frozen: prefer the minecraft-modding MCP server's own skills when available, and keep this copy for hosts without MCP-served skills.

## Related

- [Absolute Skills - AI Coding Workflow Engine Setup Guide](/hermes/skills/catalog/absolute-skills-setup)
- [GSD Core - Spec-Driven Development Workflow Skills](/hermes/skills/catalog/gsd-core-setup)
- [Alan Skills - Plan, Test and Review PRs](/hermes/skills/catalog/alan-skills-setup)
- [CoBrew Skills - Standardized Coding Workflow Setup](/hermes/skills/catalog/buiducnhat-cobrew-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use vibe-coding as the umbrella entry point; it routes to the phase skills and carries decisions across turns.
- Invoke read-only skills like vibe-code-research directly for trace questions, to avoid entering a state-changing workflow.
- Keep vibe-agent-instructions explicit; the skill only runs when invoked, not on implicit mentions of AGENTS.md.
- For Minecraft work, prefer the minecraft-modding MCP server skills when available; the workbench copy is a fallback.
- Browse the evals/ directory and the skill-eval runner before grading a skill, since the collection ships its own evaluation harness.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
