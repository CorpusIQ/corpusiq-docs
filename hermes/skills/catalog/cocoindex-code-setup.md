---
title: "CocoIndex Code - AST Semantic Search Setup"
description: "cocoindex-io/cocoindex-code: 6.7K combined installs across 1 indexed listing, AST-based semantic code search via the ccc skill and CLI."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cocoindex-code-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "code search", "semantic search", "ast"]
---

# CocoIndex Code - Setup Guide

**Source:** [cocoindex-io/cocoindex-code](https://www.skills.sh/cocoindex-io/cocoindex-code) via skills.sh - 6.7K combined installs across 1 indexed listing; first seen 2026-12-03 (Dec 3, 2026 evening sweep)

**GitHub:** [cocoindex-io/cocoindex-code](https://github.com/cocoindex-io/cocoindex-code), 3,006 stars, Apache-2.0 license, branch main, last pushed 2026-11-25, not archived. The single ccc skill ships as skills/ccc/SKILL.md with reference files under skills/ccc/references/.

**Category:** Code search - AST-based semantic code search CLI with a ccc skill and MCP server

**Quality Tier:** 🟢 Green. 1 of 1 skills sampled: 3 Pass, 0 Warn, 0 Fail verdicts across the three scanners. Apache-2.0 license and recently pushed (2026-11-25).

CocoIndex Code is an AST-based semantic code search engine for a codebase, built on the CocoIndex Rust data-transformation engine. It indexes a project once and lets an agent search by meaning, find similar code, and run structural by-example greps, all locally without a vector-store setup or external database.

The single indexed ccc skill teaches an agent to run ccc init, ccc index, and ccc search on its own, keeping the index fresh as the code changes. The same repository is a Claude Code and Grok plugin marketplace plus an MCP server (ccc mcp), and the CLI also works standalone. The repo is Apache-2.0, actively maintained, and advertises roughly 70% token savings.

## Installation

Install the CLI. The `[full]` extra bundles local sentence-transformers embeddings (no API key); the slim package uses LiteLLM cloud embeddings and needs an API key.

```bash
pipx install 'cocoindex-code[full]'          # batteries included (local embeddings)
uv tool install --upgrade 'cocoindex-code[full]'
```

Install the ccc skill so your agent runs indexing and search on its own:

```bash
npx skills add cocoindex-io/cocoindex-code
```

Claude Code users can install the plugin marketplace from inside Claude Code:

```text
/plugin marketplace add cocoindex-io/cocoindex-code
/plugin install cocoindex-code@cocoindex-code
```

The CLI also serves MCP directly (`ccc mcp`), or works standalone:

```bash
ccc init
ccc index
ccc search "authentication logic"
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ccc | 6,747 | Semantic and structural code search through ccc search, ccc grep, ccc index, and ccc duplicates |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

CocoIndex Code gives a Hermes agent a local index it can search by meaning, which is useful when a task needs code located by intent rather than by identifier. The ccc skill wraps init, index, and search so the agent keeps the index current as it edits, without a human running the CLI between turns. A structural grep (ccc grep) matches the syntax tree instead of text, so formatting and whitespace do not matter, a capability plain grep cannot offer. The same repository exposes an MCP server (ccc mcp) whose search tool can refresh the index before querying, which suits agents that want fresh results per query. Embedded storage and local sentence-transformers embeddings mean no database or API key is required for the batteries-included install. The project advertises about 70% token savings by returning matching chunks instead of whole files, directly relevant to context-window economy.

## Usage

| You say | What happens |
|---|---|
| "Search the codebase for how auth works" | The ccc skill runs ccc search against the index and returns matching chunks with file and line info |
| "Find code related to session handling" | ccc search returns semantically similar chunks ranked by similarity |
| "Update the index after my edits" | The agent runs ccc index to re-index changed files |
| "Find every Python function definition" | ccc grep matches the syntax tree with a by-example pattern |
| "Show me near-identical chunks in this repo" | ccc duplicates groups similar chunks from the existing index |
| "Check the index health" | ccc status or ccc doctor reports chunk, file, and language stats |

## Verification

After install, confirm the skill registered:

```bash
npx skills list
```

Review the SKILL.md before relying on it:

```bash
curl -sL https://raw.githubusercontent.com/cocoindex-io/cocoindex-code/main/skills/ccc/SKILL.md
```

Confirm the index and health:

```bash
ccc init
ccc index
ccc search "authentication logic"
ccc doctor
```

## Security

skills.sh verdicts for sampled skills (verified Dec 3, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ccc | Pass | Pass | Pass |

Across the single sampled skill there are 3 Pass cells and no Warn or Fail.

## Limitations

- Snapshot data, verified 2026-12-03: 6,747 combined installs across 1 indexed listing; 3,006 GitHub stars; Apache-2.0 license; last pushed 2026-11-25. Counts drift over time.
- The index has a single listing (ccc), so the security verdicts cover one skill only.
- The slim install (without [full]) needs a cloud embedding provider and API key; the [full] extra is about 1 GB of torch and transformers for local embeddings.
- ccc grep relies on cocoindex's structural code_match feature, which the README notes has not shipped in a released cocoindex; run it against a local cocoindex build until it does.
- Anonymous usage telemetry is on by default; opt out with COCOINDEX_DISABLE_USAGE_TRACKING=1.

## Related

- [codebase-design - Deep Module Design Vocabulary](/hermes/skills/catalog/codebase-design-setup)
- [ContextForge RAG - Hermes Agent Profile Setup Guide](/hermes/skills/catalog/context-forge-rag-setup)
- [Qdrant Skills - Vector Search, Retrieval and Memory Setup](/hermes/skills/catalog/qdrant-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the [full] extra first so local embeddings work with no API key; switch to slim only when you want LiteLLM cloud embeddings.
- Let the skill own indexing; it runs ccc index after changes so the index stays current without manual runs.
- Use ccc grep for structural search and ccc search for semantic search; they answer different questions.
- Run ccc doctor before troubleshooting; it checks settings, daemon, model, file matching, and index health.
- Set COCOINDEX_DISABLE_USAGE_TRACKING=1 to opt out of anonymous telemetry.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
