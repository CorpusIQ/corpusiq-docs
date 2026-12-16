---
title: "Claude Code Toolkit - SQLAlchemy, PRD and Hooks Setup"
description: "cfircoo/claude-code-toolkit: 868 combined installs across 20 listings; SQLAlchemy Postgres, PRD, pytest, and workflow skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cfircoo-claude-code-toolkit-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "sqlalchemy", "pytest", "product management"]
---

# Claude Code Toolkit - Setup Guide

**Source:** [cfircoo/claude-code-toolkit](https://www.skills.sh/cfircoo/claude-code-toolkit) via skills.sh - 0.9K combined installs across 20 indexed listings; first seen Dec 15, 2026 (evening sweep)
**GitHub:** 17 stars, MIT license, `main` branch, last pushed 2026-03-28, skills in `skills/<name>/SKILL.md` plus `agents/`, `commands/`, `hooks/`, helper scripts and an interactive installer.
**Category:** Claude Code productivity / agent workflow toolkit
**Quality Tier:** 🟡 Yellow. 20 of 20 sampled skills, 3 scanners each: 56 Pass, 4 Warn, 0 Fail.

`cfircoo/claude-code-toolkit` is a curated collection of skills, agents, slash commands and hooks that copy into `~/.claude/` to extend Claude Code. It spans a wide surface: SQLAlchemy and Postgres database work, pytest testing, PRD generation, project planning, subagent authoring, security hooks and image generation.

The repo ships an interactive `install.sh` that auto-detects macOS or Linux and installs everything by default, with an interactive mode (`-i`) for choosing components individually. Prerequisites are jq, git, uv and coreutils; the installer offers to install missing dependencies.

## Installation

The README's recommended path is the automated installer:

```bash
git clone https://github.com/cfircoo/claude-code-toolkit.git
cd claude-code-toolkit
./install.sh
```

Use `-i` for interactive mode to choose components one by one:

```bash
./install.sh -i
```

Platform-specific installers are also available (`./install-mac.sh` and `./install-linux.sh`). For a manual or selective install, copy the components into `~/.claude/`:

```bash
mkdir -p ~/.claude/{skills,agents,commands,hooks,scripts}
cp -r skills/* ~/.claude/skills/
cp -r agents/* ~/.claude/agents/
cp -r commands/* ~/.claude/commands/
cp -r scripts/* ~/.claude/scripts/
cp hooks.json ~/.claude/hooks.json
cp statusline.sh ~/.claude/statusline.sh
chmod +x ~/.claude/statusline.sh
chmod +x ~/.claude/scripts/*.py
```

Python dependencies are handled by uv (PEP 723 inline metadata), so no pip install is needed.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| sqlalchemy-postgres | 523 | SQLAlchemy 2.0, Pydantic and PostgreSQL database layers, models and migrations. |
| generate-prd | 39 | Product requirements documents through guided discovery questions. |
| pytest-best-practices | 38 | High-quality pytest tests: fixtures, parametrization, mocking and test review. |
| spec-interview | 27 | Interview-driven specification building for new projects and features. |
| create-plans | 22 | Hierarchical, Claude-executable project plans with verification criteria. |
| ralph-orchestrator | 21 | Runs the Ralph autonomous pipeline from spec interview to implementation. |
| create-subagents | 21 | Create, configure and use Claude Code subagents and the Task tool. |
| create-meta-prompts | 21 | Claude-to-Claude pipeline prompts for research, planning and execution stages. |
| git | 20 | Git commit, push and PR workflows with gh CLI and safety protocols. |
| debug-like-expert | 20 | Methodical debugging with evidence gathering and hypothesis testing. |
| damage-control | 20 | Security hooks that block destructive commands and protect sensitive files. |
| ralph-convert-prd | 19 | Converts PRDs to prd.json atomic user stories for Ralph execution. |
| generate-images | 18 | Generate and edit images via Nano Banana (Google Gemini). |
| create-slash-commands | 10 | Authoring custom slash commands (listing has no counterpart in the current skills tree). |
| create-hooks | 10 | Create, configure and debug Claude Code hooks and hook events. |
| file-search | 9 | Fast file and text search, definitions, usages and project structure. |
| create-agent-skills | 9 | Author, audit and manage Claude Code skills and SKILL.md structure. |
| manage-slash-commands | 7 | Manage Claude Code slash commands and YAML command configuration. |
| manage-skills | 7 | Guide to creating and managing skills (README only; no SKILL.md in the current tree). |
| docs-master | 7 | Documentation, README updates, changelogs and code summarization. |

No indexed listings fall below the threshold; all 20 appear above.

## Why This Matters for Hermes Agents

This toolkit is a full agent-authoring suite, not a single capability: it covers the database layer, testing, planning, subagent creation and security hooks in one repo. A Hermes agent working on a Claude Code shaped project gets reusable guidance instead of re-deriving SQLAlchemy 2.0 patterns or pytest fixture conventions each time.

The Ralph pipeline is the notable piece: spec-interview gathers requirements, generate-prd turns them into a PRD, ralph-convert-prd breaks it into atomic stories, and the loop implements story by story with verification commands. That is a concrete pattern for turning an agent into an autonomous implementer with checkpoints.

The damage-control hooks encode a real safety posture: block `rm -rf` and `git reset --hard`, protect `.env` and credential files, and guard protected branches. For builders, the repo is also a reference implementation of the skill format, with `workflows/`, `references/` and `templates/` laid out per skill.

## Usage

| You say | What happens |
|---|---|
| "Set up a SQLAlchemy 2.0 database layer with models" | sqlalchemy-postgres guides model definition, migrations and query patterns against Postgres. |
| "Write tests for this module" | pytest-best-practices applies fixtures, parametrization and mocking patterns. |
| "Create a PRD for this feature" | generate-prd runs guided discovery and produces the requirements document. |
| "Plan this project into phases" | create-plans produces a hierarchical, Claude-executable plan with verification criteria. |
| "Commit and open a PR" | git runs the commit, push and PR workflow through gh CLI. |
| "Run Ralph on this PRD" | Ralph implements the PRD story by story with verification commands. |
| "Block dangerous commands and protect .env" | damage-control installs hooks that guard sensitive files and destructive operations. |

## Verification

Probe before installing. The README and two representative SKILL.md files return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/cfircoo/claude-code-toolkit/main/README.md | head -20
curl -fsSL https://raw.githubusercontent.com/cfircoo/claude-code-toolkit/main/skills/sqlalchemy-postgres/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/cfircoo/claude-code-toolkit/main/skills/create-plans/SKILL.md | head -12
```

Skills live at `skills/<name>/SKILL.md` with `references/`, `templates/` and `workflows/` folders. Two indexed listings (create-slash-commands and manage-skills) have no SKILL.md in the current tree, so confirm a skill exists in the tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| sqlalchemy-postgres | Pass | Pass | Pass |
| generate-prd | Pass | Pass | Pass |
| pytest-best-practices | Pass | Pass | Pass |
| spec-interview | Pass | Pass | Pass |
| create-plans | Pass | Pass | Pass |
| ralph-orchestrator | Warn | Pass | Pass |
| create-subagents | Pass | Pass | Pass |
| create-meta-prompts | Pass | Pass | Warn |
| git | Pass | Pass | Pass |
| debug-like-expert | Pass | Pass | Warn |
| damage-control | Pass | Pass | Pass |
| ralph-convert-prd | Pass | Pass | Pass |
| generate-images | Pass | Pass | Pass |
| create-slash-commands | Pass | Pass | Pass |
| create-hooks | Pass | Pass | Pass |
| file-search | Pass | Pass | Pass |
| create-agent-skills | Warn | Pass | Pass |
| manage-slash-commands | Pass | Pass | Pass |
| manage-skills | Pass | Pass | Pass |
| docs-master | Pass | Pass | Pass |

The sample covers 20 of 20 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 868 combined installs across 20 indexed listings; 17 GitHub stars; MIT; last pushed 2026-03-28. Counts drift over time.
- The repo has not been pushed since 2026-03-28, so the suite is stable but dated relative to current Claude Code releases.
- The install index outruns the tree: create-slash-commands and manage-skills carry install counts but have no SKILL.md in the current tree.
- The installer configures Perplexity and Gemini API keys, so the research agent and image generation need external accounts, and Gemini image generation needs billing enabled.
- The toolkit targets the `~/.claude/` layout, so it is oriented to Claude Code rather than agent-agnostic installs.

## Related

- [Wispbit Skills - Code Review Standards Setup](/hermes/skills/catalog/wispbit-skills-setup)
- [Neon Postgres Skills - Database Design and Performance](/hermes/skills/catalog/neon-postgres-skills-setup)
- [pg-aiguide - Postgres Skills from Timescale](/hermes/skills/catalog/pg-aiguide-setup)
- [Neon AI Development Toolkit - Rules Setup](/hermes/skills/catalog/neondatabase-ai-rules-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `./install.sh -i` once to choose components; the installer backs up `hooks.json` and `settings.json` before writing.
- Start with the sqlalchemy-postgres, pytest-best-practices and git skills; they are the highest-install, most broadly useful pieces.
- Review damage-control's `patterns.yaml` protection levels before enabling hooks, since they can block commands you legitimately need.
- Keep the Ralph loop (spec-interview, generate-prd, ralph-convert-prd) as one pipeline rather than invoking pieces ad hoc.
- The installer merges `settings.json` so existing settings survive; still keep a copy of your own config before a fresh install.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
