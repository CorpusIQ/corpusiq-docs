---
title: "Data Engineering Agent Skills - 73 Pipeline Workflows Setup"
description: "vaquarkhan/data-engineering-agent-skills: 1,721 installs across 74 listings; 73 skills for data quality, contracts, CDC, backfills and warehouses."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/data-engineering-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "data engineering", "airflow", "kafka", "data quality"]
---

# Data Engineering Agent Skills - Setup Guide

**Source:** [vaquarkhan/data-engineering-agent-skills](https://www.skills.sh/vaquarkhan/data-engineering-agent-skills) via skills.sh - 1.7K combined installs across 74 indexed listings; first seen 2026-12-05 (evening sweep).

**GitHub:** [vaquarkhan/data-engineering-agent-skills](https://github.com/vaquarkhan/data-engineering-agent-skills), 72 stars, MIT license, branch main, last pushed 2026-06-13, not archived. 74 SKILL.md files in a 483-file tree. Under skills/<name>/, 73 workflows plus 14 platform presets, 11 MCP config templates and 13 starter packs.

**Category:** Data Engineering Skills - data quality, contracts, reconciliation, CDC, orchestration, backfills and warehouse design.

**Quality Tier:** 🟡 Yellow - the sampled skills pass all three scanners with no Fail verdicts at this snapshot.

A data engineering skill registry with the shape of a toolkit rather than a reading list: 73 workflows, 14 platform presets, 11 MCP config templates, 13 starter packs and 14 end-to-end examples, of which five are runnable. The workflows are the substance - data quality and contract testing, reconciliation and financial controls, source reliability, master data and entity resolution, warehouse and schema design, orchestration and backfills, schema evolution, Debezium and Kafka Connect CDC, semantic layer and metric governance.

The delivery wrapper is what separates it from a folder of prompts. The repository ships a validate-and-package workflow, release artefacts, a VS Code extension and a JetBrains plugin that install the same skill set inside the IDE, and every skill is written as an operating procedure with gates rather than a generic instruction. Safe backfill and replay orchestration gets its own skill because that is the operation that most often turns a data incident into a data loss.

## Installation

```bash
# Clone the registry
git clone https://github.com/vaquarkhan/data-engineering-agent-skills.git
cd data-engineering-agent-skills

# Copy workflows into your agent skills directory
cp -r skills/* ~/.claude/skills/

# Optional: install the toolkit dependencies
pip install -r requirements.txt
```

The README also documents a VS Code Marketplace extension and a JetBrains plugin for the same skill set, plus 14 platform presets that pre-wire the skill list for a specific stack. Start from a preset rather than installing all 73 workflows if you work in one warehouse.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| data-quality-and-contract-testing | 38 | Design and run data quality tests and dataset contracts before a pipeline ships. |
| data-reconciliation-and-financial-controls | 32 | Reconcile source and target totals with the controls a finance-facing pipeline needs. |
| using-data-engineering-agent-skills | 30 | Entry skill that routes from the task to the right workflow and preset. |
| python-data-engineering-and-pipeline-packaging | 29 | Package Python data pipelines with dependencies, entry points and reproducible environments. |
| source-reliability-and-extraction-resilience | 29 | Harden extraction against timeouts, partial reads and schema drift at the source. |
| master-data-and-entity-resolution | 29 | Resolve and deduplicate entities across systems into a governed master record. |
| warehouse-and-schema-design | 29 | Fact and dimension design, grain decisions and naming conventions for a warehouse. |
| orchestration-and-backfills | 28 | Dependency, retry and sensor design for Airflow-style DAGs and backfill runs. |
| schema-evolution-and-contract-migrations | 28 | Plan a schema change and its migration without breaking downstream consumers. |
| debezium-and-kafka-connect-cdc | 28 | Change data capture topology and connector configuration with Kafka Connect. |
| semantic-layer-and-metric-governance | 28 | Define metrics once in a semantic layer and govern their ownership. |

The remaining 63 indexed listings range from 19 to 27 installs.

## Why This Matters for Hermes Agents

Data pipelines fail in ways that look like success: a load that ran, a table that exists, a metric that moved for the wrong reason. These skills turn that into checkable procedure. The quality and reconciliation pair is the one to install first, because contract tests and total reconciliation catch the failures an agent would otherwise report as done. The backfill and replay skill matters for the same reason: an agent that can trigger a replay without a stop condition is a liability in a production warehouse. The preset mechanism also solves context bloat, since a stack-specific preset loads ten workflows instead of seventy-three.

## Usage

| You say | What happens |
|---|---|
| "Add contract tests to this ingestion job" | data-quality-and-contract-testing defines the tests and the failure behaviour. |
| "Reconcile the invoice totals between source and warehouse" | data-reconciliation-and-financial-controls compares totals and reports the gap. |
| "Design a star schema for orders" | warehouse-and-schema-design sets grain, dimensions and naming. |
| "Plan a backfill for last month" | orchestration-and-backfills produces a backfill plan with guardrails. |
| "Set up CDC from Postgres into Kafka" | debezium-and-kafka-connect-cdc writes the connector topology. |
| "Define revenue once for every team" | semantic-layer-and-metric-governance produces the metric definition and owner. |

## Verification

```bash
# Confirm a workflow landed
ls ~/.claude/skills/data-quality-and-contract-testing/SKILL.md
# Read the contract testing workflow
curl -s https://raw.githubusercontent.com/vaquarkhan/data-engineering-agent-skills/main/skills/data-quality-and-contract-testing/SKILL.md | head -n 12
# List available presets
curl -s https://api.github.com/repos/vaquarkhan/data-engineering-agent-skills/contents/presets | grep \"name\"
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| data-quality-and-contract-testing | Pass | Pass | Pass |
| data-reconciliation-and-financial-controls | Pass | Pass | Pass |
| using-data-engineering-agent-skills | Pass | Pass | Pass |
| python-data-engineering-and-pipeline-packaging | Pass | Pass | Pass |
| source-reliability-and-extraction-resilience | Pass | Pass | Pass |
| master-data-and-entity-resolution | Pass | Pass | Pass |
| warehouse-and-schema-design | Pass | Pass | Pass |
| orchestration-and-backfills | Pass | Pass | Pass |
| schema-evolution-and-contract-migrations | Pass | Pass | Pass |
| debezium-and-kafka-connect-cdc | Warn | Pass | Pass |
| semantic-layer-and-metric-governance | Pass | Pass | Pass |
| data-observability-and-sla-management | Pass | Pass | Pass |
| safe-backfill-and-replay-orchestration | Warn | Pass | Pass |
| data-specification | Pass | Pass | Pass |
| data-lake-and-zone-architecture | Pass | Pass | Pass |
| cdc-and-incremental-loading | Pass | Pass | Pass |
| duckdb-local-analytics-and-dev | Pass | Pass | Pass |
| data-catalog-and-discovery | Pass | Pass | Pass |
| airflow-and-workflow-orchestration | Pass | Pass | Pass |
| delta-lake-and-medallion-architecture | Pass | Pass | Pass |

Of the 60 sampled cells, 58 are Pass, 2 are Warn, and 0 are Fail; no sampled skill carries a Fail cell.

## Limitations

- Snapshot data, verified 2026-12-05: 1,721 combined installs across 74 indexed listings; 72 GitHub stars; MIT; last pushed 2026-06-13. Counts drift over time.
- The repository is a single-author project: 72 stars, last push 2026-06-13, so verify stack-specific commands against your platform version.
- The 74 indexed listings against 73 workflows leaves little drift, but presets and aliases are indexed inconsistently.
- Only five of the fourteen end-to-end examples are runnable; the rest are architecture blueprints.
- Nothing here replaces platform access controls: backfill and replay skills assume you already gate production credentials.
- The toolkit dependency file installs into a local environment; audit it before running against a work machine.

## Related

- [dbt Agent Skills - Official dbt Labs Analytics Suite Setup](/hermes/skills/catalog/dbt-agent-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with a platform preset instead of installing all 73 workflows; loading a narrow set keeps context predictable.
- Install data-quality-and-contract-testing and reconciliation first; they are the two that catch silent failures.
- Use the safe backfill skill for any replay, and define the stop condition before the run starts.
- Check a workflow against your warehouse version: the repo predates recent platform releases.
- Keep the VS Code or JetBrains plugin if you want the same skills inside the IDE rather than the CLI.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
