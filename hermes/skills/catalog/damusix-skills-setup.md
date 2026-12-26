---
title: "Damusix Skills - Niche Tool and Database Suite Setup"
description: "damusix/skills: 0.8K combined installs across 19 listings; reference skills for SQL databases, web frameworks and niche dev tools."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/damusix-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "sql server", "postgres", "web frameworks"]
---

# Damusix Skills - Setup Guide

**Source:** [damusix/skills](https://www.skills.sh/damusix/skills) via skills.sh - 0.8K combined installs across 19 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 62 stars, no LICENSE file, `main` branch, last pushed 2026-11-16, one `SKILL.md` folder per skill at the repo root with `references/` files, 479 files.
**Category:** Niche tool and database reference skills (SQL Server, PostgreSQL, web frameworks, CLI, testing)
**Quality Tier:** 🟠 Orange. 19 of 19 sampled skills, 3 scanners each: 52 Pass, 3 Warn, 2 Fail.

damusix/skills collects robust reference skills for packages that are underrepresented in mainstream AI training data. The 19 indexed listings center on SQL databases (SQL Server and PostgreSQL syntax, performance and writing guidelines), Node and web tooling (Hapi, HTMX, Joi, Google zx), plus CLI building, Hurl API testing, ast-grep code search and a Ghost theme kit. The author frames the repo as a way to use AI effectively with favorite niche tools.

The SQL skills are the deepest: the mssql-server and postgres skills each carry dozens of `references/` files covering syntax, indexes, internals and operations, and the writing-guidelines skills apply a consistent methodology for type-safe, access-controlled database design.

## Installation

Pick a skill from the list and install it by name:

```bash
npx skills add damusix/skills --skill mssql-server
```

Replace `mssql-server` with the skill name you want. Each skill is a top-level folder with its `SKILL.md` and `references/` files.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| htmx | 253 | Build HTMX interactions: hx-* attributes, swap behaviors, server-sent events and hypermedia UIs. |
| mssql-server | 190 | Write, tune and debug T-SQL plus SQL Server administration, security and index design. |
| sql-server-performance | 73 | Diagnose and fix T-SQL performance, index tuning, execution plans and locking. |
| postgres | 46 | PostgreSQL 14 to 18 reference for queries, indexes, MVCC, replication, tuning and extensions. |
| hapi | 39 | Build and debug @hapi/hapi servers: routes, plugins, auth, validation and caching. |
| google-zx-scripting | 37 | Write JavaScript shell scripts with Google's zx for automation and pipelines. |
| joi | 35 | Build joi schemas for validating input data with custom types and conditional rules. |
| sql-bi-reporting | 30 | Write T-SQL for BI: GROUPING SETS, pivots, time-series and CSV or JSON exports. |
| mssql-writing-guidelines | 27 | Author type-safe, access-controlled SQL Server application databases. |
| postgres-writing-guidelines | 20 | Apply the same writing methodology to PostgreSQL schemas, DDL and access control. |
| sql-ml-features | 17 | Extract ML-ready feature datasets from SQL Server for model training. |
| cli-building | 16 | Build TypeScript CLIs with citty, @clack/prompts and tab completion. |
| idef1x | 11 | Design IDEF1X data models: entities, key migration, normalization and subtypes. |
| hurl | 10 | Test HTTP APIs with the Hurl CLI using assertions, captures and CI reports. |
| ghost-theme | 10 | Build and deploy Ghost CMS themes with Handlebars templates. |
| arm-bandits-expert | 9 | Implement and evaluate multi-armed bandit algorithms for adaptive experiments. |

The remaining 3 indexed listings range from 3 to 8 installs.

## Why This Matters for Hermes Agents

The value here is depth on niche systems a general model is likely to get subtly wrong: SQL Server specifics like Hekaton, parameter sniffing and columnstore, or Postgres internals like MVCC, VACUUM and WAL. A Hermes agent writing T-SQL or Postgres DDL can load the matching skill and read the reference file for the exact topic instead of reconstructing it from memory. The writing-guidelines skills add a coherent standard on top, so schema, access control and migrations come out consistent across a project. The web and CLI skills round out the suite for Node, HTMX and TypeScript CLI work, each with its own `references/` so the agent loads only what the task needs.

## Usage

| You say | What happens |
|---|---|
| "Write a stored procedure for SQL Server" | Loads mssql-server and applies the reference for stored procedures and error handling. |
| "Why is this T-SQL query slow?" | Loads sql-server-performance and walks execution plans, indexes and wait stats. |
| "Design a Postgres schema for my app" | Loads postgres-writing-guidelines and applies naming, DDL and row-level security rules. |
| "Add HTMX to this page" | Loads htmx and wires hx-* attributes, swap strategies and SSE. |
| "Test my API with Hurl" | Loads hurl and writes assertions, captures and a CI report. |
| "Build a CLI in TypeScript" | Loads cli-building and scaffolds commands, prompts and tab completion with citty. |
| "Model this domain in IDEF1X" | Loads idef1x and walks entities, key migration and normalization decisions. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/damusix/skills/main/htmx/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/damusix/skills/main/postgres/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| htmx | Pass | Pass | Pass |
| mssql-server | Pass | Pass | Pass |
| sql-server-performance | Pass | Pass | Pass |
| postgres | Pass | Warn | Pass |
| hapi | Pass | Pass | Pass |
| google-zx-scripting | Pass | Pass | Pass |
| joi | Pass | Pass | Pass |
| sql-bi-reporting | Pass | Pass | Pass |
| mssql-writing-guidelines | Pass | Pass | Pass |
| postgres-writing-guidelines | Pass | Warn | Pass |
| sql-ml-features | Pass | Pass | Fail |
| cli-building | Fail | Pass | Pass |
| idef1x | Pass | Pass | Pass |
| hurl | Pass | Pass | Pass |
| ghost-theme | Pass | Warn | Pass |
| arm-bandits-expert | Pass | Pass | Pass |
| sql-writing-guidelines | Pass | Pass | Pass |
| ast-grep | Pass | Pass | Pass |
| mermaid-styling | Pass | Pass | Pass |

The sample covers all 19 indexed listings, with 52 Pass, 3 Warn and 2 Fail across the three scanners. The three Warn cells are postgres, postgres-writing-guidelines and ghost-theme under Socket. The two Fail cells are sql-ml-features (Snyk) and cli-building (Gen Agent Trust Hub). Check the skills.sh pages for those before production use.

## Limitations

- Snapshot data, verified 2026-12-25: 842 combined installs across 19 indexed listings; 62 GitHub stars; no LICENSE file; last pushed 2026-11-16. Counts drift over time.
- No LICENSE file at the repo root, so licensing is unresolved; treat the skills as community code pending your own review.
- Two Fail verdicts: sql-ml-features (Snyk) and cli-building (Gen Agent Trust Hub).
- The ghost-theme listing maps to a `ghost-themes/` directory in the tree (name drift), and idef1x is absent from the README's skill list.
- Some skills are undocumented in the README; their Use For cells come from each skill's own SKILL.md.

## Related

- [Agent Skills for Vibe Coding CLI - Setup Guide](/hermes/skills/catalog/agent-skills-4-vibe-coding-cli-setup)
- [Awesome QA Skills - Bilingual QA Testing Suite Setup](/hermes/skills/catalog/awesome-qa-skills-setup)
- [Neon AI Development Toolkit - Rules Setup](/hermes/skills/catalog/neondatabase-ai-rules-setup)
- [GitNexus - Code Intelligence Engine Skills Setup](/hermes/skills/catalog/abhigyanpatwari-gitnexus-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install per skill with `--skill <name>`; the suite is 19 skills and the SQL ones pull large `references/` trees.
- Let the postgres and postgres-writing-guidelines skills work together: one gives the reference, the other the design standard.
- For a slow query, load sql-server-performance before rewriting anything; it targets the plan, not the syntax.
- Check the security pages for sql-ml-features and cli-building before using either in production.
- Remember the naming drift: the README and listing say ghost-theme, but the directory is ghost-themes.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
