---
title: "Superpowers Skills - Claude Code Workflow Suite Setup"
description: "dorucioclea/superpowers: 0.3K combined installs across 20 listings; a Claude Code skills library for planning, TDD, debugging and review."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dorucioclea-superpowers-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "software workflow", "tdd", "code review"]
---

# Superpowers - Setup Guide

**Source:** [dorucioclea/superpowers](https://www.skills.sh/dorucioclea/superpowers) via skills.sh - 0.3K combined installs across 20 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2025-10-16, 20 skills at `skills/<name>/SKILL.md` (43 files).
**Category:** Software engineering workflow / Claude Code skills
**Quality Tier:** 🟢 Green. 20 of 20 sampled skills, 3 scanners each: 60 Pass, 0 Warn, 0 Fail.

"Give Claude Code superpowers" is the pitch: a comprehensive skills library of proven techniques, patterns and tools for planning, testing, debugging, code review and parallel agent work. The skills cover four families: testing (TDD, condition-based waiting, anti-patterns), debugging (systematic debugging, root cause tracing, verification), collaboration (brainstorming, planning, code review, parallel agents), and meta skills for writing and contributing skills.

The repo is a minimal shim: it clones or updates the separate superpowers-skills repository to `~/.config/superpowers/skills/`, registers session-start hooks that load the skills, and offers a fork path for contributions. All skills, scripts and documentation live in the upstream skills repository.

## Installation

Install as a Claude Code plugin from the marketplace (the plugin sets up the skills repository on first run):

```bash
/plugin marketplace add obra/superpowers-marketplace
/plugin install superpowers@superpowers-marketplace
```

After installing, confirm the slash commands appear with `/help`: `/brainstorm`, `/write-plan` and `/execute-plan`. The README carries no `npx skills add` line; the skills.sh listing command is:

```bash
npx skills add dorucioclea/superpowers
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| using-superpowers | 19 | Mandatory workflow: find and use the right skill before coding, brainstorm first, keep todos. |
| Condition-Based-Waiting | 19 | Replace arbitrary timeouts with condition polling to fix flaky async tests. |
| Writing-Plans | 18 | Create detailed implementation plans with exact file paths and code examples. |
| Test-Driven-Development | 18 | Write the test first, watch it fail, then write minimal code to pass. |
| Systematic-Debugging | 18 | Four-phase framework for root-cause investigation before proposing fixes. |
| Sharing-Skills | 18 | Contribute a useful skill back upstream via branch and pull request. |
| Brainstorming | 18 | Refine rough ideas into designs via Socratic questioning and alternatives. |
| Writing-Skills | 17 | TDD for skill documentation: test skills with subagents before deployment. |
| Verification-Before-Completion | 17 | Run verification commands before claiming work is complete. |
| Using-Git-Worktrees | 17 | Create isolated git worktrees for feature work. |
| Testing-Skills-With-Subagents | 17 | Verify skills work under pressure via the RED-GREEN-REFACTOR cycle. |
| Testing-Anti-Patterns | 17 | Avoid mocking mock behavior and test-only methods in production code. |
| Subagent-Driven-Development | 17 | Dispatch a fresh subagent per plan task with code review between tasks. |
| Root-Cause-Tracing | 17 | Trace bugs backward through the call stack to the original trigger. |
| Requesting-Code-Review | 17 | Dispatch a code-reviewer subagent before merging. |
| Finishing-a-Development-Branch | 17 | Choose how to integrate completed work: merge, PR or cleanup. |
| Executing-Plans | 17 | Execute a plan in controlled batches with review checkpoints. |
| Dispatching-Parallel-Agents | 17 | Investigate three or more independent failures with concurrent subagents. |
| Defense-in-Depth-Validation | 17 | Multiple validation layers beyond a single check. |
| Code-Review-Reception | 17 | Respond to review feedback instead of ignoring it. |

No indexed listings fall below the threshold; all 20 appear above.

## Why This Matters for Hermes Agents

This library encodes workflow discipline that agents otherwise skip when left to their own defaults: write the test first, verify before claiming completion, investigate the root cause before proposing a fix. Each skill is a reminder to do the thing the task actually needs rather than the first plausible thing.

The meta skills close the loop. writing-skills applies TDD to skill documentation, testing-skills-with-subagents stress-tests a skill against rationalization, and sharing-skills packages a useful skill for contribution back upstream. That is a repeatable pattern for any agent shop maintaining its own skills.

The library's own philosophy is stated plainly: test-driven over ad hoc, systematic over guessing, evidence over claims. For a Hermes agent producing code or skills, adopting verification-before-completion and systematic-debugging is a low-cost way to cut the confident-but-wrong failure mode.

## Usage

| You say | What happens |
|---|---|
| "Brainstorm a design for this feature" | Loads Brainstorming and refines the idea through Socratic questioning. |
| "Write a plan for this task" | Loads Writing-Plans and produces file-by-file tasks with verification steps. |
| "Debug why this test is flaky" | Loads Condition-Based-Waiting or Systematic-Debugging and finds the real cause. |
| "Write the test first for this change" | Loads Test-Driven-Development and requires a failing test before implementation. |
| "Review my change before I merge" | Loads Requesting-Code-Review and dispatches a reviewer subagent. |
| "Execute this plan in batches" | Loads Executing-Plans and works through tasks with checkpoints. |

## Verification

Confirm the entry skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/dorucioclea/superpowers/main/skills/using-superpowers/SKILL.md | head -8
```

After installing, confirm the commands appear with `/help`, and run the find-skills tool to list the library:

```bash
find-skills test
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| using-superpowers | Pass | Pass | Pass |
| Condition-Based-Waiting | Pass | Pass | Pass |
| Writing-Plans | Pass | Pass | Pass |
| Test-Driven-Development | Pass | Pass | Pass |
| Systematic-Debugging | Pass | Pass | Pass |
| Sharing-Skills | Pass | Pass | Pass |
| Brainstorming | Pass | Pass | Pass |
| Writing-Skills | Pass | Pass | Pass |
| Verification-Before-Completion | Pass | Pass | Pass |
| Using-Git-Worktrees | Pass | Pass | Pass |
| Testing-Skills-With-Subagents | Pass | Pass | Pass |
| Testing-Anti-Patterns | Pass | Pass | Pass |
| Subagent-Driven-Development | Pass | Pass | Pass |
| Root-Cause-Tracing | Pass | Pass | Pass |
| Requesting-Code-Review | Pass | Pass | Pass |
| Finishing-a-Development-Branch | Pass | Pass | Pass |
| Executing-Plans | Pass | Pass | Pass |
| Dispatching-Parallel-Agents | Pass | Pass | Pass |
| Defense-in-Depth-Validation | Pass | Pass | Pass |
| Code-Review-Reception | Pass | Pass | Pass |

The sample covers 20 of 20 indexed listings. Every sampled skill passes all three scanners with no Warn or Fail verdicts, which is the cleanest result in this batch.

## Limitations

- Snapshot data, verified 2026-12-20: 349 combined installs across 20 indexed listings; 1 GitHub star; MIT license; last pushed 2025-10-16. Counts drift over time.
- The repo is a shim around the separate superpowers-skills repository (github.com/obra/superpowers-skills), which holds the actual skill content and is the place to contribute fixes.
- The plugin fetches and fast-forwards the local skills repository on each session start, so local edits can diverge and require a pull.
- The upstream README describes a broader skill set (including remembering-conversations and gardening-skills-wiki) than the 20 indexed listings; the index reflects the shim repo's listing, not the full upstream library.
- Skills are mandatory only when they exist for your task, so adoption depends on the agent actually searching the library first.

## Related

- [Loom Agent Orchestrator - Rust Swarm of Claude Code Agents](/hermes/skills/catalog/loom-agent-orchestrator-setup)
- [Claude Night Market - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/athola-claude-night-market-setup)
- [GSD Core - Spec-Driven Development Workflow Skills](/hermes/skills/catalog/gsd-core-setup)
- [writing-plans + subagent-driven-development Setup Guide](/hermes/skills/catalog/writing-plans-subagent-development-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run find-skills before starting any task; the library makes skills mandatory only when they exist for the task.
- Pair Subagent-Driven-Development with Requesting-Code-Review so each subagent task lands behind a review gate.
- Use Verification-Before-Completion as the last step of any task you are about to declare done.
- Fork the skills repository during setup if you intend to contribute; the plugin offers the fork path on first run.
- Treat the upstream superpowers-skills repo as the source of truth for skill content, not this shim.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
