---
title: "JARVIS Mission Control - OpenClaw Agent Orchestration Setup"
description: "asif2bd/jarvis-mission-control-openclaw: 0.3K combined installs across 2 listings; a Git-based multi-agent orchestration system for OpenClaw."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/asif2bd-jarvis-mission-control-openclaw-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "multi-agent", "orchestration", "openclaw", "mission control"]
---

# JARVIS Mission Control - Setup Guide

**Source:** [asif2bd/jarvis-mission-control-openclaw](https://www.skills.sh/asif2bd/jarvis-mission-control-openclaw) via skills.sh - 0.3K combined installs across 2 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 44 stars, Apache-2.0 license, `main` branch, last pushed 2026-11-11, a root `SKILL.md` plus `skill/SKILL.md` (the ClawHub package) and a `skills/` directory of modular reference files (214 files).
**Category:** Agent orchestration / multi-agent operations
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 2 Pass, 2 Warn, 2 Fail.

JARVIS Mission Control for OpenClaw is a Git-based, open-source command center from Asif2BD for managing AI agents and human collaborators, built around MissionDeck.ai. Fork it, give it to an agent, and it stands up a Kanban board, real-time chat, task queues, agent profiles, and a dashboard, with file-based JSON state under `.mission-control/`.

The skill layer is instruction-only: the root SKILL.md frames itself as a no-code-execution skill that directs the agent to fork the repo, start the server, and open the dashboard, with no cloud account required. A second listing, free-mission-control, is the free self-hosted edition of the same hub.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add asif2bd/jarvis-mission-control-openclaw
```

The README's setup is fork-and-run. Self-hosted:

```bash
git clone https://github.com/YOUR-USERNAME/JARVIS-Mission-Control-OpenClaw.git
cd JARVIS-Mission-Control-OpenClaw
./scripts/init-mission-control.sh
cd server && npm install && npm start
```

Then open http://localhost:3000. Cloud users instead fork the repo and connect with `./scripts/connect-missiondeck.sh --api-key YOUR_KEY` to get a hosted dashboard at missiondeck.ai. Node.js 18+ and Git are required.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| jarvis-mission-control | 313 | Self-hosted AI agent coordination hub: Kanban board, WebSocket updates, team chat, agent SOUL editor, Claude Code session tracking, GitHub Issues sync. |
| free-mission-control | 6 | The free, self-hosted edition of the same coordination hub; no cloud account required, all code runs on your server. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Multi-agent coordination needs a shared substrate: a place to register agents, assign tasks, and watch state change without polling a database. JARVIS Mission Control provides that as a Git-versioned directory of JSON files plus a Node server that pushes changes to dashboards over WebSocket, so the whole system is inspectable and branchable like code.

For a builder running several agents, the practical pieces are the file-based database (no database server to run), the mc CLI for task lifecycle from a terminal, and the auto-discovery of OpenClaw and Claude Code sessions. The skill is instruction-only, which matters: the agent is told to fork and run the repo, not to execute arbitrary code itself.

The self-hosted, no-cloud-account path is the differentiator. MissionDeck's hosted dashboard and one-click deployment are optional; the free listing keeps everything on your own server, which is the right default for anyone who does not want agent state leaving their machine.

## Usage

| You say | What happens |
|---|---|
| "Set up a multi-agent task board" | The skill forks the repo, runs init-mission-control.sh, and opens the dashboard. |
| "Track my Claude Code sessions" | The server auto-discovers ~/.claude/projects sessions every 60 seconds. |
| "Sync GitHub issues into tasks" | GitHub Issues sync creates task cards from open issues, idempotent by issue number. |
| "Create a task from the terminal" | Uses the mc CLI, for example mc task:create, to manage the task lifecycle. |
| "Notify me on Telegram when a task completes" | Uses mc notify or the Telegram bridge integration. |
| "Self-host without a cloud account" | Uses the free-mission-control path and the self-hosted server mode. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Asif2BD/JARVIS-Mission-Control-OpenClaw/main/SKILL.md | head -12
```

The repo also carries a `skill/SKILL.md` (the ClawHub package) and a `skills/` directory of modular reference files; the root SKILL.md is the main entry point.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| jarvis-mission-control | Fail | Warn | Warn |
| free-mission-control | Pass | Pass | Fail |

The sample covers both indexed listings. jarvis-mission-control carries a Gen Agent Trust Hub Fail with Socket and Snyk Warns, while free-mission-control passes the Trust Hub and Socket but carries a Snyk Fail. The root SKILL.md declares itself instruction-only with no code execution and cites a security audit; review SECURITY.md before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 319 combined installs across 2 indexed listings; 44 GitHub stars; Apache-2.0 license; last pushed 2026-11-11. Counts drift over time.
- The skills.sh index lists free-mission-control, which has no counterpart directory in the current tree; it is grounded as the free self-hosted edition.
- jarvis-mission-control carries a Gen Agent Trust Hub Fail; re-check the security pages before production use.
- The skill is instruction-only, but the repo contains a full Node.js server; self-hosting means running that code on your machine.
- MissionDeck cloud features (one-click deploy, hosted dashboard) require an account and API key.

## Related

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read CLAUDE.md first; the README says agents should read it to learn how the system works.
- Fork before you clone; this is a template repository meant to be made your own.
- Use `./scripts/init-mission-control.sh --production` for a clean start without demo data.
- Commit the `.mission-control/` directory; the file-based database is Git-versioned state.
- Start self-hosted with `cd server && npm install && npm start`, then open http://localhost:3000.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
