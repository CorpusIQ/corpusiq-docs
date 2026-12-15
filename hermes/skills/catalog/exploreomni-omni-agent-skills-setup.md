---
title: "Omni Agent Skills - Analytics Semantic Layer Setup"
description: "Setup guide for exploreomni/omni-agent-skills: 2.1K combined installs across 12 listings; Omni Analytics modeling, queries, embeds and AI eval."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/exploreomni-omni-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "analytics", "semantic layer", "bi", "snowflake", "dbt"]
---

# Omni Agent Skills - Setup Guide

**Source:** [exploreomni/omni-agent-skills](https://www.skills.sh/exploreomni/omni-agent-skills) via skills.sh - 2.1K combined installs across 12 indexed listings; first seen December 2026 (Dec 14, 2026 evening sweep)

**GitHub:** 47 stars, license NOASSERTION (the README states Apache 2.0), `main` branch, last pushed 2026-12-14. Eleven production skills live at `skills/<name>/SKILL.md`, three integration skills under `skills/omni-integrations/skills/<name>/SKILL.md`, plus three agents and four Cursor rules.

**Category:** Analytics semantic layer and BI

**Quality Tier:** 🟠 Orange. 12 of 12 sampled skills, 3 scanners each: 24 Pass, 11 Warn, 1 Fail.

exploreomni/omni-agent-skills is the official Omni Analytics skill collection for Claude Code, Cursor, OpenAI Codex, Snowflake Cortex Code, and other skills.sh-compatible agents. One install target covers model exploration, querying, dashboard creation, semantic modeling, AI optimization, administration, and embed work, with an integrations plugin for Snowflake, Databricks, and dbt.

The repository ships 11 production skills, 3 specialized agents (analyst, modeler, admin), and 4 Cursor rules for API, YAML, terminology, and permissions consistency. The skills document a moving target: a maintenance agent re-checks them against each Omni CLI release and opens sync pull requests, recorded in CHANGELOG.md.

## Installation

Claude Code marketplace (recommended):

```
/plugin marketplace add exploreomni/omni-agent-skills
/plugin install omni-analytics@omni-analytics
```

To also install the integrations plugin (Snowflake Semantic Views and friends):

```
/plugin install omni-integrations@omni-analytics
```

skills.sh-compatible agents (Codex, Gemini CLI, Copilot, and others):

```bash
npx skills add exploreomni/omni-agent-skills
```

Install one skill directly:

```bash
npx skills add https://github.com/exploreomni/omni-agent-skills --skill omni-query
```

Cortex Code loads the skill folders directly into `.cortex/skills/`. The skills need the Omni CLI plus authentication:

```bash
curl -fsSL https://raw.githubusercontent.com/exploreomni/cli/main/install.sh | sh
omni config show
omni config use <profile-name>
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| omni-model-builder | 211 | Create and edit Omni semantic model YAML (views, topics, measures). |
| omni-content-builder | 211 | Build and manage Omni dashboards, documents, and apps programmatically. |
| omni-query | 197 | Run queries against Omni's semantic layer and chain multi-step analysis. |
| omni-model-explorer | 197 | Discover and inspect models, topics, fields, and relationships. |
| omni-ai-optimizer | 191 | Configure ai_context and settings so Blobby answers accurately. |
| omni-content-explorer | 190 | Find, browse, and organize dashboards, workbooks, and folders. |
| omni-embed | 187 | Embed Omni dashboards in external apps with signed URLs and themes. |
| omni-admin | 185 | Manage connections, users, groups, permissions, and schedules. |
| omni-ai-eval | 171 | Run judged evals to measure Omni AI query accuracy. |
| omni-to-snowflake-semantic-view | 143 | Convert an Omni topic into a Snowflake Semantic View YAML. |
| omni-to-databricks-metric-view | 141 | Convert an Omni topic into a Databricks Metric View. |
| omni-to-dbt-metricflow | 45 | Move Omni logic into dbt MetricFlow and fall back to dbt. |

No indexed listings fall below the threshold; all 12 appear above.

## Why This Matters for Hermes Agents

Official vendor skills for a semantic-layer product give an agent governed access to metrics, models, and dashboards rather than ad hoc SQL against raw tables. The division of labor is clean: omni-query reads and computes over data, omni-model-builder changes the model, omni-content-builder builds dashboards, and omni-admin handles access and schedules, so a Hermes agent can route a request to the right capability instead of guessing.

The AI layer is a first-class concern: omni-ai-optimizer tunes ai_context, fields, synonyms, and sample queries so Blobby answers accurately, and omni-ai-eval runs judged evals against a model or branch to measure regression risk before shipping a modeling change. That closes a loop most BI tooling leaves open.

The integrations plugin extends the same semantic layer into warehouse-native definitions, converting an Omni topic into a Snowflake Semantic View, a Databricks Metric View, or dbt MetricFlow YAML. That is a meaningful bridge for teams standardizing on dbt or Snowflake while still modeling in Omni.

## Usage

| You say | What happens |
|---|---|
| "What topics are in our Omni model?" | omni-model-explorer lists topics, fields, and relationships. |
| "Run revenue by month" | omni-query runs the query against the semantic layer. |
| "Add a customer-tier dimension to the users view" | omni-model-builder edits the model YAML. |
| "Build a dashboard showing revenue by month" | omni-content-builder creates the dashboard and its tiles. |
| "Give marketing access to the sales dashboard" | omni-admin sets permissions and user attributes. |
| "Embed this dashboard in our app" | omni-embed signs a URL and customizes the theme. |
| "Convert this topic to a Snowflake Semantic View" | omni-to-snowflake-semantic-view emits the YAML definition. |

## Verification

Probe one shipped skill on the `main` branch (returns 200):

```bash
curl -fsSL https://raw.githubusercontent.com/exploreomni/omni-agent-skills/main/skills/omni-query/SKILL.md | head -12
```

Eleven production skills live at `skills/<name>/SKILL.md`; the three integration skills sit under `skills/omni-integrations/skills/<name>/SKILL.md`. Confirm the Omni CLI is installed and a profile is selected (`omni config show`) before querying.

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| omni-model-builder | Pass | Pass | Warn |
| omni-content-builder | Pass | Pass | Warn |
| omni-query | Pass | Warn | Warn |
| omni-model-explorer | Pass | Pass | Warn |
| omni-ai-optimizer | Pass | Pass | Warn |
| omni-content-explorer | Pass | Pass | Warn |
| omni-embed | Pass | Pass | Warn |
| omni-admin | Pass | Pass | Warn |
| omni-ai-eval | Pass | Pass | Pass |
| omni-to-snowflake-semantic-view | Pass | Pass | Fail |
| omni-to-databricks-metric-view | Pass | Pass | Warn |
| omni-to-dbt-metricflow | Pass | Pass | Warn |

The sample covers 12 of 12 indexed listings.

## Limitations

- Snapshot data, verified December 14, 2026: 2,069 combined installs across 12 indexed listings; 47 GitHub stars; NOASSERTION; last pushed 2026-12-14. Counts drift over time.
- License metadata mismatch: GitHub reports NOASSERTION while the README states Apache 2.0 and the repository ships a LICENSE file.
- Snyk Fails on omni-to-snowflake-semantic-view and Warns on most other skills; Socket Warns on omni-query.
- The skills document a moving target: the Omni CLI ships and removes commands, and sync releases can lag a newer CLI. `omni <command> --help` is authoritative in that gap.
- The skills need the Omni CLI installed and authenticated; admin operations (schema refresh, permissions, schedules) require an Organization API Key.
- Index-vs-tree drift: the install index lists 12 skills, while the repository tree carries two more (omni-bi-import for Tableau, Power BI, Looker, and Sigma migration, and omni-ossie for Apache Ossie export) that skills.sh does not index.

## Related

- [dbt Agent Skills - Official dbt Labs Analytics Suite Setup](/hermes/skills/catalog/dbt-agent-skills-setup)
- [Metabase Skills - BI and Dashboard Agent Suite](/hermes/skills/catalog/metabase-skills-setup)
- [Altimate Data Engineering Skills - dbt and Snowflake Setup](/hermes/skills/catalog/altimateai-data-engineering-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the omni-integrations plugin separately if you need Snowflake, Databricks, or dbt exports.
- Run `omni config show` and `omni config use` to select a profile before querying.
- Reach for omni-query to read data, omni-content-builder to build dashboards, and omni-model-builder to change the model.
- Use an Organization API Key for schema refreshes, permissions, and schedules.
- When the CLI is newer than the documented sync, trust `omni <command> --help`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
