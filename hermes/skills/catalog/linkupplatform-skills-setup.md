---
title: "Linkup Agent Skills - Web Search and Research Setup"
description: "linkupplatform/skills: 0.7K combined installs across 6 listings; Linkup web search API skills for queries, fetch, extract and multi-step workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/linkupplatform-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "web search", "research", "linkup"]
---

# Linkup Agent Skills - Setup Guide

**Source:** [linkupplatform/skills](https://www.skills.sh/linkupplatform/skills) via skills.sh - 0.7K combined installs across 6 indexed listings; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 8 stars, no LICENSE file, `main` branch, last pushed 2026-11-26, one skill per folder under `skills/` (`<name>/SKILL.md` with a `references/` directory), 37 files.
**Category:** Web search and research API (Linkup query, fetch, extract, research and workflow skills)
**Quality Tier:** 🟡 Yellow. 6 of 6 sampled skills, 3 scanners each: 12 Pass, 6 Warn, 0 Fail.

Linkup Agent Skills is a set of reusable knowledge modules that teach AI agents how to use Linkup, the web search API for AI. One command installs them into a project; the installer detects the environment and places the skills where the agent finds them automatically.

Six skills cover the full query surface: the default search skill, fetch for a known URL, extract for bulk rows from a listing page, research for minutes-long multi-source investigations, tasks for async batches, and workflow for turning a business goal into a multi-step plan. Each skill bundles its own reference knowledge, and the suite is generated from the larger linkup-for-agents collection.

## Installation

Install every skill with one command:

```bash
npx skills add LinkupPlatform/skills
```

The installer detects your environment and places the skills where the agent finds them automatically. Each skill needs a Linkup API key and Linkup connected to the agent via MCP, the SDKs, or the raw API.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| linkup-search | 251 | The default for any web lookup or research query, with depth selection and output types. |
| linkup-fetch | 111 | Read one known URL as clean Markdown or typed JSON. |
| linkup-extract | 104 | Pull many structured rows from one listing page via the closed-beta extract endpoint. |
| linkup-research | 102 | Minutes-long, multi-source investigations via the research endpoint. |
| linkup-workflow | 97 | Turn a business goal into a multi-step Linkup workflow with 18 bundled recipes. |
| linkup-tasks | 8 | Run many search, fetch or research calls as one async batch. |

No indexed listings fall below the table cutoff; all 6 appear above.

## Why This Matters for Hermes Agents

Most agent web lookup defaults to whatever search the harness ships, with little control over depth, output shape or cost. Linkup's skills give a Hermes agent a structured way to pick the request shape, write the query as a retrieval plan, and choose between a quick search, a known-URL fetch, a bulk extract and a minutes-long research run. That choice is where cost and quality actually get decided.

These are knowledge modules, not tools: the agent follows the guidance to make better API calls through MCP, the SDKs, or raw REST. The workflow skill is the differentiator for builders, turning a goal like "enrich my leads" or "build a competitor tracker" into a multi-step plan grounded in 18 ready-made recipes, so an agent can string endpoints together instead of firing one-off queries.

## Usage

| You say | What happens |
|---|---|
| "Look up current pricing for X" | Loads linkup-search and runs a web search with the right depth and output type. |
| "Read this URL as clean Markdown" | Loads linkup-fetch and returns the page content as Markdown or typed JSON. |
| "Pull every speaker from this conference page" | Loads linkup-extract and returns NDJSON rows across pagination. |
| "Do a thorough competitive landscape" | Loads linkup-research and runs a multi-source investigation. |
| "Enrich these 200 companies" | Loads linkup-tasks and submits them as one async batch. |
| "Set up a competitor tracker" | Loads linkup-workflow and lays out the multi-step plan from a bundled recipe. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/LinkupPlatform/skills/main/skills/linkup-search/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/LinkupPlatform/skills/main/skills/linkup-workflow/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md for the endpoint and trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| linkup-search | Pass | Pass | Warn |
| linkup-fetch | Pass | Pass | Warn |
| linkup-extract | Pass | Pass | Warn |
| linkup-research | Pass | Pass | Warn |
| linkup-workflow | Pass | Pass | Warn |
| linkup-tasks | Pass | Pass | Warn |

The sample covers all 6 indexed listings, with 12 Pass and 6 Warn across the three scanners and no Fail cells. The six Warn cells all sit in the Snyk column; Gen Agent Trust Hub and Socket are clean across the suite.

## Limitations

- Snapshot data, verified 2026-12-30: 673 combined installs across 6 indexed listings; 8 GitHub stars; no LICENSE file; last pushed 2026-11-26. Counts drift over time.
- The repository ships no LICENSE file.
- Every skill needs a Linkup API key, and the extract endpoint is closed beta.
- These are knowledge modules, not tools; the agent still needs Linkup connected via MCP, the SDKs, or raw REST to make the calls.
- The repository is a thin distribution generated from the linkup-for-agents knowledge collection; browse that repository for the underlying knowledge and recipes.

## Related

- [DuckDuck Web Search Skill - Agent Web Search Setup](/hermes/skills/catalog/xsailor511-duckduck-web-search-setup)
- [Valyu Search Skills - Web Search and Research APIs](/hermes/skills/catalog/valyuai-skills-setup)
- [Ketch - Stateless Web Research CLI Setup](/hermes/skills/catalog/1broseidon-ketch-setup)
- [Brave Search Skills - Web Grounding for Agents](/hermes/skills/catalog/brave-search-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Default to linkup-search; reserve linkup-research for explicit exhaustive investigations.
- Use linkup-fetch when the URL is already known, and linkup-extract only for many rows across pagination.
- Batch recurring or many-input calls through linkup-tasks instead of looping.
- Start with linkup-workflow when the request is a goal, not a single query.
- Keep the Linkup API key out of prompts; connect Linkup via MCP so the agent never handles the key directly.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
