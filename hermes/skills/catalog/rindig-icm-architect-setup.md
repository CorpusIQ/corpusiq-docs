---
title: "ICM Architect - Agent Workspace Design Setup"
description: "rindig/icm-architect: 0.9K combined installs; an agent skill that designs any process, idea or problem into an ICM workspace folder structure."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rindig-icm-architect-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "agent architecture", "workspace design", "icm"]
---

# ICM Architect - Setup Guide

**Source:** [rindig/icm-architect](https://www.skills.sh/rindig/icm-architect) via skills.sh - 0.9K combined installs across 1 indexed listing; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 16,493 stars, MIT license, `main` branch, last pushed 2026-10-24, a root `SKILL.md` with `assets/templates/`, `references/` and `scripts/` directories, 25 files.
**Category:** Agent workspace architecture (ICM folder structure, process and knowledge modeling)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

rindig/icm-architect is an agent skill that designs any process, idea or problem into an ICM (Interpretable Context Methodology) workspace, or restructures an existing folder, repo or vault into one. ICM replaces orchestration code with structure: numbered folders carry sequencing, hierarchy carries context scoping, and plain markdown files carry state, so one agent reading the right files at the right moment does the work of a multi-agent framework.

The skill follows the open Agent Skills format, so it works in Codex, Gemini CLI, Hermes Agent, Claude Code, Cursor and GitHub Copilot. It is MIT licensed and backed by an arXiv paper on folder structure as agent architecture.

## Installation

The README carries no `npx skills add` command; `npx skills add rindig/icm-architect` is the skills.sh listing command. Keep the folder named `icm-architect` and place it per agent: Codex at `~/.agents/skills/`, Hermes Agent at `~/.hermes/skills/` (or list `~/.agents/skills` under `skills.external_dirs`), Claude Code at `~/.claude/skills/`, and Gemini CLI at `~/.gemini/skills/` or with:

```bash
gemini skills install <repo-git-url>
```

Then ask your agent to "ICM this", "structure this for agents", or "build me a workspace for X".

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| icm-architect | 913 | Design any process, idea or problem into an ICM workspace, or restructure an existing folder into one. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Most agent orchestration puts the plan in code, which is hard to read and hard to recover from. ICM inverts that: numbered folders carry the sequence, hierarchy carries context scope, and markdown files carry state, so a person can open any folder and see where the system is. A Hermes agent gets a repeatable workspace instead of a fresh ad hoc directory per task.

The skill has two modes that map to the two hard jobs: Build extracts the structure already present in how you describe work and scaffolds the smallest workspace that carries it; Restructure audits an existing folder and migrates it with a proposed map. The walk test is the key discipline: an agent with no memory must orient, act and report status from the files alone, which is exactly the property a durable workspace needs.

It follows the open Agent Skills format and is MIT licensed, so the workspaces it produces do not lock you to any vendor.

## Usage

| You say | What happens |
|---|---|
| "ICM this" | Loads icm-architect and designs the current task into an ICM workspace. |
| "Structure this repo for agents" | Restructures the existing folder into an ICM workspace with a migration map. |
| "Build me a workspace for weekly reports" | Scaffolds a record library or pipeline for the workflow. |
| "Turn these transcripts into a knowledge bundle" | Builds a Knowledge bundle with every quote checked against its source. |
| "Map the system context" | Builds a Context map or System map of the workspace. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/rindig/icm-architect/main/SKILL.md | head -8
```

After installing, confirm the folder is named `icm-architect` and is placed in the agent's skills directory, then read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| icm-architect | Pass | Pass | Pass |

The single sampled skill scored Pass on all three scanners (3 Pass, 0 Warn, 0 Fail).

## Limitations

- Snapshot data, verified 2027-01-01: 913 combined installs across 1 indexed listing; 16,493 GitHub stars; MIT; last pushed 2026-10-24. Counts drift over time.
- A single listing: the suite is one skill, not a catalog of many.
- Workspaces are plain folders and markdown, so there is no runtime to enforce the structure; discipline comes from the walk test.
- The scripts (index.py, links.py, quotes.py, viz.py) are optional standard-library Python and can be skipped by an agent without a shell.

## Related

- [Agent Architect - Agent System Design Setup](/hermes/skills/catalog/agent-architect-setup)
- [Interface Design Skill - Non-Templated Product UI Setup](/hermes/skills/catalog/interface-design-skill-setup)
- [Matt Pocock Agent Workflow Suite - 20-Skill Setup Guide](/hermes/skills/catalog/mattpocock-agent-workflow-suite-setup)
- [Planning With Files - Agent Planning Methodology Setup](/hermes/skills/catalog/planning-with-files-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the folder named `icm-architect`: a skill's name must match its folder.
- One copy in `~/.agents/skills/` serves Codex and Gemini CLI, and Hermes can point at it.
- Run the walk test on every finished workspace before trusting it.
- Start with Build mode; reserve Restructure for folders you already own.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
