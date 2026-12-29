---
title: "Altair Agent Dev Kit - Skills, Rules and Hooks Setup"
description: "nextaltair/altairs-agent-dev-kit: 1.6K combined installs across 18 listings; dev skills, rules and hooks for Claude Code, Codex and Antigravity."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nextaltair-altairs-agent-dev-kit-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "ai coding", "agent hooks", "development kit"]
---

# Altair Agent Dev Kit - Setup Guide

**Source:** [nextaltair/altairs-agent-dev-kit](https://www.skills.sh/nextaltair/altairs-agent-dev-kit) via skills.sh - 1.6K combined installs across 18 indexed listings; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-12-17, sixteen skills under `skills/<name>/SKILL.md` plus `rules/`, `hooks/`, `agents/` and a Python install CLI, 156 files.
**Category:** Agent development kit (skills, rules, hooks and sub-agent definitions for Claude Code, Codex, Antigravity and OpenClaw)
**Quality Tier:** 🟠 Orange. 18 of 18 sampled skills, 3 scanners each: 44 Pass, 8 Warn, 2 Fail.

nextaltair's altairs-agent-dev-kit distributes a language-agnostic core of skills, rules, hooks and sub-agent definitions for AI coding agents. A single source is adapted to Claude Code, Codex, Antigravity and OpenClaw by a Python install CLI, with parts classified by profile (core, python, typescript, qt, sql) and scope (global or project) in kit.json. The repository README is written in Japanese.

The indexed skills span prompt and goal crafting, PR automation and maintenance, QA process setup, docs-freshness auditing, SQLAlchemy query patterns, Qt/BDD testing and Git worktrees. Two indexed listings (claude-md-progressive-disclosurer and github-ops) no longer have directories in the current tree; they were removed in a September 2026 refactor that dropped scaffolding duplicating model defaults and lint rules.

## Installation

The README's own installer is a Python CLI run from a git clone. It has no `npx skills add` command line; the skills.sh listing command is `npx skills add nextaltair/altairs-agent-dev-kit`, and the README only references that path in its adoption docs.

```bash
python3 scripts/agent_kit.py install --scope global
python3 scripts/agent_kit.py install --scope project --target /path/to/your-repo
python3 scripts/agent_kit.py install --scope project --target /path/to/your-repo --components all
```

`--components` defaults to `rules,agents,skills`; add `hooks` or use `all`. `--harness` and `--profile` auto-detect from the environment and project files. Inspect what would be written with `--dry-run`, and list or audit an install with `agent_kit.py list` and `agent_kit.py status`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| goal-prompt-crafter | 159 | Define done-criteria or a stop condition for an autonomous multi-turn agent run, turning a vague task into a verifiable completion condition. |
| prompt-optimizer | 157 | Rewrite a vague request into a precise EARS-format specification with domain theories, examples and concrete clauses. |
| skill-creator | 155 | Design, create, validate and package a Claude Code skill (SKILL.md plus references, scripts and assets). |
| qa-expert | 155 | Set up and run a documented QA process: test-case docs, bug tracking, P0-P4 severity, OWASP coverage and a master prompt for LLM-driven test execution. |
| claude-md-progressive-disclosurer | 152 | Optimize CLAUDE.md files with progressive disclosure: reduce bloat, move detail to references and extract reusable patterns into skills. No counterpart in the current tree. |
| github-ops | 150 | GitHub operations via the gh CLI and GitHub API: create, view and merge PRs, manage issues and query API endpoints. No counterpart in the current tree. |
| docs-freshness-audit | 144 | Audit repository docs for staleness against the implementation, then propose update, delete or migrate-to-ADR dispositions. |
| check-existing | 125 | Research existing libraries, tools and local packages that already solve a feature before writing new code. |
| lazy-import-refactor | 123 | Refactor module-level imports of heavy native dependencies (torch, tensorflow, jax) to function-internal lazy imports. |
| pr-maintainer | 106 | Maintain an agent-created PR: poll CI and review, repair failures, escalate design loops and squash merge when safe. |
| pr-autoloop | 105 | Run PR maintenance to completion automatically, re-polling CI and bot review without a human restarting each cycle. |
| pytest-qt-bdd | 40 | Gotchas for pytest-qt and pytest-bdd tests: wait on signals, mock dialogs and run GUI tests headless with QT_QPA_PLATFORM=offscreen. |
| okf-bundle | 13 | Record agent-facing documents as an Open Knowledge Format bundle with OKF frontmatter and a regenerated index. |
| sqlalchemy-query-patterns | 10 | SQLAlchemy query patterns for SQLite projects: N+1 avoidance, bulk upserts, CTEs, WAL mode and keyset pagination. |
| interface-design | 10 | Design UI for dashboards, admin panels and internal tools with craft principles, keeping design tool and code in sync. |
| worktree-workflow | 8 | Operate dedicated Git worktrees for implementation work, from setup through parallel workers to cleanup after merge. |

The remaining 2 indexed listings range from 3 to 3 installs (issue-to-merge and issue-create, 3 each).

## Why This Matters for Hermes Agents

Agent development standards that live as plain rules get read once and forgotten; the same standards enforced by hooks and scoped skills stick. This kit packages that insight: the repository ships a shared core that a Hermes agent can install per project, with destructive commands, worktree edits and response quality blocked mechanically rather than by convention.

The PR skills are the most reusable pieces. `pr-maintainer` defines the repair and merge policy, and `pr-autoloop` re-polls CI and review on its own, so an agent-created PR is driven to a clean squash merge without a human restarting each poll cycle.

The prompt and goal skills close the loop on autonomous runs: `goal-prompt-crafter` writes a stop condition an evaluator can check, and `prompt-optimizer` turns a vague request into an EARS specification before code is written.

## Usage

| You say | What happens |
|---|---|
| "Give this autonomous run a stop condition" | Loads `goal-prompt-crafter` and writes verifiable done-criteria for the loop. |
| "Turn my vague feature ask into a spec" | Loads `prompt-optimizer` and produces an EARS-format specification. |
| "Keep my agent-created PR merged" | Loads `pr-maintainer` and `pr-autoloop` to poll CI, repair failures and squash merge. |
| "Are my docs stale?" | Loads `docs-freshness-audit` and proposes update, delete or ADR dispositions. |
| "Find existing solutions before we build" | Loads `check-existing` and surfaces libraries and packages that already solve the feature. |
| "Start this issue in a worktree" | Loads `worktree-workflow` and sets up a branch, environment and handoff to PR. |
| "Speed up my slow SQLAlchemy queries" | Loads `sqlalchemy-query-patterns` and applies N+1 fixes and index design. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/nextaltair/altairs-agent-dev-kit/main/skills/goal-prompt-crafter/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/nextaltair/altairs-agent-dev-kit/main/skills/worktree-workflow/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| goal-prompt-crafter | Pass | Pass | Warn |
| prompt-optimizer | Pass | Pass | Pass |
| skill-creator | Pass | Pass | Pass |
| qa-expert | Warn | Pass | Pass |
| claude-md-progressive-disclosurer | Fail | Pass | Fail |
| github-ops | Pass | Pass | Pass |
| docs-freshness-audit | Pass | Pass | Pass |
| check-existing | Pass | Pass | Warn |
| lazy-import-refactor | Pass | Pass | Pass |
| pr-maintainer | Pass | Pass | Warn |
| pr-autoloop | Pass | Pass | Warn |
| pytest-qt-bdd | Pass | Pass | Pass |
| okf-bundle | Pass | Pass | Pass |
| sqlalchemy-query-patterns | Pass | Pass | Pass |
| interface-design | Pass | Pass | Pass |
| worktree-workflow | Pass | Pass | Warn |
| issue-to-merge | Pass | Pass | Warn |
| issue-create | Pass | Pass | Warn |

The sample covers all 18 indexed listings, with 44 Pass, 8 Warn and 2 Fail across the three scanners. The two Fail cells are both on claude-md-progressive-disclosurer (Gen Agent Trust Hub and Snyk); the Warn cells are spread across nine skills.

## Limitations

- Snapshot data, verified 2026-12-29: 1,618 combined installs across 18 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-12-17. Counts drift over time.
- The repository has no LICENSE file, so redistribution terms are unpinned; treat it as your own review before bundling.
- The repository README and kit metadata are written in Japanese; the skills themselves are instruction text with English triggers.
- Two indexed listings (claude-md-progressive-disclosurer and github-ops) carry install counts and security verdicts but no longer have directories in the current tree; their descriptions were recovered from the commit before removal.
- The install path is a Python CLI, not a single npx command; Windows and macOS/Linux each have their own spelling of the same steps.

## Related

- [Claude Codex Settings - Configs, Plugins and Hooks Setup](/hermes/skills/catalog/claude-codex-settings-setup)
- [Prompt Engineering Skill - CodeAlive AI Setup](/hermes/skills/catalog/codealive-ai-prompt-engineering-skill-setup)
- [somasays Skill Creator - Claude Skills Setup](/hermes/skills/catalog/somasays-skill-creator-setup)
- [Agent Skill Creator - Skill Generation and Templating Setup](/hermes/skills/catalog/agent-skill-creator-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with `--scope global` for shared parts and `--scope project` for stack-specific parts; keep the two separate.
- Use `--dry-run` before a real install to see exactly which files the CLI will write.
- Pair `pr-maintainer` (policy) with `pr-autoloop` (re-polling loop); the loop reschedules itself without a human.
- Run `agent_kit.py status` after install to catch drift between the kit and your repo.
- Run `scripts/check_config_consistency.py` and `scripts/lint_skills.py` after customizing rules to catch wiring drift.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
