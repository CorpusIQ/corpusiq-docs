---
title: "OpenClaw Mission Control - Agent Task Board Setup"
description: "0xindiebruh/openclaw-mission-control-skill: 0.4K combined installs across 2 listings; a Kanban task board for coordinating OpenClaw agent teams."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/0xindiebruh-openclaw-mission-control-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "agent orchestration", "multi-agent", "task board"]
---

# OpenClaw Mission Control - Setup Guide

**Source:** [0xindiebruh/openclaw-mission-control-skill](https://www.skills.sh/0xindiebruh/openclaw-mission-control-skill) via skills.sh - 0.4K combined installs across 2 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-02-07, a single root SKILL.md plus an examples/ folder with agent SOUL and HEARTBEAT templates, 5 files.
**Category:** Agent orchestration (multi-agent Kanban task board / mission control)
**Quality Tier:** 🟢 Green. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 0 Warn, 0 Fail.

Mission Control is a skill for coordinating a team of AI agents through a Kanban-style task board with an HTTP API and local JSON storage. A Team Lead creates and assigns tasks and reviews completed work, while Worker Agents poll for tasks via heartbeat, execute them, log progress and deliver files. The board runs at `http://localhost:8080`, and all data lives in local JSON files with no external database.

The repository ships one SKILL.md whose name field is `openclaw-mission-control`; the shorter `mission-control` listing is the same board indexed under a second name. Example agent templates (a SOUL file and lead and worker HEARTBEAT files) live under `examples/`.

## Installation

The repository has no README, so it carries no `npx skills add` line. The skills.sh listing command is `npx skills add 0xindiebruh/openclaw-mission-control-skill`. The SKILL.md documents a manual setup: clone the Mission Control board, install dependencies, and start the server.

```bash
git clone https://github.com/0xindiebruh/openclaw-mission-control.git
cd mission-control
npm install
npm run dev
```

Seed the agent records from the configuration on first run, then define each agent in `~/.openclaw/config.json` with its own workspace, agent directory and heartbeat interval:

```bash
curl -X POST http://localhost:8080/api/seed
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| openclaw-mission-control | 372 | Coordinate a team of AI agents through a Kanban task board, with a Team Lead assigning work and Worker Agents polling via heartbeat, stored in local JSON. |
| mission-control | 1 | The same board indexed under a shorter name; the repository ships a single SKILL.md whose name field is openclaw-mission-control. |

No indexed listings fall below the table cutoff; all 2 appear above.

## Why This Matters for Hermes Agents

Running several agents that share work needs a handoff mechanism, and a shared task board is the simplest one: a Team Lead posts tasks, Worker Agents claim them on a heartbeat and log progress, and the Lead approves the result. This skill gives a Hermes agent the exact REST endpoints and lifecycle for that loop, from `backlog` through `todo`, `in_progress`, `review` and `done`. Because state lives in local JSON files and each agent gets its own workspace, the setup stays inspectable and safe to back up. Builders who orchestrate agent fleets can use it as the coordination layer under an OpenClaw multi-agent config without an external service.

## Usage

| You say | What happens |
|---|---|
| "Create a task for the writer agent" | Posts a task to the board with a title, description, priority and assignee via the HTTP API. |
| "What work is assigned to me?" | Loads the skill and queries the tasks for the calling agent's ID. |
| "Pick up and start my next task" | Marks the task picked and logs progress as the agent works. |
| "Deliver my finished report" | Completes the task, attaching deliverable file paths, and moves it to review. |
| "Did anyone mention me?" | Checks the board for unread @mentions and marks them read. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/0xindiebruh/openclaw-mission-control-skill/main/SKILL.md | head -8
```

The SKILL.md also documents the full task API, including the pick, log and complete endpoints a Worker Agent uses.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| openclaw-mission-control | Pass | Pass | Pass |
| mission-control | None | Pass | None |

openclaw-mission-control passes all three scanners. The mission-control row carries None for the Gen Agent Trust Hub and Snyk, so only Socket reported a verdict for it. Across the two sampled rows that is 4 Pass, 0 Warn and 0 Fail. Re-check the skills.sh security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-29: 373 combined installs across 2 indexed listings; 0 GitHub stars; MIT; last pushed 2026-02-07. Counts drift over time.
- The repository has not been pushed since early 2026, so treat the skill as lightly maintained.
- The board stores all state in local JSON files, which is simple but has no authentication or multi-user isolation by default.
- The README is absent from the repository and returns 404 at the repository root, so the SKILL.md is the only documentation.
- The two listings point at one skill file; the shorter name carries a separate install count.

## Related

- [Paperclip Skills - AI Agent Orchestration Setup](/hermes/skills/catalog/paperclipai-paperclip-setup)
- [Kanban Markdown - Markdown Kanban Board Setup](/hermes/skills/catalog/lachyfs-kanban-skill-setup)
- [Kanban Orchestrator - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/kanban-orchestrator-setup)
- [MassGen - Multi-Agent Scaling System Setup](/hermes/skills/catalog/massgen-massgen-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the default 15-minute heartbeat for worker agents; shorter intervals just add polling noise.
- Have agents work urgent, high, medium, low in that order when claiming tasks.
- Record every modified file path in the task deliverable list so the Lead can review the actual output.
- Back up the data directory, since the whole board state lives in it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
