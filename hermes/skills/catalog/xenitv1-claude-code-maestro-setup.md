---
title: "Claude Code Maestro - AI Orchestration Framework Setup"
description: "xenitv1/claude-code-maestro: 0.9K combined installs across 44 listings; an elite AI development orchestrator plugin for Claude Code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/xenitv1-claude-code-maestro-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "orchestration", "agents"]
---

# Claude Code Maestro - Setup Guide

**Source:** [xenitv1/claude-code-maestro](https://www.skills.sh/xenitv1/claude-code-maestro) via skills.sh - 0.9K combined installs across 44 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 226 stars, MIT license, `main` branch, last pushed 2026-01-24, `skills/<skill-name>/SKILL.md` layout (12 directories) plus `commands/`, `agents/` and `hooks/` with 47 files.
**Category:** AI development orchestration for Claude Code
**Quality Tier:** 🟠 Orange. 20 of 44 sampled skills, 3 scanners each: 20 Pass, 2 Warn, 1 Fail.

Maestro is an elite-tier orchestration framework for Claude Code CLI, distributed as a plugin at version 0.6.0. A single grandmaster agent routes a task through specialized skills, intelligent hooks and a persistent long-term memory system (a `brain.jsonl` that tracks tech stack, decisions, goals and errors across sessions). The `/maestro` command is the entry point, with modes for design, planning and autonomous Ralph Wiggum iteration loops.

The install index outruns the current tree: 44 listings are indexed, but the `main` tree carries only 12 skill directories. The 0.6.0 changelog notes that the multi-agent structure was retired in favor of the grandmaster model and that over 20 legacy skill directories were removed, which is why most indexed listings have no counterpart in the current tree.

## Installation

One-line install through skills.sh:

```bash
npx skills add xenitV1/claude-code-maestro
```

Or install it manually as a Claude Code plugin:

```bash
/plugin marketplace add xenitV1/claude-code-maestro
/plugin install maestro@xenitV1-claude-code-maestro
```

Prerequisites are Node.js 18+ (required for hooks) and the Claude Code CLI. Once installed, commands are namespaced: run `/maestro your task description`, or `/maestro design new authentication system` for design mode, `/maestro plan implement user dashboard` for plan mode, and `/agent:grandmaster` to use the grandmaster agent directly.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| maestro | 609 | The orchestration command that routes a task through the grandmaster agent, skills, hooks and long-term memory. |
| clean-code | 13 | The Foundation Skill: an LLM firewall plus 2025 security and cross-skill coordination for all code output. |
| brainstorming | 12 | Design-first methodology that explores intent, requirements and design before implementation. |
| mobile-design | 10 | Indexed listing with no counterpart in the current tree. |
| frontend-design | 10 | Elite Tier web UI standards, including pixel-perfect retro aesthetics and UX psychology protocols. |
| testing-patterns | 9 | Indexed listing with no counterpart in the current tree. |
| python-patterns | 9 | Indexed listing with no counterpart in the current tree. |
| powershell-windows | 9 | Indexed listing with no counterpart in the current tree. |
| code-review-checklist | 8 | Indexed listing with no counterpart in the current tree. |
| seo-fundamentals | 8 | Indexed listing with no counterpart in the current tree. |
| react-patterns | 8 | Indexed listing with no counterpart in the current tree. |
| performance-profiling | 8 | Indexed listing with no counterpart in the current tree. |
| i18n-localization | 8 | Indexed listing with no counterpart in the current tree. |
| game-development | 8 | Indexed listing with no counterpart in the current tree. |
| architecture | 8 | Indexed listing with no counterpart in the current tree. |
| webapp-testing | 7 | Indexed listing with no counterpart in the current tree. |
| vulnerability-scanner | 7 | Indexed listing with no counterpart in the current tree. |
| tdd-workflow | 7 | Indexed listing with no counterpart in the current tree. |
| tailwind-patterns | 7 | Indexed listing with no counterpart in the current tree. |
| systematic-debugging | 7 | Indexed listing with no counterpart in the current tree. |
| server-management | 7 | Indexed listing with no counterpart in the current tree. |
| plan-writing | 7 | Indexed listing with no counterpart in the current tree. |
| parallel-agents | 7 | Indexed listing with no counterpart in the current tree. |
| nodejs-best-practices | 7 | Indexed listing with no counterpart in the current tree. |
| nextjs-best-practices | 7 | Indexed listing with no counterpart in the current tree. |
| geo-fundamentals | 7 | Indexed listing with no counterpart in the current tree. |
| documentation-templates | 7 | Indexed listing with no counterpart in the current tree. |
| deployment-procedures | 7 | Indexed listing with no counterpart in the current tree. |
| database-design | 7 | Indexed listing with no counterpart in the current tree. |
| behavioral-modes | 7 | Indexed listing with no counterpart in the current tree. |
| bash-linux | 7 | Indexed listing with no counterpart in the current tree. |
| app-builder | 7 | Indexed listing with no counterpart in the current tree. |
| api-patterns | 7 | Indexed listing with no counterpart in the current tree. |

The remaining 11 indexed listings range from 2 to 6 installs.

## Why This Matters for Hermes Agents

Maestro is a full operating loop for an agent, not a single skill: a command routes the task, a grandmaster agent plans it, hooks enforce behavior at session boundaries, and a `brain.jsonl` persists what the agent learns across sessions. For a Hermes agent that loses context between runs, that persistent memory layer is the standout feature.

The documented skills encode a consistent engineering doctrine. The foundation skill acts as an LLM firewall with security checks for every code output, the design skills push architecture before implementation, and the Ralph Wiggum loop wraps an autonomous QA pass with a verification matrix and a circuit breaker against stagnation.

The framework is best treated as an opinionated harness: several of its documented skills (tdd-mastery, debug-mastery, verification-mastery, brainstorming, planning-mastery, git-worktrees) are adapted from the superpowers library, so a Hermes agent already running superpowers-style skills will recognize the patterns.

## Usage

| You say | What happens |
|---|---|
| "/maestro fix bugs and improve code" | The grandmaster plans the fix and drives the skills through the change. |
| "/maestro fix bugs and improve code. ralph 5 iterations" | Runs the Ralph Wiggum autonomous loop for five QA iterations. |
| "/maestro design new authentication system" | Enters design mode to settle architecture before implementation. |
| "/agent:grandmaster" | Opens the grandmaster agent directly for orchestrated work. |
| "Enforce clean code on everything I generate" | Loads the clean-code foundation skill as the LLM firewall. |
| "Explore the design before we build this" | Loads brainstorming to turn the idea into a spec through dialogue. |
| "Give me elite web UI standards" | Loads frontend-design for retro aesthetics and UX psychology protocols. |

## Verification

Confirm the plugin skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/xenitv1/claude-code-maestro/main/skills/clean-code/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/xenitv1/claude-code-maestro/main/skills/frontend-design/SKILL.md | head -12
```

After installing, confirm the plugin appears under `/plugin`, then run `/maestro` with a trivial task and check that the grandmaster agent and the `brain.jsonl` memory file are created.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| maestro | Warn | Pass | Pass |
| clean-code | Pass | Pass | Warn |
| brainstorming | Pass | None | None |
| mobile-design | Pass | Pass | Pass |
| frontend-design | Pass | Pass | Pass |
| testing-patterns | not parsed | not parsed | not parsed |
| python-patterns | Pass | None | None |
| powershell-windows | not parsed | not parsed | not parsed |
| code-review-checklist | not parsed | not parsed | not parsed |
| seo-fundamentals | Pass | None | None |
| react-patterns | Pass | None | None |
| performance-profiling | Pass | None | None |
| i18n-localization | Pass | None | None |
| game-development | Pass | None | None |
| architecture | not parsed | not parsed | not parsed |
| webapp-testing | Fail | None | None |
| vulnerability-scanner | not parsed | not parsed | not parsed |
| tdd-workflow | Pass | None | None |
| tailwind-patterns | Pass | None | None |
| systematic-debugging | Pass | None | None |

The sample covers 20 of 44 indexed listings. Across the parsed verdicts there are 20 Pass, 2 Warn and 1 Fail; the single Fail is webapp-testing on the Gen Agent Trust Hub. Five skills returned not parsed on all three scanners, and Socket and Snyk return None for most of the remaining pattern skills, so large parts of the sample are unverified rather than clean.

## Limitations

- Snapshot data, verified 2026-12-22: 894 combined installs across 44 indexed listings; 226 GitHub stars; MIT license; last pushed 2026-01-24. Counts drift over time.
- The install index outruns the tree: 44 listings are indexed but only 12 skill directories exist on `main`, and the 0.6.0 changelog states the multi-agent structure was retired with over 20 legacy skill directories removed.
- Most of the listings shown in the table therefore have no counterpart in the current tree; the table marks those rows factually rather than guessing their behavior from the name.
- Several of the sampled security verdicts are not parsed or None, so the security posture of the removed listings is unverified.
- The hooks and long-term memory require Node.js 18+ and are Claude Code specific.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)
- [Adjfks Corner Skills - Xiaohongshu and Debug Skills Setup](/hermes/skills/catalog/adjfks-corner-skills-setup)
- [Alan Skills - Plan, Test and Review PRs](/hermes/skills/catalog/alan-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the Ralph Wiggum loop (`ralph N iterations`) for autonomous QA when you want stagnation detection and a verification matrix.
- Check `brain.jsonl` after a session to confirm what the long-term memory persisted before trusting the next run.
- Treat the removed listings as historical; the 12 in-tree skills are the supported surface for version 0.6.0.
- Run a trivial `/maestro` task first to confirm the hooks and grandmaster agent wire up before a real job.
- Prefer the plugin install for auto-updates over the one-line skills.sh route if you want the marketplace version.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
