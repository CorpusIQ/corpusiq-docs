---
title: "CCPM - Project Manager Agent Skill Setup"
description: "automazeio/ccpm: 0.2K combined installs across 1 listing; a project management skill turning PRDs into GitHub issues and parallel agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/automazeio-ccpm-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "project management", "git worktrees", "spec-driven development"]
---

# CCPM - Setup Guide

**Source:** [automazeio/ccpm](https://www.skills.sh/automazeio/ccpm) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 8,522 stars, MIT license, `main` branch, last pushed 2026-11-04, single skill at `skill/ccpm/SKILL.md` with `references/` and 15 bash scripts, 32 files.
**Category:** Project management (spec-driven development, GitHub Issues, git worktrees, parallel agent execution)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 1 Warn, 1 Fail.

CCPM (the Project Manager Agent) is a project management skill from Automaze that uses GitHub Issues and git worktrees for parallel agent execution. It turns ideas into PRDs, PRDs into epics, epics into GitHub issues, and issues into code, with a strict no-vibe-coding discipline: every line of code traces back to a specification.

The skill ships as one SKILL.md plus reference docs and 15 bash scripts for deterministic operations (status, standup, search, validate). It is harness-agnostic, follows the agentskills.io standard, and works with Claude Code, Codex, OpenCode, Factory, Amp, Cursor and more.

## Installation

CCPM is a standard Agent Skill; the README installs it by cloning the repository and symlinking the skill into the harness skills directory:

```bash
git clone https://github.com/automazeio/ccpm.git
ln -s /path/to/ccpm/skill/ccpm .claude/skills/ccpm
```

For Factory/Droid, symlink into `~/.factory/skills/ccpm`; for any other Agent Skills-compatible harness, point it at `skill/ccpm/`. The README carries no `npx skills add` line, so `npx skills add automazeio/ccpm` is the skills.sh listing command. Prerequisites: `git` and an authenticated `gh` CLI (`gh auth login`), plus a GitHub repository for your project.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ccpm | 172 | Project management: turn ideas into PRDs, PRDs into epics, epics into GitHub issues, and issues into code with parallel agents on git worktrees. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Most agent coding workflows run in a single session with no shared state, so context evaporates between sessions and parallel work conflicts when agents touch the same files. CCPM fixes that by making GitHub Issues the source of truth and giving each parallel agent its own worktree, so a Hermes agent can run several streams at once without stepping on itself.

The no-vibe-coding rule is the part builders will recognize immediately: requirements are written as PRDs before any code, and every line traces back to a specification, which cuts the drift that comes from verbal decisions overriding written specs.

Tracking operations (standup, status, next, blocked) run as bash scripts rather than LLM calls, so status checks are instant and free. For a team already on GitHub, that means an agent gets a project manager's discipline without adopting a separate tool.

## Usage

| You say | What happens |
|---|---|
| "I want to build a notification system" | Loads ccpm, runs guided brainstorming, and creates a PRD. |
| "Parse the notification-system PRD" | Loads ccpm and produces a technical epic with architecture decisions. |
| "Break down the notification-system epic" | Loads ccpm and decomposes the epic into tasks with dependencies and parallel flags. |
| "Sync the epic to GitHub" | Loads ccpm and creates the epic issue, sub-issues, and a dedicated worktree. |
| "Start working on issue 42" | Loads ccpm, analyzes work streams, and launches parallel agents. |
| "What's our standup?" | Loads ccpm and runs the standup script for an instant status report. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/automazeio/ccpm/main/skill/ccpm/SKILL.md | head -8
```

After installing, confirm `git` and `gh` are available (`gh auth status`), and read the SKILL.md and `references/` files for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ccpm | Fail | Pass | Warn |

The single sampled listing reads Fail (Gen Agent Trust Hub), Pass (Socket) and Warn (Snyk). Review the skill's skills.sh security page before production use.

## Limitations

- Snapshot data, verified 2026-12-27: 172 combined installs across 1 indexed listing; 8,522 GitHub stars; MIT; last pushed 2026-11-04. Counts drift over time.
- The single sampled verdict reads Fail (Gen Agent Trust Hub) and Warn (Snyk); review the skills.sh security page before production use.
- CCPM needs `git` and an authenticated `gh` CLI, plus a GitHub repository for your project.
- The skill writes project files under `.claude/` and uses GitHub Issues as the source of truth; parallel agents share one worktree and one database unless you give each writer its own.

## Related

- [Worktrunk - Git Worktree Management Skill Setup](/hermes/skills/catalog/max-sixty-worktrunk-setup)
- [Kanban Orchestrator - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/kanban-orchestrator-setup)
- [Kanban Markdown - Markdown Kanban Board Setup](/hermes/skills/catalog/lachyfs-kanban-skill-setup)
- [Jackchuka Skills - GitHub Chores and Daily Loop Setup](/hermes/skills/catalog/jackchuka-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Point the harness at skill/ccpm/ and it activates automatically on project-management intent.
- Let CCPM brainstorm before writing: every line of code traces back to a specification.
- Install gh-sub-issue (`gh extension install yahsan2/gh-sub-issue`) for proper parent-child issue links.
- Use the tracking scripts (standup, status, next, blocked) for instant, deterministic status reports.
- Give each parallel writer its own database when agents share a worktree.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
