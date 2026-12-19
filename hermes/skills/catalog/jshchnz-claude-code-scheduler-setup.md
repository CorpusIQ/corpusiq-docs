---
title: "Claude Code Scheduler - Scheduled Agent Tasks Setup"
description: "jshchnz/claude-code-scheduler: 0.6K combined installs across 1 listing; schedule agent tasks on native OS schedulers."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jshchnz-claude-code-scheduler-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "scheduling", "automation", "cron"]
---

# Claude Code Scheduler - Setup Guide

**Source:** [jshchnz/claude-code-scheduler](https://www.skills.sh/jshchnz/claude-code-scheduler) via skills.sh - 0.6K combined installs across 1 indexed listing; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 512 stars, MIT license, `main` branch, last pushed 2026-01-19, one skill at `skills/scheduler/SKILL.md` plus a TypeScript scheduler engine under `src/` and per-platform setup scripts (1,484 files).
**Category:** Task scheduling and automation
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

Claude Code Scheduler puts Claude on autopilot by registering natural-language tasks with native OS schedulers: launchd on macOS, crontab on Linux, and Task Scheduler on Windows. The single skill recognizes time expressions ("at 9am", "tomorrow", "every weekday") and delegates to the plugin's engine instead of executing immediately. It supports one-time tasks, recurring tasks, autonomous mode, and git worktree isolation for change-making tasks.

The repo ships a TypeScript scheduler engine under `src/` plus per-platform setup scripts and slash commands under `commands/`.

## Installation

The repo README installs it as a Claude Code plugin:

```text
/plugin marketplace add jshchnz/claude-code-scheduler
/plugin install scheduler@claude-code-scheduler
```

Requires Claude Code v1.0.33+ and works on macOS, Linux and Windows. The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add jshchnz/claude-code-scheduler
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| scheduler | 579 | Scheduling one-time and recurring agent tasks on native OS schedulers from natural-language time expressions. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Unattended recurring work is a real builder need: daily code review, weekly security audits and dependency checks all become one natural-language request instead of a cron expression the user must write and maintain. The plugin uses native schedulers, so tasks survive restarts and do not depend on a long-lived agent process. The git worktree mode matters for autonomous tasks, isolating changes to a fresh branch and pushing for review so the main branch stays clean.

Execution history is logged per task, making the runs auditable rather than invisible, and one-time tasks clean themselves up after running.

## Usage

| You say | What happens |
|---|---|
| "Schedule a code review every weekday at 9am" | Registers a recurring task on the native scheduler. |
| "Remind me to deploy today at 3pm" | Creates a one-time task that cleans itself up after running. |
| "Every Monday at 10am check for security vulnerabilities" | Registers a recurring security audit. |
| "Every night at 2am refactor deprecated APIs in a worktree" | Runs an isolated worktree task and pushes the branch for review. |
| "List my scheduled tasks" | Shows the current schedule. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jshchnz/claude-code-scheduler/main/skills/scheduler/SKILL.md | head -8
```

After setup, confirm the scheduler is healthy with the `/scheduler:schedule-status` command and review logs with `/scheduler:schedule-logs`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| scheduler | Warn | Warn | Pass |

The sample covers 1 of 1 indexed listings. The Gen Agent Trust Hub and Socket carry Warn, and Snyk returns Pass. Autonomous mode adds a skip-permissions flag to the scheduled command, so review tasks before enabling autonomous execution.

## Limitations

- Snapshot data, verified 2026-12-19: 579 combined installs across 1 indexed listing; 512 GitHub stars; MIT license; last pushed 2026-01-19. Counts drift over time.
- The repo has been quiet since 2026-01-19; treat it as a mature but low-activity project.
- Autonomous mode runs without permission prompts; use it only for tasks you fully trust.
- The skill is Claude Code specific; it is a plugin at heart, not a generic agent scheduler.
- Requires Claude Code v1.0.33+.

## Related

- [dancorreia-swe Skills - Autonomous PR Workflow Setup](/hermes/skills/catalog/dancorreia-swe-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with read-only recurring tasks before enabling autonomous mode.
- Use worktree mode for tasks that edit files so your main branch stays clean.
- Check `/scheduler:schedule-status` after setup to confirm the scheduler is healthy.
- Logs live at `~/.claude/logs/<task-id>.log`; read them before trusting a task.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
