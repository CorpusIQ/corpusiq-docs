---
title: "Stirrup - Agent Framework and Data Analysis Skill Setup"
description: "artificialanalysis/stirrup: 0.2K combined installs across 1 listing; a lightweight Python agent framework with a bundled Polars data analysis skill."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/artificialanalysis-stirrup-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "agent framework", "data analysis", "polars", "python"]
---

# Stirrup - Setup Guide

**Source:** [artificialanalysis/stirrup](https://www.skills.sh/artificialanalysis/stirrup) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 31, 2026 (morning sweep)
**GitHub:** 777 stars, MIT license, `main` branch, last pushed 2026-12-08, one skill (`skills/data_analysis/` with a SKILL.md, reference files and helper scripts) inside a Python agent framework, 144 files.
**Category:** Lightweight Python agent framework with a bundled data analysis skill
**Quality Tier:** 🟡 Yellow. No parsed skills.sh verdicts for the sampled skill; treat as community code pending your own review.

Stirrup is ArtificialAnalysis's lightweight framework and starting template for building agents. It is a Python package that works with the model rather than against it, ships the best practices of leading agents (context management, code execution, web tools, MCP, a skills system), and is fully customizable. skills.sh indexes a single listing, data_analysis, a Polars-based data analysis skill bundled in the repository.

The framework differs from opinionated agent frameworks by letting the model choose its own approach, similar to Claude Code. Installation is via pip or uv, and the data_analysis skill rides along in the same repository for tabular data work.

## Installation

The GitHub README documents the framework install via pip or uv; it carries no `npx skills add` line:

```bash
pip install stirrup          # or: uv add stirrup
pip install 'stirrup[all]'   # or: uv add 'stirrup[all]'
```

The skills.sh listing command is `npx skills add artificialanalysis/stirrup`, which installs the data_analysis skill. Individual extras (litellm, docker, e2b, mcp, browser) are documented in the GitHub README.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| data_analysis | 237 | High-performance data analysis with Polars: load, transform, aggregate, visualize and export CSV, JSON and Parquet data. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Most agent frameworks impose a workflow on the model; Stirrup's bet is the opposite, getting out of the way and letting the model choose its approach. For a Hermes agent, the value is a clean starting point that already wires the tools that matter: local code execution, web search and fetch, MCP client support, and automatic context summarization as limits approach. The skills system is a first-class extension point, and the bundled data_analysis skill shows the pattern: a SKILL.md plus reference docs and ready-to-run scripts.

The data_analysis skill is useful on its own for builders who do tabular work, because it pairs Polars speed with iteration checkpoints (shape, stats, transformations, charts, export) that keep an agent and a user aligned before each step. Since the skills.sh verdicts for data_analysis are not parsed, treat the listing as community code and review it before production use.

## Usage

| You say | What happens |
|---|---|
| "Analyze this CSV" | data_analysis loads the data with Polars and returns shape, columns and summary stats. |
| "Give me summary statistics" | data_analysis runs its summary stats helper over the dataset. |
| "Chart population over time" | data_analysis aggregates a time series and produces a chart. |
| "Build an agent that searches the web" | Stirrup's default tools provide web search, fetch and local code execution. |
| "Add a custom tool to my agent" | Stirrup's Tool interface defines tools with Pydantic parameters and an executor. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ArtificialAnalysis/Stirrup/main/skills/data_analysis/SKILL.md | head -8
```

After installing, confirm the package is present and read the skill's reference files under `skills/data_analysis/` (loading, aggregations, statistics, time series, transformations, visualization).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| data_analysis | not parsed | not parsed | not parsed |

The single sampled skill carries no parsed verdicts across Gen Agent Trust Hub, Socket and Snyk, so the security posture of this listing is unverified. Treat it as community code and check the skills.sh security page before production use.

## Limitations

- Snapshot data, verified 2026-12-31: 237 combined installs across 1 indexed listing; 777 GitHub stars; MIT; last pushed 2026-12-08. Counts drift over time.
- Only one listing (data_analysis) is indexed; the repository is primarily a Python agent framework, not a skills catalog.
- The skills.sh verdicts for data_analysis are all not parsed, so the security posture is unverified here.
- Installing the skill means pulling the full framework repository, since the skill is bundled rather than published on its own.
- Web search requires a BRAVE_API_KEY, and the default Quick Start example uses OpenRouter with OPENROUTER_API_KEY.

## Related

- [Eval Skills - AI Evaluation Workflows for Agents](/hermes/skills/catalog/hamelsmu-evals-skills-setup)
- [AI Evals Skills - Product-Specific Evaluations](/hermes/skills/catalog/ai-evals-skills-setup)
- [LangChain Skills Benchmarks - Agent Skill Design Testing](/hermes/skills/catalog/langchain-ai-skills-benchmarks-setup)
- [Opik Skills - LLM Observability and Evaluation Setup](/hermes/skills/catalog/opik-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the framework with pip or uv; the data_analysis skill is a bonus in the same repository.
- Set OPENROUTER_API_KEY (and BRAVE_API_KEY for search) before running the Quick Start example.
- Use the data_analysis skill for CSV, JSON and Parquet work instead of hand-writing Polars pipelines.
- Add optional components only as needed with the extras (litellm, docker, e2b, mcp, browser).
- Use Stirrup as a starting template by cloning and installing in editable mode for a fully customized agent.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
