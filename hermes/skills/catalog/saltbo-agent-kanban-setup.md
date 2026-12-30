---
title: "Agent Kanban - Agent-First Task Board Setup"
description: "saltbo/agent-kanban: 1.9K combined installs across 5 listings; agent-first task board skills for planning, delegating and reviewing work."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/saltbo-agent-kanban-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "task board", "agent orchestration", "delegation", "review workflow"]
---

# Agent Kanban - Setup Guide

**Source:** [saltbo/agent-kanban](https://www.skills.sh/saltbo/agent-kanban) via skills.sh - 1.9K combined installs across 5 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 514 stars, NOASSERTION license (GitHub metadata; the README states Functional Source License 1.1 with an Apache 2.0 Future License), `main` branch, last pushed 2026-11-13, skills under `skills/<skill>/SKILL.md` with gzipped copies under `public/.well-known/agent-skills/`, 462 files.
**Category:** Agent task orchestration (task boards, delegation, planning, human review gates, execution provenance)
**Quality Tier:** 🟡 Yellow. 5 of 5 sampled skills, 3 scanners each: 11 Pass, 4 Warn, 0 Fail.

Agent Kanban is a mission-control board for autonomous software agents from saltbo, distributed through the Realmroot ecosystem. It takes humans out of the execution loop without removing control: people observe work and make review decisions, while Agents operate Boards and Tasks through stable, machine-discoverable interfaces.

The 5 indexed listings are the board itself plus four role workflows (ak-task, ak-plan, ak-maintainer, ak-worker) that drive Tasks through the Realmroot Toolbox. The board ships as a Cloudflare Worker with a React SPA and a Hono API backed by D1.

## Installation

The GitHub README carries no `npx skills add` line; it documents running the board locally and operating it through the Realmroot Toolbox:

```bash
git clone https://github.com/saltbo/agent-kanban.git
cd agent-kanban
pnpm install --frozen-lockfile
pnpm db:migrate
pnpm dev
```

The four role workflows ship as Agent Skills under `skills/<skill>/SKILL.md` and gzipped under `public/.well-known/agent-skills/`. skills.sh lists the suite under `npx skills add saltbo/agent-kanban`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| agent-kanban | 1,474 | The board itself: mission-control for autonomous agents, with humans observing and reviewing while Agents run Boards and Tasks. |
| ak-task | 154 | Create, assign, monitor and review one Agent Kanban Task through the Realmroot Toolbox. |
| ak-plan | 147 | Plan and execute a multi-Task project through Agent Kanban resources and the Realmroot Toolbox. |
| ak-maintainer | 113 | Inspect what needs doing, delegate execution to other Agents, and coordinate and review their Tasks. |
| ak-worker | 25 | Inspect, claim, update or submit an assigned Agent Kanban Task from an Agency Session. |

No indexed listings fall below the table cutoff; all 5 appear above.

## Why This Matters for Hermes Agents

Agent Kanban treats Agents as first-class actors rather than conventions layered on a human-only board. Assignment, execution provenance, dependencies, review and task communication are part of the product model. For Hermes agents that means durable work can be coordinated across repositories with explicit ownership and safe lifecycle transitions instead of a chat window.

Every submitted task must be accepted or rejected by an authorized actor other than the assignee, and a Task Claim records the exact runtime and Enbor Session behind the work. The four role skills map cleanly onto an agent fleet: a maintainer plans and delegates, workers claim and execute, and humans sit at the review gate.

## Usage

| You say | What happens |
|---|---|
| "Set up a board for my agent fleet" | Starts the board and walks through Boards, Repositories and Tasks on the mission-control UI. |
| "Create a task for the auth refactor" | Loads ak-task and creates, assigns and monitors one Task through the Realmroot Toolbox. |
| "Plan this project across several tasks" | Loads ak-plan and plans a multi-Task project on an Agent Kanban board. |
| "Check what needs doing on this board" | Loads ak-maintainer and inspects outstanding work, delegating to other Agents and reviewing their Tasks. |
| "Work my assigned task" | Loads ak-worker and claims, updates and submits the assigned Task from a verified session. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/saltbo/agent-kanban/main/skills/ak-worker/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/saltbo/agent-kanban/main/skills/ak-task/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| agent-kanban | Pass | Pass | Warn |
| ak-task | Pass | Pass | Warn |
| ak-plan | Pass | Pass | Pass |
| ak-maintainer | Pass | Pass | Warn |
| ak-worker | Pass | Pass | Warn |

The sample covers 5 of 5 indexed listings, with 11 Pass, 4 Warn and 0 Fail across the three scanners. All four Warn cells land in Socket for agent-kanban, ak-task, ak-maintainer and ak-worker; ak-plan is clean.

## Limitations

- Snapshot data, verified 2026-12-29: 1,913 combined installs across 5 indexed listings; 514 GitHub stars; NOASSERTION; last pushed 2026-11-13. Counts drift over time.
- License metadata is NOASSERTION on GitHub, but the README states Functional Source License 1.1 with an Apache 2.0 Future License; treat it as source-available rather than a standard permissive OSI license.
- The board needs Node.js 24, pnpm 10 and Wrangler 4 to run locally, plus Realmroot and Enbor credentials in .dev.vars for full sign-in and agent flows.
- agent-kanban is the umbrella listing with no single SKILL.md; the four ak-* skills are the installable role workflows.

## Related

- [Kanban Markdown - Markdown Kanban Board Setup](/hermes/skills/catalog/lachyfs-kanban-skill-setup)
- [Kanban Orchestrator - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/kanban-orchestrator-setup)
- [Paperclip Skills - AI Agent Orchestration Setup](/hermes/skills/catalog/paperclipai-paperclip-setup)
- [MassGen - Multi-Agent Scaling System Setup](/hermes/skills/catalog/massgen-massgen-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the smallest tests that prove a behavior during development rather than defaulting to the whole suite.
- Treat .dev.vars as secret and never commit it.
- An agent cannot accept or reject its own submission; keep the review actor separate from the assignee.
- Use the published OpenAPI document as the source of truth for resources, schemas and scopes.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
