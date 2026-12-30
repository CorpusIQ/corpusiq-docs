---
title: "MPI Kanban Skills - Multi-Agent Coordination Setup"
description: "madponyinteractive/mpi-kanban: 0.2K combined installs across 15 listings; multi-agent coordination and kanban workflow skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/madponyinteractive-mpi-kanban-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "multi-agent", "kanban", "coordination"]
---

# MPI Kanban Skills - Setup Guide

**Source:** [madponyinteractive/mpi-kanban](https://www.skills.sh/madponyinteractive/mpi-kanban) via skills.sh - 0.2K combined installs across 15 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-12-05, fifteen workflow skills under `skills/<name>/SKILL.md` plus six enforcement hooks and two read-only agents, 114 files.
**Category:** Multi-agent project coordination and kanban workflow (planning, parallel execution, handoff, close-out)
**Quality Tier:** 🟡 Yellow. 15 of 15 sampled skills, 3 scanners each: 43 Pass, 2 Warn, 0 Fail.

MadPonyInteractive/mpi-kanban is a Claude Code plugin that lets multiple AI agents work side by side on the same project without overwriting each other. Agents share a live coordination state and a JSON task board so one can implement while another reviews, verifies or integrates.

The package bundles fifteen workflow skills from brainstorm through plan, continue, parallel execution, handoff, end-session and cleanup, plus a support library, six enforcement hooks and two read-only agents. Coordination runs through a JSON board at .agents/mpi-kanban/board.json with three fixed columns (To do, Doing, Done) and system-assigned card IDs.

## Installation

```text
/plugin marketplace add MadPonyInteractive/mpi-kanban
/plugin install mpi-kanban@mad-pony-interactive
```

Update with `/plugin update mpi-kanban@mad-pony-interactive`. If upgrading from the pre-1.0 skills pack, remove it first so requests do not match two skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| mpi-create-large-plan | 16 | Create an adaptive, investigation-backed MPI plan for large or uncertain work. |
| mpi-project-refresh | 15 | Maintain an adopted project: audit project knowledge, board and state consistency, rules and migration drift. |
| mpi-init | 15 | Initialize or adopt Mpi-Kanban, creating or migrating the JSON task board and project knowledge. |
| mpi-handoff | 15 | Hand work to a fresh session in under two minutes with a commit, push and paste-ready resume block. |
| mpi-execute-parallel | 15 | Execute a parallel batch with worker sub-agents from ready board cards. |
| mpi-end-session | 15 | Close out finished work: sync rules and docs, resolve validating cards, commit and close the card. |
| mpi-create-plan | 15 | Create a compact or default MPI plan for normal work. |
| mpi-continue | 15 | Continue active work, read one board task, or update one task-card state. |
| mpi-cleanup | 15 | Review and clean MPI artifacts such as old plans, handoffs, archives and closed coordination state. |
| mpi-brief-rule | 15 | Extract Sub-Agent Briefing text from configured project rules or rule bundles. |
| mpi-brainstorm | 15 | Collaboratively explore an idea and design a solution through dialogue before planning. |
| mpi-archive | 15 | Archive completed JSON task-board tasks. |
| mpi-lib | 14 | Shared reference library for card and task-board rules; read directly, not run as a workflow. |
| mpi-nimbalyst-sync | 12 | Removed in the 1.0 release; no SKILL.md in the current tree, though the listing still carries installs. |
| mpi-message | 10 | Send or manage same-filesystem async coordination messages between agents. |

No indexed listings fall below the table cutoff; all 15 appear above.

## Why This Matters for Hermes Agents

Coordinating multiple agents on one codebase usually fails in the gaps between them: two agents editing the same file, a claim nobody enforces, or context lost at session boundaries. This plugin gives a Hermes agent the machinery to make coordination concrete: a JSON board, file-claim locks and a handoff format that preserves state for the next session.

The workflow is opinionated and complete: brainstorm, plan, continue, parallel execution, handoff, end-session and cleanup, each scoped to one job. The brief-before-implement pattern means the agent prints a Next/How/Risk summary and waits for a go, so a wrong approach is caught cheaply.

For builders running fleets of workers, the enforcement hooks matter: guard-card and guard-claim watch edits and writes so a second agent cannot silently clobber a claimed path, and the GPU lease gives cross-session locking for the one resource file claims cannot cover.

## Usage

| You say | What happens |
|---|---|
| "Initialize MPI for this project" | mpi-init creates or migrates the JSON board and sets up project knowledge. |
| "Brainstorm with me" | mpi-brainstorm explores the idea through dialogue and can capture it as a todo card. |
| "Create a plan" | mpi-create-plan writes a compact plan for the normal work. |
| "Run the ready cards" | mpi-execute-parallel dispatches ready cards to up to four workers with a conflict graph. |
| "Create a handoff" | mpi-handoff commits, pushes and prints a paste-ready resume block for a fresh session. |
| "End session" | mpi-end-session closes out: rules, docs, memory, validating cards, commit and card close. |
| "Tell another agent this" | mpi-message sends a same-filesystem async message to a peer. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/madponyinteractive/mpi-kanban/main/skills/mpi-init/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/madponyinteractive/mpi-kanban/main/skills/mpi-continue/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| mpi-create-large-plan | Pass | Pass | Pass |
| mpi-project-refresh | Pass | Pass | Pass |
| mpi-init | Pass | Pass | Pass |
| mpi-handoff | Pass | Pass | Pass |
| mpi-execute-parallel | Pass | Pass | Pass |
| mpi-end-session | Warn | Pass | Pass |
| mpi-create-plan | Pass | Pass | Pass |
| mpi-continue | Pass | Pass | Pass |
| mpi-cleanup | Pass | Pass | Pass |
| mpi-brief-rule | Pass | Pass | Pass |
| mpi-brainstorm | Pass | Pass | Pass |
| mpi-archive | Pass | Pass | Warn |
| mpi-lib | Pass | Pass | Pass |
| mpi-nimbalyst-sync | Pass | Pass | Pass |
| mpi-message | Pass | Pass | Pass |

The sample carries 43 Pass, 2 Warn and 0 Fail across the three scanners; the two Warn cells land in the Gen Agent Trust Hub for mpi-end-session and in Snyk for mpi-archive. The enforcement hooks replace prose rules so destructive operations are blocked with a printed reason rather than left to an agent's discretion.

## Limitations

- Snapshot data, verified 2026-12-29: 217 combined installs across 15 indexed listings; 1 GitHub star; MIT; last pushed 2026-12-05. Counts drift over time.
- mpi-nimbalyst-sync is listed with 12 installs but was removed in the 1.0 release and has no SKILL.md in the current tree.
- Two in-tree skills, mpi-show and mpi-umbrella, are not indexed by skills.sh and so carry no install count here.
- File claims are enforced within one session and its workers, but across two independent Claude Code windows they are advisory only.
- Pre-1.0 installs must be removed first or every request matches two skills.

## Related

- [Paperclip Skills - AI Agent Orchestration Setup](/hermes/skills/catalog/paperclipai-paperclip-setup)
- [MassGen - Multi-Agent Scaling System Setup](/hermes/skills/catalog/massgen-massgen-setup)
- [Agent Teams Lite - Spec-Driven Development Skills Setup](/hermes/skills/catalog/gentleman-programming-agent-teams-lite-setup)
- [Kanban Orchestrator - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/kanban-orchestrator-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the brief and the report; that is the designed two-message rhythm per session.
- Run the board server once and leave it up; it outlives sessions and registers every adopted project.
- Use the bundled `validate_board.py` script to check board consistency before close-out.
- Prefer one session dispatching workers over many windows editing the same repo; cross-window claims are advisory.
- Run mpi-project-refresh, not mpi-init, on a project already adopted into the JSON board.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
