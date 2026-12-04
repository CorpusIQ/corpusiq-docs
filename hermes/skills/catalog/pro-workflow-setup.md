---
title: "Pro Workflow - Developer Workflow Suite Setup"
description: "rohitg00/pro-workflow: 7,873 combined installs across 40 indexed listings; a developer workflow suite for smart commits, worktrees and review."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pro-workflow-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "developer workflow", "git", "context engineering"]
---

# rohitg00 - Setup Guide

**Source:** [rohitg00/pro-workflow](https://www.skills.sh/rohitg00/pro-workflow) via skills.sh - 7,873 combined installs across 40 indexed listings; first seen 2026-12-04 (Dec 4, 2026 morning sweep)

**GitHub:** [rohitg00/pro-workflow](https://github.com/rohitg00/pro-workflow), 2,975 stars, MIT license (README badge; no LICENSE file in the tree), branch main, last pushed 2026-09-29, not archived. 41 SKILL.md files under skills/<name>/, plus agents/, commands/, scripts/ hook scripts, references/ and a TypeScript/SQLite src/ layer.

**Category:** Developer workflow - self-correcting memory, smart commits, parallel worktrees and review.

**Quality Tier:** 🟡 Yellow. 10 of 40 skills sampled: 27 Pass, 3 Warn, 0 Fail verdicts across the three scanners. Socket and Snyk returned Warn on pro-workflow, and Gen Agent Trust Hub returned Warn on replay-learnings.

A developer workflow suite for AI coding agents, distributed as a Claude Code plugin plus a skills add bundle that works across 32+ agents. The README's core claim is self-correcting memory: corrections become rules in a single SQLite store with an FTS5 index, auto-loaded on session start, so the agent stops repeating the same mistakes; on top of that sit a knowledge plane (persistent research wikis) and a set of quality gates (hooks).

The credible mechanism is deterministic and local: the store is a SQLite file under ~/.pro-workflow/data.db, learnings and wiki pages are FTS5-searchable on disk, and the guards (conventional commit validation, secret scan, git blast radius) run as deterministic hooks before commits and destructive operations. The tree ships 41 skills, 8 agents, 23 commands and 33 hook scripts across 22 events; the highest-value slice for a developer is the commit, spec and review loop, where smart-commit runs quality gates and writes a conventional commit, parallel-worktrees sets up git worktrees for zero dead time, and orchestrate drives a research, plan, implement, review flow with validation gates.

## Installation

```bash
# Claude Code plugin marketplace (native)
/plugin marketplace add rohitg00/pro-workflow
/plugin install pro-workflow@pro-workflow

# Any other agent via the skills CLI
npx skills add rohitg00/pro-workflow
skills sync
```

The README says to use the owner/repo form (rohitg00/pro-workflow) rather than the bare name, because skills add resolves providers from owner/repo. After install, run /doctor to confirm the SQLite store, hooks and skills load.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| token-efficiency | 308 | Cut token waste via anti-sycophancy rules, tool-call budgets and read-before-write enforcement. |
| pro-workflow | 242 | Core workflow system: orchestration patterns, 18 hook events, 8 agents, cross-agent support. |
| deslop | 240 | Strip AI-generated slop, boilerplate and over-engineering from the current branch diff. |
| wrap-up | 239 | End-of-session ritual: audit changes, run quality checks, capture learnings, write a summary. |
| context-optimizer | 235 | Reduce context usage when sessions feel slow or the budget runs low. |
| smart-commit | 222 | Run quality gates, review staged changes, write a well-crafted conventional commit. |
| learn-rule | 222 | Capture a correction as a persistent learning rule for future sessions. |
| session-handoff | 221 | Write a structured handoff document to resume work later. |
| compact-guard | 220 | Save task state before compaction and restore it after. |
| replay-learnings | 212 | Surface past learnings relevant to the current task before starting work. |
| insights | 212 | Session analytics, correction trends and productivity. |
| llm-council | 210 | Multi-provider three-phase deliberation; the transcript persists as a wiki page. |

The table lists the top 12 by installs; the other 28 indexed skills (parallel-worktrees, cost-tracker, mcp-audit, orchestrate, the wiki-* family, tdd and more) ship in the same bundle.

## Why This Matters for Hermes Agents

This suite matters to a Hermes agent because it attacks the two costs that make a long-running coding agent drift: repeated corrections and repeated context. learn-rule turns a one-line correction into a persistent rule the agent reloads at every session start, and wrap-up and session-handoff make the end of a session an explicit checkpoint instead of a lost context window. The commit and review lane is the most directly portable: smart-commit runs deterministic gates and emits a conventional commit message, and parallel-worktrees gives a Hermes agent a way to hold several isolated git worktrees so parallel work does not dead-lock on one checkout. The quality gates are the verifiable property: secret-scan, commit-validate and git-blast-radius run as hooks before writes and commits, so a destructive or sloppy action is blocked before it lands rather than caught later. The whole store is a local SQLite file plus on-disk wikis, so learnings and research persist without a vendor account, and BM25 search is the default retrieval. For a Hermes operator the realistic payoff is removing the repeated manual step of re-explaining conventions every session and re-reading unchanged files, because the learned rules and the reread-tracker already encode them.

## Usage

| You say | What happens |
|---|---|
| "Remember this: don't mock the database in tests" | learn-rule captures the correction as a rule, stored in SQLite and reloaded next session. |
| "Commit my changes" | smart-commit runs quality gates, reviews the staged diff, and writes a conventional commit. |
| "Set up parallel worktrees for this feature" | parallel-worktrees creates git worktrees so several sessions can work without dead time. |
| "Wrap up for the day" | wrap-up audits changes, runs quality checks, captures learnings, and writes a session summary. |
| "Plan and build this feature" | orchestrate runs research, plan, implement and review phases with validation gates between them. |
| "Research this topic and keep it" | wiki-builder spins up an FTS5 wiki, and wiki-research-loop grows it within a budget cap. |

## Verification

```bash
npx skills add rohitg00/pro-workflow
skills sync
# inside Claude Code, /doctor confirms the SQLite store, hooks and skills load

curl -sL -o /dev/null -w "%{http_code}\n" \
  https://raw.githubusercontent.com/rohitg00/pro-workflow/main/skills/smart-commit/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| token-efficiency | Pass | Pass | Pass |
| pro-workflow | Pass | Warn | Warn |
| deslop | Pass | Pass | Pass |
| wrap-up | Pass | Pass | Pass |
| context-optimizer | Pass | Pass | Pass |
| smart-commit | Pass | Pass | Pass |
| learn-rule | Pass | Pass | Pass |
| session-handoff | Pass | Pass | Pass |
| compact-guard | Pass | Pass | Pass |
| replay-learnings | Warn | Pass | Pass |

Across the 30 sampled cells there are 27 Pass, 3 Warn and 0 Fail verdicts; the Warn cells are isolated to pro-workflow (Socket, Snyk) and replay-learnings (Gen Agent Trust Hub).

## Limitations

- Snapshot data, verified 2026-12-04: 7,873 combined installs across 40 indexed listings; 2,975 GitHub stars; MIT license per the README badge (no LICENSE file in the tree); last pushed 2026-09-29. Counts drift over time.
- The tree ships 41 SKILL.md files, but skills.sh indexes 40 listings; module-map is in the tree and not in the index.
- Standalone CLI users must supply PRO_WORKFLOW_* variables for API-backed features such as embeddings, council and survey; local BM25 search and deterministic guards need no credentials.
- The SQLite components need a build step; if /doctor reports KB missing, run npm install and npm run build in the plugin directory.
- Hook-driven quality gates run on PreToolUse events, so they fire only where the hooks are installed and wired.

## Related

- [Matt Pocock Agent Workflow Suite - 20-Skill Setup Guide](/hermes/skills/catalog/mattpocock-agent-workflow-suite-setup) - another developer workflow suite with a similar commit and review loop.
- [Context Engineering Kit - Prompt and MCP Setup](/hermes/skills/catalog/context-engineering-kit-setup) - the same context-engineering discipline.
- [NicePkg AI Workflow - Prebuilt Skill Library Setup](/hermes/skills/catalog/nicepkg-ai-workflow-setup) - a prebuilt skill library for AI-driven development.

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install via the plugin marketplace on Claude Code for the full hook wiring; the npx skills add path installs skills and commands but you must run skills sync after.
- Run /doctor immediately after install; if it reports KB missing, the SQLite build step was skipped, so run npm install and npm run build in the plugin directory.
- Start with /learn-rule and /smart-commit; they are the two highest-leverage commands and need no API credentials.
- Keep API-backed features (wiki embed, llm-council, survey) off until needed; local BM25, learnings and deterministic guards run with no credentials.
- To halt every auto loop, touch ~/.pro-workflow/STOP; it is the kill switch for the wiki research loop.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
