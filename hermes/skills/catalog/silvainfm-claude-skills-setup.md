---
title: "SilvainFM Claude Skills - Personal Agent Skills Setup"
description: "silvainfm/claude-skills: 1.4K combined installs across 37 listings; personal skills for Python data, web apps and SaaS marketing workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/silvainfm-claude-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "python data", "saas marketing", "skill authoring"]
---

# SilvainFM Claude Skills - Setup Guide

**Source:** [silvainfm/claude-skills](https://www.skills.sh/silvainfm/claude-skills) via skills.sh - 1.4K combined installs across 37 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 3 stars, no LICENSE file, `main` branch, last pushed 2026-08-04, one `SKILL.md` folder per skill at the repo root with optional `references/` and `scripts/`, 220 files.
**Category:** Multi-domain agent skills (Python data, web app frameworks, SaaS marketing, skill authoring)
**Quality Tier:** 🟡 Yellow. 20 of 37 sampled skills, 3 scanners each: 55 Pass, 5 Warn, 0 Fail.

silvainfm/claude-skills is a personal collection of Claude skills the author made and used. The 37 indexed listings span Python data tooling (DuckDB, Polars, Streamlit, Reflex, ReportLab), SaaS growth and marketing (pricing, copy, CRO, SEO, email), and skill authoring (skill-creator, skill-developer, mcp-builder). The tree also includes a Skill Seekers CLI for scraping documentation and packaging skills, though that tooling is separate from the indexed skill listings.

The data skills are reference-heavy: most pair a `SKILL.md` with `references/` files that carry API tables and worked patterns. The marketing skills are narrower prompts organized by growth tactic, and the authoring skills teach the 500-line rule, progressive disclosure and trigger patterns.

## Installation

The README carries no install commands, so install from the skills.sh listing:

```bash
npx skills add silvainfm/claude-skills
```

Install individual skills by name with `--skill <name>`. The data skills assume their Python library is present: streamlit, polars and reportlab install with `pip`, and the reflex-dev skill builds on `pip install reflex`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| duckdb | 322 | Run in-process SQL analytics on CSV, Parquet, JSON and DataFrames without loading data into memory. |
| streamlit | 318 | Build interactive Python web apps, dashboards and data visualizations with no HTML, CSS or JavaScript. |
| reflex-dev | 108 | Build full-stack Python web apps that compile to a React frontend and a FastAPI backend. |
| project-planner | 48 | Generate requirements, design and implementation-plan documents for a new software project. |
| polars | 37 | Fast Rust-based DataFrames for ETL, aggregations, joins and lazy pipelines on large datasets. |
| reportlab | 34 | Generate PDFs programmatically (invoices, reports, certificates) with the Canvas or Platypus API. |
| pricing-strategy | 23 | Set pricing, tiers, packaging and monetization strategy with research and tier structure. |
| marketing-ideas | 23 | Pick from 140 marketing approaches organized by category, matched to product stage and budget. |
| skill-developer | 21 | Create and manage Claude Code skills with triggers, hooks, enforcement levels and progressive disclosure. |
| ship-learn-next | 21 | Turn learning content into actionable implementation plans with the Ship-Learn-Next framework. |
| monaco-payslip-calculator | 20 | Calculate Monaco payslips with social security contributions, taxes and net salary. |
| article-extractor | 20 | Extract clean article text from a URL without ads, navigation or clutter. |
| webapp-testing | 19 | Test local web apps with Playwright: verify UI, debug behavior, capture screenshots and logs. |
| tapestry | 19 | Extract content from a URL and turn it into an action plan. |
| skill-creator | 19 | Create or update a skill with specialized knowledge, workflows and tool integrations. |
| mcp-builder | 19 | Build MCP servers in Python (FastMCP) or Node/TypeScript with evaluation-driven design. |

The remaining 21 indexed listings range from 15 to 17 installs.

## Why This Matters for Hermes Agents

A Hermes agent that builds data apps or runs growth work gets most of the value from a handful of these skills at once: duckdb for SQL over files, polars for fast DataFrames, streamlit or reflex for the app shell, and reportlab for the PDF artifact. The marketing tier covers the long tail of growth tactics with one skill per tactic, so the agent routes by task instead of loading one giant prompt. The authoring skills are the meta layer: skill-creator, skill-developer and mcp-builder let a builder extend the agent itself, following the 500-line rule and progressive disclosure. For an agent with a thin context budget, the per-skill structure means only the relevant `SKILL.md` and its references load, not the whole 37-skill suite.

## Usage

| You say | What happens |
|---|---|
| "Run SQL over this Parquet file" | Loads duckdb and runs aggregations in-process without loading the file into memory. |
| "Build a dashboard for these results" | Loads streamlit and scaffolds an interactive Python app with charts and widgets. |
| "Write an ETL pipeline in Polars" | Loads polars and produces a lazy, filter-early pipeline with joins and aggregations. |
| "Generate an invoice PDF" | Loads reportlab and builds the document with the Canvas or Platypus API. |
| "Give me five marketing ideas for my SaaS" | Loads marketing-ideas and picks approaches matched to stage, budget and timeline. |
| "Create a skill for this workflow" | Loads skill-creator and walks through frontmatter, triggers and reference files. |
| "Build an MCP server for this API" | Loads mcp-builder and drives research, implementation and evaluation phases. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/silvainfm/claude-skills/main/duckdb/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/silvainfm/claude-skills/main/streamlit/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| duckdb | Pass | Pass | Pass |
| streamlit | Pass | Pass | Pass |
| reflex-dev | Pass | Pass | Pass |
| project-planner | Pass | Pass | Pass |
| polars | Pass | Pass | Pass |
| reportlab | Pass | Pass | Pass |
| pricing-strategy | Pass | Pass | Pass |
| marketing-ideas | Pass | Pass | Pass |
| skill-developer | Pass | Pass | Pass |
| ship-learn-next | Pass | Pass | Pass |
| monaco-payslip-calculator | Pass | Pass | Pass |
| article-extractor | Pass | Pass | Warn |
| webapp-testing | Pass | Pass | Warn |
| tapestry | Warn | Pass | Warn |
| skill-creator | Pass | Pass | Pass |
| mcp-builder | Pass | Pass | Warn |
| marketing-psychology | Pass | Pass | Pass |
| copywriting | Pass | Pass | Pass |
| analytics-tracking | Pass | Pass | Pass |
| schema-markup | Pass | Pass | Pass |

The sample covers 20 of 37 indexed listings, with 55 Pass, 5 Warn and 0 Fail across the three scanners. The five Warn cells land in article-extractor, webapp-testing and mcp-builder (Snyk each) and tapestry (Gen Agent Trust Hub and Snyk). No Fail cells. The other 17 listings were not sampled, so check their skills.sh pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-25: 1,397 combined installs across 37 indexed listings; 3 GitHub stars; no LICENSE file; last pushed 2026-08-04. Counts drift over time.
- No LICENSE file at the repo root, so licensing is unresolved; treat the skills as personal community code pending your own review.
- Only 20 of the 37 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The README is one line and carries no install or usage guidance; skill descriptions come from each SKILL.md.
- The repo bundles a separate Skill Seekers CLI that is not part of the indexed skill listings.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Awesome AI Agent Skills - 103-Skill Agent Library](/hermes/skills/catalog/awesome-ai-agent-skills-setup)
- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)
- [Ckorhonen Claude Skills - Multi-Domain Agent Suite Setup](/hermes/skills/catalog/ckorhonen-claude-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; the suite is 37 skills and a short list routes more reliably.
- Pair duckdb with polars for SQL plus DataFrames, and with streamlit or reflex for the presentation layer.
- Treat the marketing skills as a routing index: ask for the outcome, not the skill name, and let the agent pick the tactic.
- Use skill-developer and skill-creator together with the repo's reference files when authoring your own skills.
- Keep SKILL.md files under 500 lines and push detail into `references/`, matching the repo's own convention.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
