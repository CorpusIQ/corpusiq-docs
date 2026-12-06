---
title: "Altimate Data Engineering Skills - dbt and Snowflake Setup"
description: "altimateai/data-engineering-skills: 399 installs across 17 listings; dbt model authoring, testing, refactoring and warehouse query optimization skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/altimateai-data-engineering-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "dbt", "snowflake", "data engineering", "sql"]
---

# Altimate Data Engineering Skills - Setup Guide

**Source:** [altimateai/data-engineering-skills](https://www.skills.sh/altimateai/data-engineering-skills) via skills.sh - 0.4K combined installs across 17 indexed listings; first seen 2026-12-05 (evening sweep).

**GitHub:** [altimateai/data-engineering-skills](https://github.com/altimateai/data-engineering-skills), 137 stars, MIT license, branch main, last pushed 2026-10-27, not archived. 17 SKILL.md files in a 57-file tree. Under skills/<name>/ for the dbt family, with separate plugin bundles for dbt-skills, snowflake-skills and altimate-code.

**Category:** Analytics Engineering Skills - dbt model development, testing and refactoring plus warehouse query optimization.

**Quality Tier:** 🟡 Yellow - most sampled skills are all-Pass, with Socket and Snyk Warn cells on the Snowflake-heavy rows and no Fail verdict.

Altimate AI ships its analytics-engineering skills as three installable plugin bundles: `dbt-skills` for model work, `snowflake-skills` for warehouse-specific operations, and `altimate-code` for the vendor s own tooling. The dbt family is the deep part - documenting, testing, refactoring, creating and migrating models, incremental development and debugging dbt errors - and the query-optimization family follows the same pattern: optimize a SQL text, optimize a query by id, and find the expensive queries first.

The install is a plugin marketplace rather than a folder copy, and the README separates what runs standalone from what needs the `altimate-code` CLI installed globally. That distinction matters in practice: the dbt and Snowflake skills describe procedure and can be used without the vendor tool, while the items that call the CLI detect a missing install and surface the exact command rather than failing quietly.

## Installation

```bash
# Claude Code: add the marketplace, then install the bundles you need
/plugin marketplace add AltimateAI/data-engineering-skills
/plugin install dbt-skills@data-engineering-skills
/plugin install snowflake-skills@data-engineering-skills

# Optional: the CLI behind the altimate-code skills
npm install -g altimate-code
```

Node 20 or newer is required for the `altimate-code` CLI. The README documents the CLI separately from the skills, so a dbt-only install can skip it entirely.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| documenting-dbt-models | 45 | Write and maintain model and column documentation from the SQL and schema. |
| testing-dbt-models | 41 | Add schema tests and data tests that match the model s contract. |
| refactoring-dbt-models | 40 | Restructure a model while preserving its output and tests. |
| creating-dbt-models | 39 | Scaffold a model with the project s conventions and dependencies. |
| migrating-sql-to-dbt | 37 | Convert existing SQL into a dbt model with refs and sources. |
| developing-incremental-models | 37 | Design or repair an incremental model with the right unique key and filter. |
| debugging-dbt-errors | 36 | Trace a dbt error to its cause in the model, macro or warehouse. |
| optimizing-query-text | 34 | Rewrite a SQL query for the target warehouse with the same result. |
| optimizing-query-by-id | 31 | Optimize a specific query using its warehouse query id and plan. |
| finding-expensive-queries | 30 | Find the queries and models consuming the most warehouse time and credits. |

The remaining 7 indexed listings range from 4 to 5 installs.

## Why This Matters for Hermes Agents

Analytics engineering is where an agent s SQL looks right and costs the most. An unpartitioned incremental model or a test-free refactor passes review and then burns warehouse credits or silently changes a metric. These skills attach the conventions that prevent that: incremental design with a key and filter, tests that match the model contract, and query optimization that starts from the actual plan rather than from guesses. The Snowflake rows also show the vendor boundary honestly - the more platform-specific a skill is, the more of its value sits behind the company s own CLI.

## Usage

| You say | What happens |
|---|---|
| "Document this dbt model and its columns" | documenting-dbt-models writes descriptions from the SQL and schema. |
| "Add tests for the new mart model" | testing-dbt-models adds schema and data tests matching the contract. |
| "Convert this SQL script into a dbt model" | migrating-sql-to-dbt produces the model with refs and sources. |
| "This incremental model is duplicating rows" | developing-incremental-models fixes the unique key and incremental filter. |
| "Why is this dbt run failing?" | debugging-dbt-errors traces the error to the model, macro or warehouse. |
| "Which queries cost us the most this week?" | finding-expensive-queries ranks by time and credits consumed. |

## Verification

```bash
# Confirm the dbt bundle landed
ls ~/.claude/skills/documenting-dbt-models/SKILL.md
# Read the testing contract
curl -s https://raw.githubusercontent.com/AltimateAI/data-engineering-skills/main/skills/testing-dbt-models/SKILL.md | head -n 12
# Check the plugin marketplace entry
curl -s https://raw.githubusercontent.com/AltimateAI/data-engineering-skills/main/.claude-plugin/marketplace.json
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| documenting-dbt-models | Pass | Pass | Pass |
| testing-dbt-models | Pass | Pass | Pass |
| refactoring-dbt-models | Pass | Pass | Pass |
| creating-dbt-models | Pass | Pass | Pass |
| migrating-sql-to-dbt | Pass | Pass | Pass |
| developing-incremental-models | Pass | Pass | Pass |
| debugging-dbt-errors | Pass | Pass | Pass |
| optimizing-query-text | Pass | Pass | Pass |
| optimizing-query-by-id | Pass | Pass | Pass |
| finding-expensive-queries | Pass | Pass | Pass |
| optimizing-databricks-sql | Pass | Pass | Pass |
| snowflake-query-optimization | Pass | Warn | Warn |
| end-to-end-snowflake-pipeline | Pass | Warn | Warn |
| mssql-to-snowflake-dbt-migration | Pass | Warn | Pass |
| dbt-model-enhancement | Pass | Warn | Warn |
| altimate-code | Pass | Warn | Pass |
| snowflake-dbt-model-refactoring | Pass | Pass | Pass |

Of the 51 sampled cells, 43 are Pass, 8 are Warn, and 0 are Fail; no sampled skill carries a Fail cell.

## Limitations

- Snapshot data, verified 2026-12-05: 399 combined installs across 17 indexed listings; 137 GitHub stars; MIT; last pushed 2026-10-27. Counts drift over time.
- Some skills require the `altimate-code` CLI (Node 20 or newer), which is a separate install and a vendor tool.
- 399 combined installs is a small snapshot: the suite is early and the install index is thin relative to the repository.
- Snowflake-specific skills assume that warehouse; dbt skills are warehouse-agnostic but the optimization rows are not.
- The vendor publishes three bundles, so the marketplace name and the bundle names differ and are easy to mix up in a command.
- Query optimization needs access to warehouse history or plans; without it the agent can only advise, not measure.

## Related

- [dbt Agent Skills - Official dbt Labs Analytics Suite Setup](/hermes/skills/catalog/dbt-agent-skills-setup)
- [Data Engineering Skills - Pipeline Workflow Setup](/hermes/skills/catalog/data-engineering-agent-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the bundle you need: dbt-skills, snowflake-skills and altimate-code are separate plugins.
- Start model work with testing-dbt-models, not after the model ships; the contract is cheaper to write first.
- Skip the altimate-code bundle if you do not want the vendor CLI; the dbt and Snowflake skills stand alone.
- Use finding-expensive-queries before optimizing a single statement; the biggest win is rarely the model you are looking at.
- Verify the marketplace path in your command: the repo name and the bundle names are not the same string.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
