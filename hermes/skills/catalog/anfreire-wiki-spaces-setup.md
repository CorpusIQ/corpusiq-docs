---
title: "Wiki Spaces Skills - Nestable Wiki for Coding Agents Setup"
description: "anfreire/wiki-spaces: 0.5K combined installs across 3 listings; a nestable wiki your AI agent keeps, with search, capture and maintenance skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/anfreire-wiki-spaces-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "personal wiki", "knowledge management", "obsidian"]
---

# Wiki Spaces Skills - Setup Guide

**Source:** [anfreire/wiki-spaces](https://www.skills.sh/anfreire/wiki-spaces) via skills.sh - 0.5K combined installs across 3 indexed listings; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-09-08, three skills under `skills/<name>/SKILL.md` each bundling a shared `scripts/ws.py`, 39 files.
**Category:** Agent-maintained personal wiki (search, capture, maintenance)
**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 8 Pass, 1 Warn, 0 Fail.

anfreire/wiki-spaces is a minimal, nestable wiki that an AI coding agent keeps for its user. The whole format is a folder whose `index.md` carries a `## Spaces` heading; spaces nest recursively, every page sits under a byte cap, and three skills run the lifecycle (find, capture, maintain) while the user works. It targets AI harnesses with filesystem access on a POSIX host, and the markdown dialect is Obsidian, though plain CommonMark always works.

The suite is notable for its one-page spec: the navigation contract is a single `## Spaces` heading that exhaustively lists child spaces, and the bundled `ws.py` script parses that contract, never the content, so reading and judging meaning stays with the agent. Each skill is Python 3.9+ standard library only, with zero dependencies.

## Installation

```bash
npx skills add anfreire/wiki-spaces
npx skills add kepano/obsidian-skills --skill obsidian-markdown --skill obsidian-bases
```

The first line installs the three reference skills (which ride the skills CLI that supports 72+ harnesses). The second adds kepano's Obsidian companion skills for syntax depth; it is recommended, not required. After installing, paste "Set up my wiki with the ws-update skill." to your agent to run a short interview that builds the wiki or adopts a folder of notes you already have.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ws-search | 163 | Find content across your spaces and answer from what is stored, citing pages. |
| ws-update | 162 | Capture conversations, sync projects and save research, merging before creating and reshaping before overflow; sets up or adopts a wiki when none exists. |
| ws-tend | 162 | Audit structure, normalize tags and cross-link pages, naming the safe repairs. |

No indexed listings fall below the cutoff; all 3 appear above.

## Why This Matters for Hermes Agents

Agent sessions produce durable knowledge that usually evaporates when the conversation ends. This suite gives a Hermes agent a place to put that knowledge with real discipline: a byte cap forces curation, a `## Spaces` contract keeps navigation deterministic, and trust scope separates owned spaces from shared ones so reads and writes stay permission-aware.

The division of labor matters for reliability: ws-search brings stored context when it helps, ws-update offers to capture durable work at wrap-ups (never per turn), and ws-tend keeps structure healthy on request. That means knowledge accumulates without the agent nagging or silently bloating the wiki.

For builders on POSIX hosts, the zero-dependency standard-library script is easy to audit, and the Obsidian dialect means the wiki doubles as a human-readable vault outside the agent.

## Usage

| You say | What happens |
|---|---|
| "Set up my wiki" | Runs ws-update, interviews you, then builds or adopts the wiki. |
| "What did we already work out about this?" | Runs ws-search and answers from stored pages with citations. |
| "Save this research to my wiki" | Runs ws-update and captures the session's durable knowledge. |
| "Clean up my wiki" | Runs ws-tend, audits structure and normalizes tags and links. |
| "Sync this project's docs into my wiki" | Runs ws-update and distills the project into pages. |

## Verification

Confirm the ws-search skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/anfreire/wiki-spaces/main/skills/ws-search/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ws-search | Pass | Pass | Warn |
| ws-update | Pass | Pass | Pass |
| ws-tend | Pass | Pass | Pass |

The sample covers all 3 indexed listings, with 8 Pass and 1 Warn across the three scanners. The single Warn cell lands in ws-search on Snyk; the other two skills are clean on all three scanners.

## Limitations

- Snapshot data, verified 2026-12-24: 487 combined installs across 3 indexed listings; 1 GitHub star; MIT; last pushed 2026-09-08. Counts drift over time.
- Windows and browser-only assistants are out of scope; the suite assumes a POSIX host with filesystem access.
- The markdown dialect is Obsidian, so full fidelity needs Obsidian; plain CommonMark always renders but some features will not.
- Search scales to a few hundred pages on the bundled script; past that the README points to qmd for BM25 and semantic search.
- The repository is young (one star) and the skills install via the vercel-labs skills CLI, so treat the contract and scripts as the review surface.

## Related

- [Agent Workbench Skills - Multi-Agent Orchestration Setup](/hermes/skills/catalog/onsager-ai-agent-workbench-setup)
- [Vercel Agent Eval - Frontend Design and React Skills](/hermes/skills/catalog/vercel-agent-eval-setup)
- [Adeonir Agent Skills - Coding Agent Suite Setup](/hermes/skills/catalog/adeonir-agent-skills-setup)
- [Basilic Skills - Slash Playbooks for Coding Agents](/hermes/skills/catalog/basilic-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let the ws-update interview pick the location and opt-ins; the wiki works from the working directory or `~/.config/wiki-spaces/config`.
- Keep pages under the byte caps by distilling, not truncating; the caps are there to force curation.
- Put shared spaces under `shared/` or a submodule so the trust scope keeps reads on request and writes on instruction only.
- View in Obsidian to get full fidelity on wikilinks, callouts and embeds.
- Install the kepano companions only if you want Obsidian syntax depth; the core three skills are enough to start.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
