---
title: "Kdoronin Claude Code Skills - Developer Skills Setup"
description: "kdoronin/claude_code_skills: 0.2K combined installs across 5 listings; developer skills for the Strava API, text-to-SQL and plugin authoring."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kdoronin-claude-code-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "strava api", "text-to-sql", "plugin development"]
---

# Kdoronin Claude Code Skills - Setup Guide

**Source:** [kdoronin/claude_code_skills](https://www.skills.sh/kdoronin/claude_code_skills) via skills.sh - 0.2K combined installs across 5 indexed listings; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 26 stars, no LICENSE file, `main` branch, last pushed 2026-03-20, one skill per top-level folder (`<skill>/SKILL.md` with references and scripts), 50 files.
**Category:** Developer productivity skills (Strava API, text-to-SQL, plugin authoring, skill orchestration and project bootstrapping)
**Quality Tier:** 🟠 Orange. 5 of 5 sampled skills, 3 scanners each: 14 Pass, 0 Warn, 1 Fail.

kdoronin/claude_code_skills is a small, focused set of developer skills for Claude Code. Each skill is a top-level folder with a SKILL.md plus references and scripts, and the five listings cover a spread of real jobs: talking to the Strava API, natural-language SQL, authoring Claude Code plugins, orchestrating other skills, and bootstrapping an AI-ready project.

The repo has no root README; the only documentation lives in each skill's own SKILL.md and the plugin-creator README. The Strava skill carries production-grade secret handling: it stores API credentials in the system keychain, not where an agent can read them.

## Installation

No root README exists, so install commands come from the skills themselves. The plugin-creator README documents the copy-to-skills-directory path, which applies to every skill in the repo:

```bash
cp -r plugin-creator/ ~/.claude/skills/
```

The skills.sh listing command is:

```bash
npx skills add kdoronin/claude_code_skills
```

Each skill is a self-contained folder; copy the folder you need into your agent's skills directory. The project-agent-bootstrap skill also ships a bootstrap script (`python3 ./project-agent-bootstrap/scripts/bootstrap_project.py --project-root /path --agent codex`) that writes the agent instruction file and wires local MCP servers.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| strava-api | 201 | Universal Strava API v3 integration for fitness data: activities, athlete profiles, segments, routes, clubs and training stats. |
| text-to-sql | 22 | Set up and use text-to-SQL for SQLite, PostgreSQL, MySQL and MariaDB: project structure, schema extraction and natural-language queries. |
| plugin-creator | 9 | Create production-ready Claude Code plugins from templates: skills, MCP servers, slash commands and full plugins, with init, validate and package scripts. |
| skill-orchestrator | 8 | Orchestrate programming tasks by analysing available Claude Code skills and building an execution plan, manual or delegated. |
| project-agent-bootstrap | 2 | Bootstrap an AI-ready project: write AGENTS.md or CLAUDE.md from a template, wire local MCP servers, and init Git with a checkpoint commit. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

These five skills solve five different but common builder problems, and they are small enough to read before trusting. The Strava skill is the standout: it keeps API credentials in the system keychain so an agent can drive the API without ever seeing a secret, a pattern worth copying for any agent that touches third-party APIs.

The plugin-creator and skill-orchestrator skills are meta-tools: one authors new Claude Code plugins, the other plans work across the skills already installed. For a Hermes builder, both translate to reusable patterns for packaging skills and for routing a multi-step task to the right skills.

## Usage

| You say | What happens |
|---|---|
| "Pull my latest Strava activities" | Loads strava-api, reads credentials from the system keychain and calls Strava API v3. |
| "Query this SQLite file in plain English" | Loads text-to-sql, sets up the project, extracts the schema and converts natural language to SQL. |
| "Create a plugin for my API" | Loads plugin-creator, recommends an architecture and initializes a template with scripts. |
| "Plan this feature across my skills" | Loads skill-orchestrator and builds a step plan assigning skills to each step. |
| "Set up this repo for Claude Code" | Loads project-agent-bootstrap and writes CLAUDE.md plus local MCP config, then inits Git. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/kdoronin/claude_code_skills/main/strava-api/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/kdoronin/claude_code_skills/main/text-to-sql/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| strava-api | Pass | Pass | Pass |
| text-to-sql | Pass | Pass | Fail |
| plugin-creator | Pass | Pass | Pass |
| skill-orchestrator | Pass | Pass | Pass |
| project-agent-bootstrap | Pass | Pass | Pass |

All five listings were sampled, with 14 Pass, 0 Warn and 1 Fail across the three scanners. The single Fail cell is a Snyk flag on text-to-sql; the other four skills are clean across all three scanners.

## Limitations

- Snapshot data, verified 2026-12-25: 242 combined installs across 5 indexed listings; 26 GitHub stars; no LICENSE file; last pushed 2026-03-20. Counts drift over time.
- The repo has no root README and no LICENSE file; the plugin-creator README states MIT, but no LICENSE file is present in the tree, so treat the licensing as unresolved.
- The single Fail verdict sits on text-to-sql, whose scripts run SQL against local databases; review it before pointing it at anything sensitive.
- Last pushed 2026-03-20, so the repo has not seen activity for months.
- The skills are Claude Code oriented; other agents can load the SKILL.md files but the scripts assume a local Python environment.

## Related

- [Agent Architect - Agent System Design Setup](/hermes/skills/catalog/agent-architect-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Automattic Agent Skills - WordPress Development Setup](/hermes/skills/catalog/automattic-agent-skills-setup)
- [Bootstrap Agent Skills - Framework Guidance](/hermes/skills/catalog/bootstrap-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use strava-api as a reference for secret handling: credentials stay in the keychain, never in agent-readable files.
- Run validate_plugin.py before packaging any plugin-creator output.
- For text-to-sql, prefer a local SQLite file first; server databases need a .env with credentials.
- Orchestrate only when a task genuinely spans multiple skills; single-skill tasks are faster routed directly.
- Confirm the skill folder exists in the current tree before installing, since the repo is not actively maintained.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
