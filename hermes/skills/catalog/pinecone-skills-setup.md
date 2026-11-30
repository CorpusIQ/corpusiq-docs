---
title: "Pinecone Skills - Vector Database Agent Library Setup"
description: "pinecone-io/skills: 2.5K combined installs. Pinecone's official Agent Skills library for agentic IDEs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pinecone-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "vector database", "pinecone", "rag"]
---

# Pinecone Skills - Setup Guide

**Source:** [pinecone-io/skills](https://www.skills.sh/pinecone-io/skills) via skills.sh - 2.5K combined installs across 15 indexed listings; first seen 2026-11-29 (Nov 29 evening sweep)

**GitHub:** [pinecone-io/skills](https://github.com/pinecone-io/skills) - 17 stars, MIT license, branch main, last pushed 2026-11-11; a 49-file tree with nine skills under skills/ (each a SKILL.md, several with references/ and scripts/), plus targets/ YAML for Claude Code, Codex and Cursor, tasks/, tools/ and a CI workflow.

**Category:** Vector Database - Pinecone's official Agent Skills library for agentic IDEs

**Quality Tier:** 🟠 Orange - 8 Fail cells across 4 sampled listings (quickstart, help, cli and assistant); the nine prefixed skills all pass, with no Warn cells.

pinecone-io/skills is Pinecone's official Agent Skills library, built for agentic IDEs such as Cursor, GitHub Copilot, Windsurf and Gemini CLI and following the Agent Skills standard. skills.sh indexes 15 listings at 2,480 combined installs. Nine of them map to real SKILL.md directories under skills/; the other six (quickstart, query, mcp, help, cli and assistant, at 1 install each) are skills.sh-only listings with no matching directory, since the repository ships the pinecone- prefixed names.

## Installation

The README gives a single install command:

```bash
npx skills add pinecone-io/skills
```

Claude Code users can use the official Pinecone Claude Code plugin instead. Most skills need a Pinecone account and a PINECONE_API_KEY exported in the environment; the query and mcp skills also need the Pinecone MCP server, the cli skill wants the Pinecone CLI, and the bundled Python scripts run under uv.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pinecone-docs | 350 | Curated links to official Pinecone docs, organized by topic and data-format references for writing Pinecone code or checking API parameters. |
| pinecone-cli | 295 | Guide to the Pinecone CLI (pc) for managing every index type (standard, integrated, sparse) and full vector operations, batch work, backups and namespaces. |
| pinecone-query | 294 | Query integrated indexes by text through the Pinecone MCP; requires PINECONE_API_KEY and a configured MCP server. |
| pinecone-help | 288 | Overview of every Pinecone skill and what you need to get started. |
| pinecone-assistant | 285 | Create, manage and chat with Pinecone Assistants for document Q&A with citations. |
| pinecone-quickstart | 275 | First-run onboarding: create an index, upsert sample documents and search, via the MCP or bundled Python scripts. |
| pinecone-mcp | 273 | Reference for all Pinecone MCP server tools and their parameters. |
| pinecone-full-text-search | 243 | Build a full-text-search index with the graduated document-schema API, including safe bulk ingestion and score_by query construction. |
| pinecone-n8n | 171 | Build n8n workflows with the Pinecone Assistant node or Vector Store node, with best practices and troubleshooting. |
| quickstart | 1 | skills.sh-only listing; no matching SKILL.md in the tree. |
| query | 1 | skills.sh-only listing; no matching SKILL.md in the tree. |
| mcp | 1 | skills.sh-only listing; no matching SKILL.md in the tree. |
| help | 1 | skills.sh-only listing; no matching SKILL.md in the tree. |
| cli | 1 | skills.sh-only listing; no matching SKILL.md in the tree. |
| assistant | 1 | skills.sh-only listing; no matching SKILL.md in the tree. |

Every indexed listing appears in the table above.

## Why This Matters for Hermes Agents

This is a clean reference for how an official vendor ships a multi-skill library: one SKILL.md per capability, with references/ files for the dense material and scripts/ for the executable parts, all validated against the Agent Skills standard. For a Hermes agent doing vector-database work, the concrete value is that the skills pin down the SDK and API shapes that drift between versions, such as the full-text-search skill's requirement of Python SDK 10.1.0+ and API version 2026-07.

The division of labor between skills is also a routing lesson worth copying. pinecone-query only works with integrated indexes, those with built-in embedding models, and explicitly points standard-index work to pinecone-cli; pinecone-help is the entry point that lists what everything else does. That self-describing boundary is what keeps an agent from reaching for the wrong tool.

## Usage

| You say | What happens |
|---|---|
| "Create an assistant from my docs" | pinecone-assistant creates, uploads, syncs and chats with an assistant for document Q&A with citations. |
| "Search my index for X" | pinecone-query runs text search against an integrated index through the Pinecone MCP. |
| "How do I get started with Pinecone?" | pinecone-help lists every skill and its prerequisites; pinecone-quickstart walks the first index. |
| "Build a text search index" | pinecone-full-text-search covers schema design, safe bulk ingestion and score_by query construction. |

## Verification

The library ships nine SKILL.md files under skills/. Probe the README and a couple of the skill bodies on the main branch (all return 200):

```bash
curl -sL https://raw.githubusercontent.com/pinecone-io/skills/main/README.md
curl -sL https://raw.githubusercontent.com/pinecone-io/skills/main/skills/pinecone-help/SKILL.md
curl -sL https://raw.githubusercontent.com/pinecone-io/skills/main/skills/pinecone-quickstart/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pinecone-docs | Pass | Pass | Pass |
| pinecone-cli | Pass | Pass | Pass |
| pinecone-query | Pass | Pass | Pass |
| pinecone-help | Pass | Pass | Pass |
| pinecone-assistant | Pass | Pass | Pass |
| pinecone-quickstart | Pass | Pass | Pass |
| pinecone-mcp | Pass | Pass | Pass |
| pinecone-full-text-search | Pass | Pass | Pass |
| pinecone-n8n | Pass | Pass | Pass |
| quickstart | Fail | Pass | Fail |
| query | Pass | Pass | Pass |
| mcp | Pass | Pass | Pass |
| help | Fail | Fail | Fail |
| cli | Pass | Pass | Fail |
| assistant | Fail | Pass | Fail |

Eight Fail cells sit on four skills.sh-only listings with no matching SKILL.md in the tree: quickstart (Gen Agent Trust Hub and Snyk), help (all three auditors), cli (Snyk) and assistant (Gen Agent Trust Hub and Snyk). The nine prefixed skills that actually ship under skills/ all pass all three auditors, and there are no Warn cells. Those four failing short-name listings, not the shipped skills, are the reason for the Orange tier.

## Limitations

- Snapshot data, verified 2026-11-29: 2,480 combined installs across 15 indexed listings; 17 GitHub stars; MIT; last pushed 2026-11-11. Counts drift over time.
- Six of the 15 listings (quickstart, query, mcp, help, cli and assistant, at 1 install each) have no matching SKILL.md directory; the repository ships the pinecone- prefixed names instead.
- Install counts are small across the board (the top listing is 350), so this measures early adoption of an official library rather than wide use.
- The four failing verdicts all sit on the skills.sh-only short-name listings, not on the nine skills that ship in the tree.
- The README's Development commands reference tools/check-skills.py, tools/check-links.py and tools/check-source-tags.py, none of which appear in the tree; the tree ships tools/build.py, tools/reconcile.py and tools/test_build.py.

## Related

- [Qdrant Skills - Vector Search, Retrieval and Memory Setup](/hermes/skills/catalog/qdrant-skills-setup)
- [ContextForge RAG - Hermes Agent Profile Setup Guide](/hermes/skills/catalog/context-forge-rag-setup)
- [MongoDB Agent Skills - Database Skills for Hermes Agents](/hermes/skills/catalog/mongodb-agent-skills-setup)
- [DuckDB Skills - Local Analytics for Agents](/hermes/skills/catalog/duckdb-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read skills/pinecone-help/SKILL.md first; it lists every skill and what you need before using any of them.
- Export PINECONE_API_KEY before invoking pinecone-query, pinecone-mcp or pinecone-quickstart.
- Reach for pinecone-cli for standard or sparse indexes; pinecone-query only works with integrated indexes.
- Use pinecone-full-text-search's scripts/ingest.py for safe bulk ingestion instead of hand-rolling upserts.
- Install the optional CLI (brew install pinecone-io/tap/pinecone) to enable the pinecone-cli skill, and uv to run the bundled Python scripts.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
