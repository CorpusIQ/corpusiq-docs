---
title: "Atlas Skills - Database Schema as Code Setup"
description: "ariga/atlas: 1.5K combined installs across 14 listings; declarative schema migrations with schema-as-code workflows and per-database Atlas skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ariga-atlas-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "database migrations", "schema as code", "postgres", "mysql"]
---

# Atlas Skills - Setup Guide

**Source:** [ariga/atlas](https://www.skills.sh/ariga/atlas) via skills.sh - 1.5K combined installs across 14 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 8,884 stars, Apache-2.0 license, `master` branch, last pushed 2026-12-20, 14 skills in `skills/` (655 files).
**Category:** Database migrations / schema as code
**Quality Tier:** 🟠 Orange. 14 of 14 sampled skills, 3 scanners each: 38 Pass, 3 Warn, 1 Fail.

Atlas is a language-agnostic tool for managing and migrating database schemas with DevOps principles. It offers a declarative workflow that diffs the database against a desired HCL, SQL or ORM schema, and a versioned workflow that plans, lints and applies migration files. It ships 50+ safety analyzers, a schema testing framework and 16 ORM loaders across six languages.

The agent skills encode that expertise for coding assistants. A single `atlas` skill covers CLI workflows and Atlas Cloud operations, and 12 per-database skills carry the rules, edge cases and answers that differ per engine: PostgreSQL, MySQL, SQL Server, Oracle, Snowflake, Redshift, ClickHouse, Spanner, Databricks and Databricks Lakebase. An onboarding skill and a CI/CD skill round out the set.

## Installation

Install the CLI, then the skills. For Codex, Cursor or GitHub Copilot, from the repository root:

```bash
npx skills add ariga/atlas -a codex -y
```

For Claude Code:

```bash
claude plugin marketplace add ariga/atlas
claude plugin install atlas@ariga
```

The Atlas website maintains the current versions of these skills and copies them into `skills/` periodically, so re-check there before pinning.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| atlas | 133 | Schema management, migrations, data scripts and Atlas Cloud operations with the Atlas CLI. |
| atlas-postgres | 126 | PostgreSQL specifics: dev database, extensions, roles, sequences, enums, partitions and lock-safe migrations. |
| atlas-mysql | 120 | MySQL and MariaDB specifics: character sets, generated columns, online schema changes with gh-ost and pt-osc. |
| atlas-onboard | 118 | Guided onboarding of a repository onto Atlas, one verified stage at a time, from plan to production. |
| atlas-action | 116 | Atlas in CI/CD with GitHub Actions, GitLab CI, CircleCI, Bitbucket pipes and Azure DevOps. |
| atlas-operator | 108 | Atlas Kubernetes Operator setup: Helm, AtlasSchema and AtlasMigration resources, drift detection and GitOps. |
| atlas-clickhouse | 108 | ClickHouse specifics: login-only driver, cluster mode, table engines, sort keys and mutations. |
| atlas-spanner | 105 | Google Cloud Spanner specifics: GoogleSQL and PostgreSQL dialects, emulator and long-running schema changes. |
| atlas-snowflake | 105 | Snowflake specifics: dev database, table kinds, stages, pipes, tasks and tag-based masking. |
| atlas-redshift | 105 | Redshift specifics: login-only driver, Data API, distribution, sort keys and encodings. |
| atlas-mssql | 105 | SQL Server and Azure SQL specifics: Entra ID sign-in, GO batches, temporal columns and compatibility level. |
| atlas-oracle | 104 | Oracle Database specifics: PDB services, privileges, NUMBER and sequence pitfalls, PL/SQL packages. |
| atlas-databricks | 104 | Databricks specifics: Delta tables, Unity Catalog grants, streaming tables and functions. |
| atlas-lakebase | 71 | Databricks Lakebase specifics: the token data source, managed objects and drift checks. |

No indexed listings fall below the threshold; all 14 appear above.

## Why This Matters for Hermes Agents

Schema changes are where coding agents do the most irreversible damage, and Atlas is built around that exact responsibility. The skills carry the destructive-change analyzers, lock-safe migration patterns and engine-specific traps (no transactional DDL, identity columns, recreate-only changes) that a generic agent would otherwise discover in production.

The per-database split is the right structure. The `atlas` skill covers the workflow; each dialect skill carries only what differs on that engine, so the agent loads a small, relevant reference instead of a wall of database trivia. The onboard skill turns adoption into staged checkpoints the agent verifies itself, from dry runs to a recorded deployment.

For a Hermes agent that touches migrations, lints or drift, this is a knowledge layer to invoke rather than a tool to wrap.

## Usage

| You say | What happens |
|---|---|
| "Generate a migration for this schema change" | Runs the atlas skill to diff, plan and write the migration file. |
| "Lint my migrations before CI" | Runs `atlas migrate lint` with the dev database and reports destructive or data-dependent changes. |
| "Add this table on PostgreSQL safely" | Loads atlas-postgres for search_path, identity columns and lock-safe patterns. |
| "Onboard this repo to Atlas" | Runs atlas-onboard stage by stage, ending each on a self-run verification check. |
| "Deploy schema changes in Kubernetes" | Runs atlas-operator for Helm install, AtlasSchema resources and drift detection. |
| "Wire Atlas into GitHub Actions" | Runs atlas-action for migrate lint, push, diff, test, apply and drift in CI. |
| "Inspect the current schema" | Runs `atlas schema inspect` and converts the schema to HCL, JSON, SQL or Mermaid. |

## Verification

Confirm the two highest-install skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ariga/atlas/master/skills/atlas/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/ariga/atlas/master/skills/atlas-postgres/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| atlas | Pass | Pass | Pass |
| atlas-postgres | Pass | Pass | Fail |
| atlas-mysql | Pass | Pass | Pass |
| atlas-onboard | Pass | Pass | Pass |
| atlas-action | Pass | Warn | Pass |
| atlas-operator | Pass | Pass | Pass |
| atlas-clickhouse | Pass | Pass | Pass |
| atlas-spanner | Pass | Pass | Warn |
| atlas-snowflake | Pass | Pass | Warn |
| atlas-redshift | Pass | Pass | Pass |
| atlas-mssql | Pass | Pass | Pass |
| atlas-oracle | Pass | Pass | Pass |
| atlas-databricks | Pass | Pass | Pass |
| atlas-lakebase | Pass | Pass | Pass |

The sample covers 14 of 14 listings: every row passes the Gen Agent Trust Hub, atlas-action carries a Socket Warn, atlas-spanner and atlas-snowflake carry a Snyk Warn, and atlas-postgres carries a Snyk Fail. The skills orchestrate the Atlas CLI against live database credentials, so review the CLI's allowed-tools scope before granting it.

## Limitations

- Snapshot data, verified 2026-12-22: 1,528 combined installs across 14 indexed listings; 8,884 GitHub stars; Apache-2.0 license; last pushed 2026-12-20. Counts drift over time.
- The repository does not accept public pull requests, by design, to protect the pipeline that runs against production credentials.
- The default branch is `master`, not `main`; keep `master` in any raw fetch or clone command.
- The skills are maintained on the Atlas website and copied into `skills/` periodically, so the repo copy can lag the published version.
- Several per-database skills declare the same reference layout (custom-rules, dev-database, hcl, migrations, objects, security, testing); only the engine specifics differ.

## Related

- [pg-aiguide - Postgres Skills from Timescale](/hermes/skills/catalog/pg-aiguide-setup)
- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)
- [Claude Night Market - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/athola-claude-night-market-setup)
- [Awesome AI Agent Skills - 103-Skill Agent Library](/hermes/skills/catalog/awesome-ai-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always run against a dev database via `--dev-url` so Atlas can replay the migration plan safely.
- Load the engine skill only for the database you are actually touching; the atlas skill covers the shared workflow.
- Run `atlas migrate lint` before every apply; the 50+ analyzers catch destructive and data-dependent changes early.
- Keep migrations versioned in `migrations/` with an `atlas.sum` so CI can verify integrity.
- For Kubernetes, prefer the operator's AtlasMigration resources over ad-hoc `kubectl` applies.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
