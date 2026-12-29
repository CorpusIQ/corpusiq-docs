---
title: "cjh Skills - OpenClaw Agent Skills Collection Setup"
description: "cjhfff/cjh-skills: 0.4K combined installs across 11 listings; an OpenClaw agent skills collection with cognitive memory, web search and deploy tools."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cjhfff-cjh-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "cognitive memory", "openclaw", "web search"]
---

# cjh Skills - Setup Guide

**Source:** [cjhfff/cjh-skills](https://www.skills.sh/cjhfff/cjh-skills) via skills.sh - 0.4K combined installs across 11 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 0 stars, no LICENSE file (the README states MIT but the repository carries no LICENSE file), `main` branch, last pushed 2026-03-01, skills under skills/<name>/SKILL.md with ClawHub origin metadata, 139 files.
**Category:** OpenClaw agent skills (cognitive memory, multi-modal reasoning, search, deploy, self-evolution and productivity)
**Quality Tier:** 🟠 Orange. 11 of 11 sampled skills, 3 scanners each: 19 Pass, 9 Warn, 5 Fail.

cjhfff/cjh-skills is a personal OpenClaw AI agent skills collection covering cognitive memory, any-to-any reasoning (cellcog), free Exa and Tavily search, GitHub file download and Pages deployment, task status, self-evolution, a productivity app and a continuity kernel. Eleven listings are indexed on skills.sh.

Several indexed listing names differ from the repository directory names: tavily maps to skills/tavily-search, capability-evolver to skills/evolver and molt-life-kernel to skills/crustafarian. The README's clone URL points at the cjh666/skills account, while skills.sh and the repository use cjhfff.

## Installation

The README documents ClawHub and a direct clone; it carries no `npx skills add` command. The skills.sh listing installs with the skills CLI:

```bash
clawhub install <skill-name>
git clone https://github.com/cjh666/skills.git
```

Use `npx skills add cjhfff/cjh-skills` to install from the skills.sh listing.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cognitive-memory | 208 | A multi-store memory system with encoding, consolidation, decay and recall for agent memory, knowledge graphs and audit trails. |
| cellcog | 69 | Any-to-any AI for agents: deep reasoning across text, video, images, audio, dashboards and spreadsheets through multi-agent orchestration. |
| web-deploy-github | 43 | Create and deploy single-page static sites to GitHub Pages with GitHub Actions automation. |
| get-tldr | 15 | Return the summary from the get-tldr.com summarize API, formatted but unchanged. |
| exa-web-search-free | 7 | Free AI search via the Exa MCP for news, code examples and company research with no API key. |
| gitload | 5 | Download files or folders from GitHub without cloning the whole repository. |
| tavily | 3 | AI-optimized web search via the Tavily API. |
| task-status | 3 | Send short status updates for long-running tasks, including periodic monitoring every 5 seconds. |
| capability-evolver | 3 | A self-evolution engine that inspects runtime history and applies protocol-constrained improvements. |
| pndr | 2 | Personal productivity app with ideas, tasks, journal, habits, package tracking and lists via MCP. |
| molt-life-kernel | 2 | Agent continuity and cognitive health: persistent memory, crash recovery, audit trails and heartbeat monitoring. |

No indexed listings fall below the table cutoff; all 11 appear above.

## Why This Matters for Hermes Agents

The collection is strongest where agents are weakest: memory and continuity. cognitive-memory and molt-life-kernel add persistent, multi-store memory, audit trails and crash recovery that plain flat-file memory does not have, which matters for agents that live across sessions.

The search and deploy skills (exa-web-search-free, tavily, web-deploy-github, gitload) cover common agent chores with small, single-purpose skills, and capability-evolver is a meta-skill that inspects runtime history to propose improvements.

## Usage

| You say | What happens |
|---|---|
| "Give me memory across sessions" | Loads cognitive-memory and sets up the multi-store memory system with decay and recall. |
| "Research this topic with free search" | Loads exa-web-search-free and returns news, code and company results without an API key. |
| "Deploy a landing page to GitHub Pages" | Loads web-deploy-github and runs init to deployment with Actions automation. |
| "Download just this folder from a repo" | Loads gitload and fetches the files without cloning everything. |
| "Send status updates while this long task runs" | Loads task-status and posts periodic updates. |
| "Inspect and improve your own runtime" | Loads capability-evolver and analyzes history for improvements. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/cjhfff/cjh-skills/main/skills/cognitive-memory/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/cjhfff/cjh-skills/main/skills/tavily-search/SKILL.md | head -8
```

Note the listing name tavily lives in the tavily-search directory; capability-evolver and molt-life-kernel live in evolver and crustafarian respectively.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cognitive-memory | Pass | Warn | Fail |
| cellcog | Pass | Pass | Warn |
| web-deploy-github | Pass | Pass | Pass |
| get-tldr | Pass | Pass | Warn |
| exa-web-search-free | Pass | Pass | Warn |
| gitload | Warn | Pass | Fail |
| tavily | Pass | Pass | Warn |
| task-status | Fail | Pass | Pass |
| capability-evolver | Warn | Fail | Warn |
| pndr | Pass | Pass | Fail |
| molt-life-kernel | Warn | Pass | Pass |

The sample covers 11 of 11 indexed listings, with 19 Pass, 9 Warn and 5 Fail across the three scanners. The five Fail cells land on cognitive-memory, gitload, task-status, capability-evolver and pndr; only web-deploy-github is clean across all three scanners.

## Limitations

- Snapshot data, verified 2026-12-28: 360 combined installs across 11 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-03-01. Counts drift over time.
- The README states MIT but the repository carries no LICENSE file, so the licensing terms are not clearly established.
- Indexed listing names differ from directory names: tavily (tavily-search), capability-evolver (evolver) and molt-life-kernel (crustafarian).
- The README's clone URL points at cjh666/skills while skills.sh uses cjhfff/cjh-skills.
- Several skills need their own keys or dependencies (tavily needs TAVILY_API_KEY; the evolvers write to memory).

## Related

- [Exa Agent Skills - Neural Search API Setup](/hermes/skills/catalog/exa-labs-agent-skills-setup)
- [Superpowers - Agentic Skills Framework & Development](/hermes/skills/catalog/superpowers-setup)
- [AgentMemory Setup - Persistent Memory for Hermes Agents](/hermes/skills/catalog/agentmemory-setup)
- [Memory LanceDB Pro Skill - OpenClaw Memory Plugin Setup](/hermes/skills/catalog/cortexreach-memory-lancedb-pro-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install a single skill by name rather than the whole collection.
- Treat memory skills as infrastructure: set up cognitive-memory or molt-life-kernel before long-running work.
- Keep a TAVILY_API_KEY handy only when you use the tavily skill.
- Audit self-modifying skills like capability-evolver before letting them write to memory.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
