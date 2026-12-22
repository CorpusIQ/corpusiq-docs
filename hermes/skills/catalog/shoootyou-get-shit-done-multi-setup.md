---
title: "GSD Multi Skills - Multi-CLI Workflow Setup"
description: "shoootyou/get-shit-done-multi: 4.7K combined installs across 32 listings; spec-driven development workflows for Claude Code, Copilot CLI and Codex."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/shoootyou-get-shit-done-multi-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "spec-driven development", "project workflow", "multi-cli"]
---

# GSD Multi Skills - Setup Guide

**Source:** [shoootyou/get-shit-done-multi](https://www.skills.sh/shoootyou/get-shit-done-multi) via skills.sh - 4.7K combined installs across 32 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 22 stars, MIT license, `main` branch, last pushed 2026-03-20, archived; 31 `gsd-*` skills plus the `get-shit-done` platform skill (Claude/Copilot/Codex variants) under `templates/skills/`, 290 files total.
**Category:** Spec-driven development / project workflow
**Quality Tier:** 🟡 Yellow. 20 of 32 sampled skills, 3 scanners each: 58 Pass, 2 Warn, 0 Fail.

Get Shit Done Multi (GSD Multi) is a multi-platform fork of the get-shit-done framework by Lex Christopherson, published by shoootyou. It is a template-based installer that deploys a spec-driven development system to Claude Code, GitHub Copilot CLI and Codex CLI from a single command, keeping a shared project state so you can switch assistants mid-project.

The suite turns AI coding into a structured loop: discuss the idea, research, plan, then execute phase by phase with atomic commits and fresh context windows, with human-in-the-loop verification at each checkpoint. The repository is now archived; its Copilot support was merged into the upstream gsd-build/get-shit-done repo, and the README points new users there.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add shoootyou/get-shit-done-multi
```

The README's own installer detects your platform (Claude Code, GitHub Copilot CLI, or Codex CLI) and deploys 29 skills and 13 agents:

```bash
npx get-shit-done-multi
```

Then start a project with `/gsd-new-project` (Claude Code or Copilot CLI) or `$gsd-new-project` (Codex CLI). A beta channel is available via `npx get-shit-done-multi@beta`. The README recommends new users switch to the upstream installer `npx get-shit-done-cc@latest --copilot`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| get-shit-done | 724 | The umbrella spec-driven workflow: plan and execute software projects on Claude Code, Copilot CLI or Codex with unified project state. |
| gsd-new-project | 168 | Initialize a new project with deep context gathering, guided questioning and a PROJECT.md roadmap. |
| gsd-plan-phase | 161 | Create a detailed phase plan (PLAN.md) with a built-in verification loop. |
| gsd-audit-milestone | 152 | Audit milestone completion against the original intent before archiving it. |
| gsd-map-codebase | 149 | Analyze the codebase with parallel mapper agents and write .planning codebase documents. |
| gsd-execute-phase | 147 | Execute all plans in a phase with wave-based parallelization and fresh context. |
| gsd-verify-work | 140 | Validate built features through conversational user acceptance testing. |
| gsd-discuss-phase | 131 | Gather phase context through adaptive questioning before planning. |
| gsd-help | 130 | Show the available GSD commands and a usage guide. |
| gsd-resume-work | 128 | Resume work from a previous session with full context restoration. |
| gsd-quick | 128 | Execute a quick task with GSD guarantees (atomic commits, state tracking) while skipping optional agents. |
| gsd-progress | 127 | Check project progress, show context and route to the next action (execute or plan). |
| gsd-debug | 126 | Systematic debugging with persistent state that survives context resets. |
| gsd-settings | 125 | Configure GSD workflow toggles and the model profile. |
| gsd-new-milestone | 125 | Start a new milestone cycle, update PROJECT.md and route to requirements. |
| gsd-add-todo | 125 | Capture an idea or task as a todo from the current conversation context. |

The remaining 16 indexed listings range from 120 to 124 installs.

## Why This Matters for Hermes Agents

The core problem GSD Multi solves is context rot: long coding sessions degrade because each turn re-reads everything and plans drift. The workflow forces small, focused phase plans that execute in fresh context windows, with atomic commits and clean git history, so a long build stays reviewable instead of becoming one unreviewable blob.

For builders wiring agents into Hermes, the interesting part is the discipline layer, not any single skill. Each phase skill produces a file the human can open and check, and verification is a named step (gsd-verify-work) rather than an afterthought. That pattern ports directly to any agent pipeline: keep the state on disk, keep the checks explicit, and let the agent resume from the file instead of from memory.

The multi-platform design matters too: the same workflow and project state run on Claude Code, Copilot CLI and Codex, so a team is not locked to one assistant, and an agent harness can hand a project between runtimes without re-planning.

## Usage

| You say | What happens |
|---|---|
| "Start a new project" | gsd-new-project runs deep context gathering and writes a PROJECT.md roadmap. |
| "Plan the next phase" | gsd-plan-phase creates a detailed PLAN.md with a verification loop for the current phase. |
| "Map this codebase" | gsd-map-codebase launches parallel mapper agents and writes .planning codebase documents. |
| "Execute the current phase" | gsd-execute-phase runs every plan in the phase with wave-based parallelization. |
| "Verify the work we just built" | gsd-verify-work walks you through conversational user acceptance testing. |
| "Where were we?" | gsd-progress shows context and routes to execute or plan; gsd-resume-work restores a prior session. |
| "Debug this failing feature" | gsd-debug drives systematic debugging with state that survives context resets. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/shoootyou/get-shit-done-multi/main/templates/skills/gsd-plan-phase/SKILL.md | head -12
```

After installing, run `npx get-shit-done-multi` and start `/gsd-new-project` in your agent; the installer prints platform and next-step output when it finishes.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| get-shit-done | Pass | Pass | Pass |
| gsd-new-project | Pass | Pass | Pass |
| gsd-plan-phase | Pass | Pass | Warn |
| gsd-audit-milestone | Pass | Pass | Pass |
| gsd-map-codebase | Pass | Pass | Pass |
| gsd-execute-phase | Pass | Pass | Pass |
| gsd-verify-work | Pass | Pass | Pass |
| gsd-discuss-phase | Pass | Pass | Pass |
| gsd-help | Pass | Pass | Pass |
| gsd-resume-work | Pass | Pass | Pass |
| gsd-quick | Pass | Pass | Pass |
| gsd-progress | Pass | Pass | Pass |
| gsd-debug | Pass | Pass | Pass |
| gsd-settings | Pass | Pass | Pass |
| gsd-new-milestone | Pass | Pass | Pass |
| gsd-add-todo | Pass | Pass | Pass |
| gsd-update | Pass | Pass | Warn |
| gsd-plan-milestone-gaps | Pass | Pass | Pass |
| gsd-pause-work | Pass | Pass | Pass |
| gsd-research-phase | Pass | Pass | Pass |

The sample covers 20 of 32 indexed listings. No Fail appears anywhere; 18 of 20 skills carry all-Pass verdicts, and two (gsd-plan-phase and gsd-update) carry a Warn on Snyk. The repo is archived, so treat it as frozen and review the installer scripts before running them.

## Limitations

- Snapshot data, verified 2026-12-21: 4,743 combined installs across 32 indexed listings; 22 GitHub stars; MIT license; last pushed 2026-03-20. Counts drift over time.
- The repository is archived and its README directs new users to the upstream gsd-build/get-shit-done repo, where Copilot support and the /gsd-autonomous command now live.
- The README's own installer deploys 29 skills and 13 agents; the skills.sh listing installs the skill layer directly instead.
- Commands use a `/gsd-` prefix on Claude Code and Copilot CLI, and a `$gsd-` prefix on Codex CLI; the two are not interchangeable.
- Requires Node.js 20+ and one of Claude Code, GitHub Copilot CLI or Codex CLI.

## Related

- [GSD Core - Spec-Driven Development Workflow Skills](/hermes/skills/catalog/gsd-core-setup)
- [Claude Night Market - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/athola-claude-night-market-setup)
- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)
- [Continuous Claude - Context Management for Claude Code Setup](/hermes/skills/catalog/parcadei-continuous-claude-v3-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read docs/how-gsd-works.md to understand the phase cycle before wiring the workflow into a team.
- Use gsd-quick for small tasks; it keeps the atomic-commit and state-tracking guarantees while skipping optional agents.
- Keep the `.planning/` directory in version control; it is the shared state that makes cross-session and cross-runtime resumes work.
- Pin to a tagged release instead of following the installer if you need a reproducible environment.
- The repo is archived, so prefer the upstream gsd-build/get-shit-done skills for anything new.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
