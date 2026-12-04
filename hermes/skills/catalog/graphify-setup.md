---
title: "Graphify - Codebase Knowledge Graph Setup"
description: "graphify-labs/graphify: 16.8K combined installs across 1 indexed listing, a /graphify skill that maps codebases into a queryable knowledge graph."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/graphify-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "knowledge graph", "codebase", "ast"]
---

# Graphify - Setup Guide

**Source:** [graphify-labs/graphify](https://www.skills.sh/graphify-labs/graphify) via skills.sh - 16.8K combined installs across 1 indexed listing; first seen 2026-12-03 (Dec 3, 2026 evening sweep)

**GitHub:** [graphify-labs/graphify](https://github.com/graphify-labs/graphify), 156,761 stars, Apache-2.0 license, branch v8, last pushed 2026-12-03, not archived. The single skill ships as skills/graphify/SKILL.md in the current tree.

**Category:** Code intelligence - local tree-sitter knowledge graph with a /graphify skill for 20+ coding assistants

**Quality Tier:** 🟡 Yellow. 1 of 1 skills sampled: 1 Pass, 2 Warn, 0 Fail verdicts across the three scanners. The single skill carries Socket and Snyk Warn; no Fail cells.

Graphify turns a codebase into a queryable knowledge graph that an agent queries instead of grepping through files. Code is parsed locally with tree-sitter AST, so the graph build is deterministic, uses no LLM, and nothing leaves the machine; only the optional semantic pass over docs, PDFs, images, and video calls a backend, and only when one is configured.

The single indexed skill ships as skills/graphify/SKILL.md and drives the graphify CLI, which registers itself into Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot, Hermes, and 20+ other assistants. Every edge is tagged EXTRACTED (read from the source) or INFERRED (resolved by graphify), and the persisted graph.json carries schema and version fields so integrations can detect format changes. The repo is Apache-2.0, its README carries a Y Combinator S26 badge, and it was last pushed the same day as this snapshot.

## Installation

Install the CLI first; the PyPI package is `graphifyy` (double-y) while the command is `graphify`.

```bash
uv tool install graphifyy   # recommended, isolated env
pipx install graphifyy      # alternative
```

Register the skill for your assistant. Claude Code is the default:

```bash
graphify install
```

Name another assistant explicitly, or install into the current project:

```bash
graphify install --platform codex
graphify install --platform hermes
graphify cursor install
graphify install --project
```

Optional extras add PDF extraction (`graphifyy[pdf]`), video transcription (`graphifyy[video]`), SQL schema extraction (`graphifyy[sql]`), Neo4j or FalkorDB push, and an MCP stdio server (`graphifyy[mcp]`), each installed as `uv tool install "graphifyy[extra]"`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| graphify | 16,796 | Map any codebase input into a persistent knowledge graph with god nodes, community detection, and query/path/explain tools |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Graphify gives a Hermes agent a durable artifact to reason over instead of re-reading files each session: graph.json persists the graph, and the skill prefers a scoped graphify query over grep or raw file reads whenever graphify-out/ exists. Code is parsed locally with tree-sitter AST, so the structural graph is deterministic and does not depend on an LLM, and nothing leaves the machine for code-only corpora. Every edge carries an EXTRACTED or INFERRED tag, which lets an agent tell source-read facts from resolution guesses, a useful distinction for grounded answers. The graph also names god nodes (the most-connected hubs) and Leiden communities, so an agent can describe architecture rather than list files. Hermes is a first-class target through `graphify install --platform hermes`, and the generic `--platform agents` writes to ~/.agents/skills for cross-framework discovery. The persisted graph records graph.schema_version and graph.graphify_version, so integrations can detect incompatible format changes before trusting a graph.

## Usage

| You say | What happens |
|---|---|
| "/graphify ." | Builds a knowledge graph of the current folder into graphify-out/ with graph.html, GRAPH_REPORT.md, and graph.json |
| "How does the main component connect to the rest?" | The skill runs graphify query against graph.json and returns a scoped subgraph for the question |
| "Trace the path between this endpoint and storage" | graphify path finds the shortest hop path between two nodes, ending with the weakest hop confidence |
| "Explain RateLimiter" | graphify explain prints the node source, community, degree, and connections |
| "Add this paper or YouTube video to the graph" | graphify add fetches and transcribes the input into the same graph |
| "Map a new repo for review" | graphify parses the code with tree-sitter and reports subsystems, hubs, and surprising connections |

## Verification

After install, confirm the skill file exists (global Claude Code install, or project-scoped):

```bash
ls ~/.claude/skills/graphify/
ls .claude/skills/graphify/
```

Review the SKILL.md before relying on it:

```bash
curl -sL https://raw.githubusercontent.com/graphify-labs/graphify/v8/skills/graphify/SKILL.md
```

Build a code-only graph offline to confirm the CLI works:

```bash
graphify extract . --code-only
```

## Security

skills.sh verdicts for sampled skills (verified Dec 3, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| graphify | Pass | Warn | Warn |

Across the single sampled skill there are 1 Pass and 2 Warn cells and no Fail. The skill passes the Gen Agent Trust Hub; Socket and Snyk each return a Warn, so re-check the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-03: 16,796 combined installs across 1 indexed listing; 156,761 GitHub stars; Apache-2.0 license; last pushed 2026-12-03. Counts drift over time.
- The index has a single listing (graphify), so there is no skill-level granularity to sample; the security verdicts above cover that one skill only.
- Code is parsed locally, but the semantic pass over docs, PDFs, images, and video requires a configured backend or API key; use --code-only or GRAPHIFY_BACKEND=none for a fully offline graph.
- Socket and Snyk each return a Warn for the skill, so re-check the security pages before production use.
- The default branch is v8, not main; raw URLs and any future edits should keep that branch.

## Related

- [codebase-design - Deep Module Design Vocabulary](/hermes/skills/catalog/codebase-design-setup)
- [Neo4j Skills - Graph Database Agent Suite](/hermes/skills/catalog/neo4j-skills-setup)
- [Context Engineering Kit - Prompt and MCP Setup](/hermes/skills/catalog/context-engineering-kit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the CLI before the skill; `graphify install` needs the graphify binary on PATH.
- Prefer `uv tool install graphifyy` for an isolated environment; the PyPI name has a double-y while the command is graphify.
- Use --code-only (or GRAPHIFY_BACKEND=none) when code must stay fully local; the semantic pass is the only part that calls a backend.
- Re-run `graphify install` after upgrading the CLI so hooks and instructions point at the new copy.
- Treat EXTRACTED and INFERRED edges differently: EXTRACTED is read from source, INFERRED is a resolution guess.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
