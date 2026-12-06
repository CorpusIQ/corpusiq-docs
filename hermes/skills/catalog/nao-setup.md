---
title: "nao Skills - Agentic BI Context Setup"
description: "getnao/nao: 1,934 installs across 9 listings; setup, rules, testing, audit and migration skills that build reliable context for an agentic BI agent."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nao-setup/"
robots: "index,follow"
last_updated: "2026-12-06"
tags: ["hermes skill", "agent skill", "skill setup", "business intelligence", "data", "analytics"]
---

# nao Skills - Setup Guide

**Source:** [getnao/nao](https://www.skills.sh/getnao/nao) via skills.sh - 1.9K combined installs across 9 indexed listings; first seen 2026-12-06 (morning sweep).

**GitHub:** [getnao/nao](https://github.com/getnao/nao), 2,053 stars, NOASSERTION license, branch main, last pushed 2026-12-06, not archived. Eleven SKILL.md files across skills/ and .claude/skills/, inside a large repository tree (about 4,000 files) that also ships the nao application itself.

**Category:** Analytics and Business-Intelligence Skills - context setup, rule authoring, context testing, audits, semantic layers and dashboard migration.

**Quality Tier:** 🟡 Yellow - the trust and Socket scanners pass every sampled skill, with Warn cells on three Snyk rows and no Fail.

nao is an open-source agentic BI tool: you build a context for your warehouse and it answers data questions in a chat interface. These skills are the operator manual for that context. `setup-context` bootstraps a project, gathers the warehouse and scope, writes nao_config.yaml, runs init and sync and generates the first RULES.md. `write-context-rules` owns the RULES.md template and routes metric queries. `create-context-tests` generates natural-language to SQL pairs and runs them, which is the only honest measure of whether the context works. `audit-context` reviews the whole context and returns ranked recommendations.

The rest extend an established context. `add-semantic-layer` wires dbt MetricFlow, a Snowflake semantic view or a nao YAML layer so metrics have one source of truth. `deploy-context` connects a context folder to a remote instance through GitHub Actions so every push to main runs nao deploy. `build-custom-charts` adds browser-rendered chart modules. `migrate-metabase` and `migrate-tableau-workbook` import existing dashboards into nao charts. The 2,053 stars make this one of the more popular publishers in the batch, and the recent push date confirms active development.

## Installation

```bash
# Install the nao CLI, then add the skills
pip install nao-core
nao skills add getnao/nao

# Or through the skills.sh CLI directly
npx skills add getnao/nao
```

`nao skills` is a thin wrapper around `npx skills` (Node.js 18+). After install, tell the agent to run setup-context to create a nao project on your warehouse.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| write-context-rules | 299 | Create or extend a nao project's RULES.md and route metric queries. |
| setup-context | 287 | Bootstrap a nao agent: warehouse, scope, nao_config.yaml, init, sync and first rules. |
| create-context-tests | 287 | Generate natural-language to SQL test pairs and run them as the quality benchmark. |
| audit-context | 287 | Diagnose context health and return ranked recommendations. |
| add-semantic-layer | 278 | Wire dbt MetricFlow, Snowflake or a nao YAML layer so metrics have one source. |
| deploy-context | 226 | Connect a context folder to a remote instance with GitHub Actions deploys. |
| build-custom-charts | 131 | Create and update browser-rendered chart modules in agent/charts. |

The remaining 2 indexed listings range from 69 to 70 installs (migrate-metabase and migrate-tableau-workbook).

## Why This Matters for Hermes Agents

An analytics agent is only as good as the context it is given, and most of the failure modes are context failures: a metric defined two ways, a table nobody documented, a schema the model guesses at. This suite makes context a first-class artifact with its own setup, rules, tests and audit. The test skill is the important one, because it turns "is the agent reliable" into a number you can move instead of a feeling. The semantic-layer skill attacks the same problem from the other side, pinning each metric to one definition. For a team pointing an agent at a warehouse, the deploy skill closes the loop so the team's instance always reflects the committed context. The tradeoff is real: nao is its own BI application, so this is a platform adoption, not a drop-in prompt.

## Usage

| You say | What happens |
|---|---|
| "Set up nao on our warehouse" | setup-context gathers scope, writes config and generates the first RULES.md. |
| "Improve our context rules" | write-context-rules extends RULES.md against the live metadata. |
| "Is the agent reliable?" | create-context-tests generates and runs natural-language to SQL pairs. |
| "Audit this context" | audit-context returns a structured report with ranked fixes. |
| "Route metrics through dbt" | add-semantic-layer installs the right MCP and rewires metric queries. |
| "Migrate our Metabase dashboards" | migrate-metabase imports dashboards and saved questions into nao charts. |

## Verification

```bash
# Confirm the CLI and skills
nao --version
ls ~/.claude/skills/ | grep -E 'setup-context|audit-context'
# Read the setup-context contract
curl -s https://raw.githubusercontent.com/getnao/nao/main/skills/setup-context/SKILL.md | head -n 12
```

## Security

skills.sh verdicts for sampled skills (verified Dec 6, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| write-context-rules | Pass | Pass | Warn |
| setup-context | Pass | Pass | Pass |
| create-context-tests | Pass | Pass | Pass |
| audit-context | Pass | Pass | Pass |
| add-semantic-layer | Pass | Pass | Pass |
| deploy-context | Pass | Pass | Warn |
| build-custom-charts | Pass | Pass | Pass |
| migrate-metabase | Warn | Pass | Warn |
| migrate-tableau-workbook | Pass | Pass | Pass |

Of the 27 sampled cells, 23 are Pass, 4 are Warn, and 0 are Fail (no sampled skill carries a Fail cell).

## Limitations

- Snapshot data, verified 2026-12-06: 1,934 combined installs across 9 indexed listings; 2,053 GitHub stars; NOASSERTION license; last pushed 2026-12-06. Counts drift over time.
- The license field is NOASSERTION, so confirm the actual terms in the repository LICENSE before commercial deployment.
- nao is a full BI application, not a prompt library; the skills assume the nao CLI and a nao project already exist or that setup-context will create one.
- The migration skills need the source system (Metabase, Tableau) to be reachable and exportable.
- Only 9 of the many files in the repo are indexed as skills; the application code is not part of the skill set.

## Related

- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run setup-context first and let it generate an initial RULES.md; the other skills build on that file.
- Measure before you optimize: create-context-tests gives you the baseline the audit recommendations improve on.
- Pin every metric to one definition early with add-semantic-layer; retrofitting is more work than starting there.
- Use deploy-context so the committed context is the deployed context; drift between repo and instance is the silent failure.
- Treat migrate-metabase as a one-time import; its two Warn cells are on the migration path, not the daily query path.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
