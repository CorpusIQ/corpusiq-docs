---
title: "Duyet Plugins - Codex and Claude Code Plugin Suite"
description: "duyet/codex-claude-plugins: 2.3K combined installs across 69 listings; Codex and Claude Code plugins for agent workflows and git automation."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/duyet-codex-claude-plugins-setup/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "codex", "plugins"]
---

# Duyet Plugins - Setup Guide

**Source:** [duyet/codex-claude-plugins](https://www.skills.sh/duyet/codex-claude-plugins) via skills.sh - 2.3K combined installs across 69 indexed listings; first seen December 8, 2026 (Dec 8 morning sweep)

**GitHub:** [duyet/codex-claude-plugins](https://github.com/duyet/codex-claude-plugins), 16 stars, no LICENSE file, branch master, last pushed 2026-12-04, not archived. Skills live under `<plugin>/skills/<name>/SKILL.md` in per-plugin directories (team-agents, frontend-design, build-ios-apps, build-macos-apps, agent-loop and others); each plugin ships its own plugin.json manifest for Claude Code, Codex, Cursor, Grok Build, and Grok Bot, plus commands/, agents/, and assets/ directories.

**Category:** Agent workflows, git automation, and developer skills packaged once for Claude Code, Codex, Cursor, Grok Build, Grok Bot, and the skills.sh CLI.

**Quality Tier:** 🟡 Yellow. 30 Pass, 0 Warn, 0 Fail across 10 sampled skills; the repo ships no LICENSE file.

duyet/codex-claude-plugins is a personal plugin collection from developer Duyet that packages agent workflows, git automation, and developer skills once for Claude Code, Codex, Cursor, Grok Build, Grok Bot, and the skills.sh CLI. The README documents 21 plugins (team-agents, commit, frontend-design, interview, statusline, orchestration, github, fix, clickhouse, prompt-engineering, chmonitor, unsloth-training, good-html, anyrouter, sag-notify, build-macos-apps, build-ios-apps, agent-loop, kb, okf, and command-code), each in its own top-level directory with a skills/ folder and per-tool plugin manifests.

The skills.sh index counts 69 listings, but install volume is sharply concentrated: react-nextjs-patterns carries 1,081 of the 2,294 combined installs, and every other listing sits at 54 or fewer. This is a personal plugin collection, not a community-vetted suite, so the long tail of low-install skills should be treated accordingly.

## Installation

The README documents three install paths. Any agent that supports skills.sh:

```bash
npx skills add duyet/codex-claude-plugins
```

Claude Code, as a plugin marketplace:

```bash
/plugin marketplace add duyet/codex-claude-plugins
/plugin install <plugin-name>@duyet-claude-plugins
```

Grok Build and Grok Bot:

```bash
grok plugin marketplace add duyet/codex-claude-plugins
grok plugin install <plugin-name> --trust
```

Cursor adds `duyet/codex-claude-plugins` as a plugin marketplace, and Codex clones the repo and adds the local marketplace at `.agents/plugins/marketplace.json`.

## What It Provides

17 of the 69 indexed listings sit at or above 20 installs. Seven of those carry an indexed description (the team-agents skills, frontend-design, and orchestration); the remaining Use For cells are name-level glosses, and several names (transparency, task-loop, engineering-discipline, team-coordination, clickhouse-best-practices) have no matching directory in the current tree. Install counts fall off sharply after the first row.

| Skill | Installs | Use For |
|---|---|---|
| react-nextjs-patterns | 1,081 | React and Next.js App Router conventions for components, pages, data fetching, caching, and Server Actions. |
| backend-api-patterns | 54 | Rules for designing and implementing HTTP APIs and backend services: endpoints, auth, database access, caching, background work. |
| quality-gates | 51 | Concrete checks to run before calling work done, with rules for reporting results honestly. |
| frontend-design | 48 | Distinctive, production-grade frontend interfaces that avoid generic AI-looking design. |
| orchestration | 40 | Split large work into parallel subagent lanes, verify each result, and synthesize one answer. |
| typescript-patterns | 36 | TypeScript typing rules and anti-patterns for type safety, error handling, and module structure. |
| transparency | 36 | Transparency rules for reporting agent work. |
| task-loop | 35 | A loop for running and reviewing agent tasks. |
| engineering-discipline | 35 | Engineering discipline conventions for agent work. |
| task-decomposition | 33 | Rules for splitting a large task into independent units for parallel workers. |
| gemini-prompting | 33 | Prompting guidance and per-model deltas for Gemini. |
| team-coordination | 27 | Coordination rules for multi-agent team workflows. |
| claude-prompting | 26 | Prompting guidance and per-model deltas for Claude. |
| grok-prompting | 25 | Prompting guidance and per-model deltas for Grok. |
| interview | 22 | Interview the user to clarify requirements, then write a spec. |
| good-html | 22 | Dense, interactive, self-contained HTML artifacts and reviews. |
| clickhouse-best-practices | 20 | ClickHouse review rules for schemas, queries, and inserts. |

The remaining 52 indexed listings range from 3 to 19 installs.

## Why This Matters for Hermes Agents

This repo is a worked example of packaging one set of skills for five different agents at once: a single plugin directory carries a skills/ folder plus a plugin.json manifest for Claude Code, Codex, Cursor, Grok Build, and Grok Bot, so a skill stays in sync across tools. The most transferable part for builders is the team-agents plugin, which bundles leader, senior, and junior engineer agent definitions with React, TypeScript, backend, and quality-gate skills for parallel work. The quality-gates and orchestration skills encode a concrete discipline for splitting large work into lanes and verifying each result before merging. The agent-loop plugin demonstrates unattended repo maintenance: triaging issues and PRs, dispatching fixes to parallel subagents, and reporting on a schedule. The main caveat is maturity: this is a personal collection with a long tail of low-install skills and no top-level license, so individual skills are starting points rather than established standards.

## Usage

| You say | What happens |
|---|---|
| Review this Next.js page for App Router conventions | react-nextjs-patterns checks components, data fetching, caching, and Server Actions against its conventions. |
| Split this feature into parallel work | orchestration splits the work into lanes, runs parallel subagents, and synthesizes one answer. |
| What should I check before opening this PR | quality-gates runs the pre-handoff checks and reports results honestly. |
| Interview me to pin down requirements | interview asks clarifying questions, then writes a spec. |
| Review this ClickHouse schema and query | clickhouse-best-practices applies schema, query, and insert review rules. |
| Give me Gemini-specific prompting advice | gemini-prompting applies Gemini-specific prompting guidance. |
| Turn this into a self-contained HTML report | good-html produces dense, interactive, self-contained HTML artifacts. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/duyet/codex-claude-plugins/master/README.md | head -40
curl -sL https://raw.githubusercontent.com/duyet/codex-claude-plugins/master/team-agents/skills/react-nextjs-patterns/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/duyet/codex-claude-plugins
```

The README, the react-nextjs-patterns SKILL.md (branch master, under team-agents/skills/), and the skills.sh source page all resolve; both raw paths and the source page return 200.

## Security

skills.sh verdicts for sampled skills (verified December 8, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| react-nextjs-patterns | Pass | Pass | Pass |
| backend-api-patterns | Pass | Pass | Pass |
| quality-gates | Pass | Pass | Pass |
| frontend-design | Pass | Pass | Pass |
| orchestration | Pass | Pass | Pass |
| typescript-patterns | Pass | Pass | Pass |
| transparency | Pass | Pass | Pass |
| task-loop | Pass | Pass | Pass |
| engineering-discipline | Pass | Pass | Pass |
| task-decomposition | Pass | Pass | Pass |

All 10 sampled skills pass all three scanners (30 Pass cells); none carries a Warn or Fail. Only 10 of the 69 listings were sampled.

## Limitations

- Snapshot data, verified December 8, 2026: 2,294 combined installs across 69 indexed listings; 16 GitHub stars; no LICENSE file; last pushed 2026-12-04. Counts drift over time.
- Install volume is sharply concentrated: react-nextjs-patterns (1,081 installs) is nearly half the total, and the 52-listing tail spans 3 to 19 installs.
- The repo ships no top-level LICENSE file even though the README's License section says MIT; per-plugin LICENSE files exist only under anyrouter/ and chmonitor/. Treat the collection as unlicensed.
- The install index outruns the tree: several indexed names (transparency, task-loop, engineering-discipline, team-coordination, clickhouse-best-practices) have no matching directory, and the prompt-engineering plugin ships a single consolidated skill where the index lists gemini-prompting, claude-prompting, and grok-prompting separately.
- This is a personal plugin collection (16 stars, one maintainer); the long tail reflects personal tooling, not community validation.
- Only 10 of 69 listings carry a skills.sh security verdict; the rest are unscanned.

## Related

- [Majestic Marketplace - Archived Plugin Collection Setup](/hermes/skills/catalog/majestic-marketplace-setup)
- [Fusengine Claude Plugins - PHP and JS Plugin Suite Setup](/hermes/skills/catalog/fusengine-claude-plugins-setup)
- [SuperClaude Skills - Claude Code Persona Suite Setup](/hermes/skills/catalog/tony363-superclaude-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use `npx skills add duyet/codex-claude-plugins` when you only need the skills; use the per-tool marketplace commands when you want slash commands and agent definitions too.
- Start with the team-agents plugin: it bundles the highest-install skill (react-nextjs-patterns) with backend, TypeScript, and quality-gate skills plus leader, senior, and junior agent definitions.
- Pair orchestration with quality-gates so parallel lanes are verified before results are merged.
- Confirm a skill still exists in the current tree before relying on it; the index lists several names with no matching directory.
- Treat the repo as unlicensed (no top-level LICENSE file) and review per-skill content before production use.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
