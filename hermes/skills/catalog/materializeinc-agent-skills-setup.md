---
title: "Materialize Agent Skills - Streaming SQL Setup"
description: "MaterializeInc/agent-skills: 2.5K combined installs across 18 indexed listings; Materialize streaming SQL docs and deployment skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/materializeinc-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "materialize", "streaming sql", "data engineering"]
---

# Materialize Agent Skills - Setup Guide

**Source:** [MaterializeInc/agent-skills](https://www.skills.sh/materializeinc/agent-skills) via skills.sh - 2.5K combined installs across 18 indexed listings; surfaced in the December 11, 2026 morning sweep

**GitHub:** [MaterializeInc/agent-skills](https://github.com/MaterializeInc/agent-skills), 3 stars, NOASSERTION license, branch main, last pushed 2026-12-07, not archived. Skills live under skills/ as mz-prefixed SKILL.md files, with mz-docs and mz-health-check under .agents/skills/ and a plugins/mz-sql-lsp/ language-server plugin.

**Category:** Data engineering: Materialize streaming SQL documentation and deployment skills for a real-time analytics database.

**Quality Tier:** 🟠 Community. 10 of 18 listings sampled; mz-optimize-memory and materialize-terraform-self-managed carry Snyk Fails, with Socket or Snyk Warns on three other rows; NOASSERTION license.

Materialize is a streaming database for real-time analytics, and this is its official agent skill collection. The skills follow the Agent Skills Open Standard and activate automatically when a prompt matches their use case. The combined installs split across 18 indexed listings, but the active surface is smaller than it looks: the mz- prefix is the current naming scheme, so materialize-docs, mcp-developer-analysis, materialize-dbt, and the other pre-rename names are older copies that the README asks you to remove after a rename.

The strongest skills are the operational ones: mz-deploy drives the stage/wait/promote lifecycle for declarative SQL projects, mz-optimize-memory reduces compute-cluster memory with measured changes, mz-health-check analyzes an environment through the MCP Developer endpoint, and mz-docs fetches current Materialize documentation live from materialize.com. A separate mz-sql-lsp plugin registers a language server for .sql files so an agent resolves object references and columns with the LSP tool instead of grepping.

## Installation

Install all skills:

```bash
npx skills add MaterializeInc/agent-skills
```

If you installed before the mz- rename, remove the old copies so each skill appears once:

```bash
npx skills remove materialize-dbt materialize-debug-freshness materialize-terraform-provider materialize-terraform-self-managed mcp-developer-analysis
```

Claude Code and Codex can install all skills as one plugin named materialize (use one method or the other, or each skill loads twice):

```
/plugin marketplace add MaterializeInc/agent-skills
/plugin install materialize@materialize
```

```bash
codex plugin marketplace add MaterializeInc/agent-skills
codex plugin add materialize@materialize
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| materialize-docs | 532 | Materialize SQL, ingestion, and concept docs (pre-rename listing, now mz-docs). |
| mcp-developer-analysis | 289 | Environment analysis via the MCP Developer endpoint (pre-rename listing, now mz-health-check). |
| mz-docs | 221 | Materialize documentation for SQL syntax, ingestion, concepts, and best practices, fetched live. |
| mz-sql-navigation | 149 | Resolve object references, columns, and types in .sql files with the LSP tool. |
| mz-deploy | 147 | Manage a declarative SQL project and deploy changes through the stage/wait/promote lifecycle. |
| mz-optimize-memory | 142 | Reduce memory footprint and cost of Materialize compute clusters with measured changes. |

The remaining 12 indexed listings range from 5 to 129 installs.

## Why This Matters for Hermes Agents

Streaming SQL has sharp edges: freshness lag, memory pressure, arrangement sizing, and deployment conflicts that a general-purpose agent will fumble unless it has the domain rules in front of it. This collection is the vendor's own encoding of those rules, so the agent consults Materialize's docs and operational playbooks rather than reconstructing them. The mz-deploy skill is the standout for builders because it replaces ad-hoc DDL with a hash-based stage/wait/promote lifecycle, atomic ALTER ... SWAP promotion, and conflict detection, which is what makes a database change safe to ship through an agent. The memory and freshness skills turn vague complaints (a cluster that is OOMing, a view that is stale) into measurement-driven workflows with a specific diagnosis and a sized fix. The main caveats are the two Snyk Fails in the sample, the NOASSERTION license, and the rename churn, so verify the flagged skills and clean up old copies before relying on the suite.

## Usage

| You say | What happens |
|---|---|
| How do I create a Kafka source | mz-docs fetches the current Materialize docs page for sources. |
| Check my Materialize environment | mz-health-check runs the MCP Developer endpoint analysis. |
| Why is my materialized view stale | mz-debug-freshness traces lag from the view down to the operator. |
| Deploy these SQL changes safely | mz-deploy stages, waits, and promotes through the project lifecycle. |
| My cluster is OOMing | mz-optimize-memory measures arrangement memory and sizes a fix. |
| Manage Materialize with Terraform | mz-terraform-provider writes declarative resource configuration. |

## Verification

```bash
npx skills add MaterializeInc/agent-skills
npx skills list | grep 'mz-\|materialize'
curl -sL https://raw.githubusercontent.com/MaterializeInc/agent-skills/main/skills/mz-deploy/SKILL.md | head -12
```

The mz-deploy SKILL.md path resolves (HTTP 200), and the skills.sh source page resolves (HTTP 200).

## Security

skills.sh verdicts for sampled skills (verified December 11, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| materialize-docs | Pass | Warn | Pass |
| mcp-developer-analysis | Pass | Pass | Warn |
| mz-docs | Pass | Pass | Warn |
| mz-sql-navigation | Pass | Pass | Pass |
| mz-deploy | Pass | Pass | Pass |
| mz-optimize-memory | Pass | Pass | Fail |
| mz-health-check | Pass | Pass | Pass |
| mz-ontology-design | Pass | Pass | Pass |
| materialize-dbt | Pass | Pass | Pass |
| materialize-terraform-self-managed | Pass | Pass | Fail |

10 of 18 indexed listings sampled carry real verdicts. The two Fails are mz-optimize-memory and materialize-terraform-self-managed on Snyk; the rest are Pass or Warn.

## Limitations

- Snapshot data, verified December 11, 2026: 2,527 combined installs across 18 indexed listings; 3 GitHub stars; NOASSERTION license; last pushed 2026-12-07. Counts drift over time.
- Only 10 of 18 listings were sampled for security verdicts; the other 8 are unverified.
- The indexed names include pre-rename duplicates (materialize-docs vs mz-docs, mcp-developer-analysis vs mz-health-check, and several materialize- vs mz- pairs); remove the old copies after install so each skill appears once.
- mz-docs fetches documentation live from materialize.com, so it needs network access to materialize.com and returns nothing offline.
- The mz-sql-lsp plugin requires mz-deploy on PATH and a configured project.toml directory, so it is not a drop-in for every Materialize project.
- Two sampled skills carry Snyk Fails (mz-optimize-memory, materialize-terraform-self-managed); review their Snyk reports before production use.

## Related

- [Altimate Data Engineering Skills - dbt and Snowflake Setup](/hermes/skills/catalog/altimateai-data-engineering-skills-setup)
- [MariaDB Skills - Database Engineering for Agents](/hermes/skills/catalog/mariadb-skills-setup)
- [dbt Agent Skills - Official dbt Labs Analytics Suite Setup](/hermes/skills/catalog/dbt-agent-skills-setup)
- [Data Engineering Agent Skills - 73 Pipeline Workflows Setup](/hermes/skills/catalog/data-engineering-agent-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Remove the pre-rename skill copies after install, or the same skill fires twice under two names.
- Point mz-deploy at a directory containing project.toml; every other mz-deploy prompt is a no-op.
- Treat mz-optimize-memory as measured, not advisory: it runs experiments and packages verified changes rather than guessing at index tuning.
- Prefer mz-docs over the bundled materialize-docs copy; mz-docs fetches the docs live and stays current with the version that introduced each feature.
- Audit the two Snyk Fail skills before enabling them in an agent with cluster access.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
