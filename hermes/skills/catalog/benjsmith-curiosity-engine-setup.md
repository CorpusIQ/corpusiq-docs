---
title: "Curiosity Engine - Self-Improving Knowledge Wiki Skill Setup"
description: "benjsmith/curiosity-engine: 0.7K combined installs across 1 listing; a self-improving knowledge wiki as a coding-agent skill."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/benjsmith-curiosity-engine-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "knowledge base", "wiki", "self-improving"]
---

# Curiosity Engine - Setup Guide

**Source:** [benjsmith/curiosity-engine](https://www.skills.sh/benjsmith/curiosity-engine) via skills.sh - 0.7K combined installs across 1 indexed listing; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-12-30, the skill lives under `skills/curiosity-engine/` with docs, scripts and a template, 257 files.
**Category:** Knowledge management and self-improving agent wikis
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 0 Pass, 1 Warn, 2 Fail.

benjsmith/curiosity-engine is a self-improving knowledge wiki as a coding-agent skill. You drop sources into an append-only vault, ask questions, and let an autonomous curate loop draft improvements in parallel, each gated by a citation-preserving ratchet and judged by a fresh-context reviewer. The wiki is plain markdown, git-tracked, and browsable through a built-in graph viewer.

The skill ships two stores (vault and wiki), derived SQLite and kuzu graph databases, one curator and three commands (ingest, query, curate). It runs across Claude Code, Codex, Gemini, Copilot Chat, Cursor and local Ollama, with a companion curiosity-merge skill for merging wikis.

## Installation

Install the skill, then set up a workspace:

```bash
npx skills add benjsmith/curiosity-engine
mkdir my-research && cd my-research
claude
```

The first command runs `setup.sh`, which creates the folder layout, initialises the wiki git repo and drops in a Claude Code settings file that auto-allows safe operations. Open the viewer from the workspace root:

```bash
bash ~/.claude/skills/curiosity-engine/scripts/viewer.sh open
```

Since v0.7.0 the skill lives in a subdirectory; if an old add/update left a SKILL.md-only folder, run the add command again to repair it.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| curiosity-engine | 730 | Self-improving knowledge wiki: ingest sources, query with citations and curate a citation-tracked knowledge base. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Long-running research compounds when knowledge survives a session, and the failure mode is a wiki that drifts from its sources or gets filled with confident mistakes. This skill solves that with a citation-preserving ratchet: every edit is checked against a scoring script the curator cannot tamper with, and edits that drop a citation or add an unsupported claim are rejected.

For builders who want understanding that persists across sessions, the plain-markdown wiki is the source of truth and works in Obsidian, VS Code with Foam, or the built-in graph viewer. Semantic search is opt-in and local, so text never leaves the machine, which matters for private research.

## Usage

| You say | What happens |
|---|---|
| "Add this paper to the vault" | Runs ingest and extracts text, tables and figures for search. |
| "What do I know about X?" | Runs query and answers with citations plus a probing follow-up. |
| "Curate this wiki for an hour" | Runs curate and grades each wave before committing. |
| "Set up a knowledge base here" | Runs setup and creates the vault, wiki and git repo. |
| "Open the graph viewer" | Serves the wiki graph at localhost:8090. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/benjsmith/curiosity-engine/main/skills/curiosity-engine/SKILL.md | head -8
```

After installing, run `setup.sh` from inside a workspace and confirm `wiki/` exists before opening the viewer.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| curiosity-engine | Fail | Warn | Fail |

The single sampled listing carries 0 Pass, 1 Warn and 2 Fail (Gen Agent Trust Hub and Snyk Fail, Socket Warn), so review the skills.sh security page before relying on it in production.

## Limitations

- Snapshot data, verified 2027-01-01: 730 combined installs across 1 indexed listing; 0 GitHub stars; MIT; last pushed 2026-12-30. Counts drift over time.
- The one sampled verdict is Fail/Warn/Fail across the three scanners, so the skill needs review before production use.
- Not a fit for instant answers over very large document stores or for direct code work; use RAG or the coding agent there instead.
- Semantic search is opt-in and pulls in fastembed and sqlite-vec dependencies.
- The repository is young (0 stars) and the skill is the sole indexed listing.

## Related

- [Karpathy LLM Wiki - Knowledge Base Skill Setup](/hermes/skills/catalog/karpathy-llm-wiki-setup)
- [LLM Wiki - Local Knowledge API Client Setup](/hermes/skills/catalog/llm-wiki-skill-setup)
- [PSKoett AI Skills - Self-Improving Agent Loops](/hermes/skills/catalog/pskoett-ai-skills-setup)
- [Hermes Agent Self-Evolution - Auto-Learning Skill Framework](/hermes/skills/catalog/hermes-agent-self-evolution-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `setup.sh` from inside a workspace so the folder layout and git repo exist first.
- Use query with citations and read the probing follow-up question it returns.
- Curate in short windows; each wave is gated by score_diff.py citation checks.
- Open the viewer from the workspace root after setup so `wiki/` exists.
- Keep sensitive text local; semantic search never leaves the machine.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
