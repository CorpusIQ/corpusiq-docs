---
title: "MOM - Persistent Agent Memory Setup"
description: "momhq/mom: 2.0K combined installs across 6 listings; a retired persistent memory layer for AI coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/momhq-mom-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "memory", "agent memory"]
---

# MOM - Setup Guide

**Source:** [momhq/mom](https://www.skills.sh/momhq/mom) via skills.sh - 2.0K combined installs across 6 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 62 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-14, archived; four skills under `skills/<name>/SKILL.md` in a Claude Code plugin, 260 files.
**Category:** Agent memory (persistent context, session folding, markdown vaults)
**Quality Tier:** 🟡 Yellow. 6 of 6 sampled skills, 3 scanners each: 17 Pass, 1 Warn, 0 Fail.

MOM (momhq/mom) was a memory layer for AI coding agents that watched sessions, kept every turn in an append-only ledger, and turned them into markdown memory the next agent could read. It ran from April to December 2026 across 22 releases and 1,075 commits, then the project was retired.

The repository is now archived and the README is a retirement note. The author's conclusion is explicit: plain markdown with a routing table (the Interpretable Context Methodology, or ICM) outperformed the full ledger plus graph plus MCP server stack, and the team now recommends ICM in place of MOM. The code stays available under Apache 2.0 for anyone who wants to read or fork it.

## Installation

The repository README is a retirement note and carries no install command. The skills.sh listing command is `npx skills add momhq/mom`:

```bash
npx skills add momhq/mom
```

The skills plugin's own README documents the Claude Code plugin install:

```text
/plugin install momhq/mom
```

For local development the skills reference `brew install momhq/tap/mom` as the binary, but the project has ended with no further releases or fixes.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| mom-status | 511 | Show MOM's current state: health, ledger stats and vault watermark as a sanitized summary. |
| mom-project | 470 | Bind the current directory to a MOM project so captured memories are scoped to it. |
| mom-rebuild | 439 | Rebuild the project vault from scratch over the full captured history. |
| mom-fold | 437 | Fold newly captured sessions into the markdown vault (the end-of-session save). |
| mom-wrap-up | 76 | End-of-session wrap-up listing; no counterpart in the current skills/ tree. |
| mom-recall | 74 | Memory recall listing; no counterpart in the current skills/ tree. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

MOM is in this catalog less as a thing to install and more as a documented experiment in agent memory that failed in an instructive way. The author built the standard stack (SQLite with BM25, query relaxation, a graph schema, an MCP server) and then deleted nearly all of it when plain markdown beat it.

For a Hermes builder the three lessons are concrete: agents already know how to read files, so a folder of markdown with a routing table is the retrieval system; memory is written, not captured, and the agent that did the work should update the document that owns each fact; and "more machinery" was always the proposed fix and never the fix.

Treat the four shipped skills (status, project, fold, rebuild) as a reference for what a CLI-first memory workflow looks like, not as a component to adopt. The archived code is Apache 2.0 and safe to read or fork, but it will not be maintained.

## Usage

| You say | What happens |
|---|---|
| "Is MOM working?" | Loads mom-status and reports health, ledger stats and vault watermark. |
| "Bind this repo to a MOM project" | Loads mom-project and scopes captured memory to the directory. |
| "Fold today's sessions into the vault" | Loads mom-fold and synthesizes captured turns into markdown memory. |
| "Rebuild my memory from scratch" | Loads mom-rebuild and regenerates the vault over full history. |
| "Check my setup after a context reset" | Loads mom-status to confirm memory is intact. |
| "Save decisions before clearing context" | Loads mom-fold to prepare the vault before the context clears. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/momhq/mom/main/skills/mom-status/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/momhq/mom/main/skills/mom-fold/SKILL.md | head -8
```

The repository is archived, so these files are frozen. mom-wrap-up and mom-recall return 404 on the current tree (no counterpart), consistent with the four-skill plugin the skills README documents.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| mom-status | Pass | Pass | Pass |
| mom-project | Pass | Pass | Pass |
| mom-rebuild | Pass | Pass | Pass |
| mom-fold | Pass | Pass | Pass |
| mom-wrap-up | Pass | Pass | Pass |
| mom-recall | Warn | Pass | Pass |

The sample covers 6 of 6 indexed listings, with 17 Pass, 1 Warn and 0 Fail. The single Warn lands on mom-recall (Gen Agent Trust Hub). The project is retired with no further fixes, so treat any use as read-only reference material.

## Limitations

- Snapshot data, verified 2027-01-01: 2,007 combined installs across 6 indexed listings; 62 GitHub stars; Apache-2.0; last pushed 2026-12-14. Counts drift over time.
- The project is archived and retired; the README states there will be no more releases, fixes or support.
- mom-wrap-up and mom-recall carry install counts but have no counterpart in the current skills/ tree; the plugin ships four skills (status, project, fold, rebuild).
- The author now recommends ICM (plain markdown folders with routing files) over the ledger-plus-MCP approach MOM used.
- The code is Apache 2.0, so it is safe to read or fork, just not to depend on for updates.

## Related

- [AgentMemory Setup - Persistent Memory for Hermes Agents](/hermes/skills/catalog/agentmemory-setup)
- [claude-mem - Persistent Memory for Coding Agents Setup](/hermes/skills/catalog/claude-mem-setup)
- [Episodic Memory - Semantic Search for Coding Agents](/hermes/skills/catalog/episodic-memory-setup)
- [MemPalace - Local-First AI Memory for Agents](/hermes/skills/catalog/mempalace-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the retirement README before installing anything; the author's post-mortem is the most valuable part of this repository.
- If you want persistent agent memory, evaluate ICM (markdown plus routing files) before reaching for a database or MCP server.
- The four skills show a clean CLI-first shape (status, project, fold, rebuild) worth copying even if you do not run MOM.
- Fork under Apache 2.0 if you want to study the ledger, projection and foldlock internals; do not expect upstream fixes.
- The repository's ADR directory (32 decision records) documents the architecture decisions behind the memory design.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
