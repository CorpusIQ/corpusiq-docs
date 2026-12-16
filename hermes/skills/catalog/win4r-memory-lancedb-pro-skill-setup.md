---
title: "Memory LanceDB Pro Skill - OpenClaw Memory Setup"
description: "win4r/memory-lancedb-pro-skill: 0.6K combined installs across 1 listing; maintenance skill for the memory-lancedb-pro plugin."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/win4r-memory-lancedb-pro-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "memory", "lancedb", "openclaw"]
---

# Memory LanceDB Pro Skill - Setup Guide

**Source:** [win4r/memory-lancedb-pro-skill](https://www.skills.sh/win4r/memory-lancedb-pro-skill) via skills.sh - 0.6K combined installs across 1 indexed listing; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 47 stars, no LICENSE file (README states MIT), `main` branch, last pushed 2026-11-26, skill at the repo root (`SKILL.md` plus 7 `references/` files).
**Category:** AI coding assistant memory and LanceDB plugin maintenance
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

`win4r/memory-lancedb-pro-skill` is a single agent skill that gives an AI coding assistant deep understanding of the memory-lancedb-pro OpenClaw plugin. The plugin is a long-term memory store built on LanceDB, with retrieval via RRF fusion and cross-encoder reranking, and four embedding providers (Jina, OpenAI, Gemini, Ollama).

The skill follows progressive disclosure: SKILL.md (about 10 KB) is the always-loaded overview and router, while seven reference files (about 45 KB) load on demand for subsystem deep dives.

## Installation

The README installs the skill as an Antigravity agent skill by cloning into the Antigravity skills directory:

```bash
git clone https://github.com/win4r/memory-lancedb-pro-skill.git \
  ~/.gemini/antigravity/skills/memory-lancedb-pro
```

The README documents no `npx skills` command. The skills.sh listing offers `npx skills add win4r/memory-lancedb-pro-skill`, but that command comes from the listing, not the README. Alternatively, read SKILL.md and the references/ files directly as standalone documentation.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| memory-lancedb-pro | 648 | Maintain and upgrade the memory-lancedb-pro OpenClaw plugin: architecture, retrieval pipeline, storage, embedding, scope system, tools and troubleshooting. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Long-term memory for agents is only as good as the retrieval behind it. When an agent has to modify a vector store, the hard parts are the fusion and reranking math, the schema, and the scope/access logic, not the CRUD. A skill that documents those exact formulas and APIs lets an agent change the pipeline without breaking recall.

The progressive-disclosure design matters for cost: the SKILL.md router stays loaded, and the seven deep-dive reference files only load when a subsystem is actually touched. That is a sensible pattern for any large agent knowledge base.

For builders, the skill doubles as worked documentation of a nontrivial OpenClaw plugin, including three lifecycle hooks, six agent tools and twelve documented troubleshooting issues.

## Usage

| You say | What happens |
|---|---|
| "Add a new embedding provider to memory-lancedb-pro" | The skill references the embedding_system reference (provider configs, task-aware API, dimension lookup). |
| "The recall is low, can you tune retrieval?" | The skill walks the retrieval_pipeline reference: RRF fusion, reranking and the six scoring stages. |
| "How is the LanceDB schema laid out?" | The skill reads storage_and_schema for the table schema, FTS index and CRUD signatures. |
| "Trace the plugin lifecycle" | The skill explains component init order, the three lifecycle hooks and service registration. |
| "Fix duplicate memories being stored" | The skill covers scope/access control and troubleshooting for noise and duplicates. |
| "Migrate data between memory backends" | The skill's development workflows cover backend migration scenarios. |

## Verification

Probe the skill before installing. The SKILL.md returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/win4r/memory-lancedb-pro-skill/main/SKILL.md | head -20
```

Seven reference files sit under references/: retrieval_pipeline, storage_and_schema, embedding_system, plugin_lifecycle, scope_system, tools_and_cli and troubleshooting.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| memory-lancedb-pro | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings. All three scanners pass, but note the license mismatch: the repo has no LICENSE file in GitHub metadata while the README License section states MIT.

## Limitations

- Snapshot data, verified 2026-12-16: 648 combined installs across 1 indexed listing; 47 GitHub stars; no LICENSE file (README states MIT); last pushed 2026-11-26. Counts drift over time.
- The GitHub API reports no LICENSE (license=None) while the README License section and a badge say MIT; treat licensing as unclear until the repo ships a LICENSE file.
- Single skill, tightly scoped to the memory-lancedb-pro OpenClaw plugin; it is a maintenance reference, not a general memory tool.
- Installation is documented only for Antigravity (git clone into ~/.gemini/antigravity/skills); there is no npx skills command in the README.
- The skill assumes knowledge of the OpenClaw plugin ecosystem and LanceDB.

## Related

- [Runable Memory - Agent Memory Store Setup](/hermes/skills/catalog/runablehq-memory-setup)
- [AgentMemory Setup - Persistent Memory for Hermes Agents](/hermes/skills/catalog/agentmemory-setup)
- [Deep Agents Memory - LangChain Persistent Memory](/hermes/skills/catalog/deep-agents-memory-setup)
- [Maximem Synap SDK - Agent Memory Layer Setup](/hermes/skills/catalog/vaibhav0806-maximem-synap-sdk-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read SKILL.md first (the router), then load only the reference file for the subsystem you are changing.
- Keep the embedding provider table handy when adding a provider: it maps models to dimensions and covers Jina, OpenAI, Gemini and Ollama.
- Watch the Arrow Vectors and config-inconsistency pitfalls in the troubleshooting reference before touching storage.
- Confirm the license with the author before using the skill in commercial work, since the repo lacks a LICENSE file.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
