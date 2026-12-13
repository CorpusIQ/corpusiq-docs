---
title: "Microsoft SQL Skills - Azure Database Agent Setup"
description: "Microsoft SQL agent plugins: 7.7K combined installs across 95 listings for Azure SQL development, admin, migration, and Fabric Database Hub."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/microsoft-microsoft-sql/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "azure sql", "sql server", "database", "migration"]
---

# Microsoft SQL Skills - Setup Guide

**Source:** [microsoft/microsoft-sql](https://www.skills.sh/microsoft/microsoft-sql) via skills.sh - 7.7K combined installs across 95 indexed listings; first seen December 2026 (Dec 12, 2026 evening sweep)

**GitHub:** 81 stars, NOASSERTION license, `main` branch, last pushed 2026-12-03. Six plugins under `plugins/`: microsoft-sql, microsoft-azuresqldb-container, microsoft-sql-vscode, microsoft-sql-admin, microsoft-sql-migration, and microsoft-sql-fdh.

**Category:** Azure SQL Database development and operations, SQL Server administration, migration, and Fabric Database Hub.

**Quality Tier:** 🟠 Orange. 20 of 95 sampled skills, 3 scanners each: 56 Pass, 3 Warn, 1 Fail.

microsoft-sql is the installable marketplace for the Microsoft SQL product team's agent plugins, which package focused guidance and references for supported agent hosts. Skills are folders of instructions an agent discovers and loads when the task calls for them, with no special prompt syntax to remember.

The marketplace publishes six plugins. microsoft-sql is the complete Azure SQL Database workflow, microsoft-azuresqldb-container covers the local Azure SQL Database container, microsoft-sql-vscode is tailored to the MSSQL extension in Visual Studio Code, microsoft-sql-admin diagnoses a connected SQL Server or Azure SQL instance, microsoft-sql-migration plans and runs SQL Server to Azure migrations, and microsoft-sql-fdh reads Fabric Database Hub inventory and security posture.

## Installation

Register the repository as the `microsoft-sql` marketplace and install a plugin. Substitute another plugin ID (microsoft-sql-vscode, microsoft-sql-admin, microsoft-sql-migration, microsoft-sql-fdh, or microsoft-azuresqldb-container) for a workflow-specific bundle. None of the supported hosts requires cloning the repository.

GitHub Copilot CLI:

```bash
copilot plugin marketplace add microsoft/microsoft-sql
copilot plugin marketplace browse microsoft-sql
copilot plugin install microsoft-sql@microsoft-sql
```

Claude Code:

```text
/plugin marketplace add microsoft/microsoft-sql
/plugin install microsoft-sql@microsoft-sql
```

From a shell:

```bash
claude plugin marketplace add microsoft/microsoft-sql
claude plugin install microsoft-sql@microsoft-sql
```

OpenAI Codex CLI:

```bash
codex plugin marketplace add microsoft/microsoft-sql --ref main
codex plugin list --marketplace microsoft-sql --available --json
codex plugin add microsoft-sql@microsoft-sql
```

The administration plugin also ships configuration for the separately distributed SQL Tools MCP server; hosts that load plugin MCP servers launch its pinned NuGet package using `dnx` from the .NET SDK 10 or later.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| t-sql-correctness | 153 | Write, port or review T-SQL for Azure SQL Database: NULLs, NOT IN, integer division and wrong-looking results with no error. |
| prevent-sql-injection | 116 | Write or review dynamic SQL for injection: sp_executesql vs EXEC, dynamic ORDER BY or table names. |
| t-sql-upserts-merge | 108 | Write or review an upsert or MERGE: insert or update, ON CONFLICT, lost writes or 2627 under load. |
| read-execution-plan | 106 | Read an Azure SQL Database execution plan: what is expensive, why a scan, actual vs estimated rows, missing-index hints. |
| schema-migrations-safely | 96 | Check if a schema change is safe on a live database: add or alter a column, NOT NULL, deploys timing out, rollback. |
| design-azure-sql-schema | 95 | Create, review or port tables: key and string lengths, collation, identity gaps. |
| t-sql-json-and-openjson | 94 | Store, query or review JSON: json type or nvarchar(max), OPENJSON, JSON_VALUE returning NULL. |
| ef-core-azure-sql | 90 | Use EF Core against Azure SQL Database: retry, transactions, duplicate rows after a retry, JSON columns. |

The remaining 87 indexed listings range from 65 to 89 installs.

## Why This Matters for Hermes Agents

SQL guidance that silently transfers from one engine to another is a classic failure mode: Azure SQL Database, Azure SQL Managed Instance, Fabric SQL, and self-managed SQL Server have different features, limits, and management operations. These skills route to the owning capability, or state that it is not installed, rather than inventing support across a product boundary.

Beyond that boundary discipline, the higher-install skills encode verified behavior that general answers commonly get wrong: a unique index on nvarchar(1000) builds with only a warning, QUOTENAME returns NULL past 128 characters, and a bare MERGE loses writes under concurrency. For a Hermes agent writing or reviewing T-SQL, that is the difference between guidance that looks plausible and guidance that survives a real database.

Installation is one plugin, then ordinary requests. The six plugins map cleanly onto a Hermes agent's database work: the complete bundle for Azure SQL application development, the admin plugin for live diagnostics against a connected server, the migration plugin for SQL Server to Azure, and the Fabric Database Hub plugin for read-only estate posture.

## Usage

| You say | What happens |
|---|---|
| "Connect my Node app to Azure SQL Database without a password." | connect-from-typescript-and-node walks pool setup and passwordless Entra ID, or routes to prisma-azure-sql for Prisma. |
| "My report query took one second for months and now takes ten." | slow-query-investigation or read-execution-plan diagnoses the regression before any change is made. |
| "Design a concurrency-safe Azure SQL upsert for this table." | t-sql-upserts-merge reviews the MERGE and calls out the lost-write hazard under load. |
| "Add vector search to this table and make the query use the vector index." | vector-search-azure-sql guides the schema and the index-using query. |
| "Find the head blocker on this server and explain why sessions are waiting." | The admin plugin's blocking and wait-category skills identify the head blocker and the wait reason. |
| "Interview me to choose a SQL Server to Azure migration target and method." | recommend-migration-path walks the target and method decision. |

## Verification

List the marketplace to confirm the plugin is registered, then fetch one shipped SKILL.md from the `main` branch to review it before installing (returns 200):

```bash
copilot plugin marketplace browse microsoft-sql
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/microsoft/microsoft-sql/main/plugins/microsoft-sql/skills/t-sql-correctness/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 12, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| t-sql-correctness | Pass | Pass | Pass |
| prevent-sql-injection | Pass | Pass | Pass |
| t-sql-upserts-merge | Pass | Pass | Pass |
| read-execution-plan | Pass | Pass | Warn |
| schema-migrations-safely | Pass | Pass | Pass |
| design-azure-sql-schema | Pass | Pass | Pass |
| t-sql-json-and-openjson | Pass | Pass | Pass |
| ef-core-azure-sql | Pass | Pass | Pass |
| sql-database-projects | Pass | Pass | Pass |
| connect-from-typescript-and-node | Pass | Pass | Pass |
| connect-from-dotnet | Pass | Pass | Pass |
| azure-sql | Pass | Pass | Pass |
| rls-multi-tenant | Pass | Pass | Pass |
| prisma-azure-sql | Pass | Pass | Warn |
| validate-post-migration-data | Pass | Pass | Pass |
| bulk-load-and-bulk-copy | Pass | Pass | Pass |
| azuresql-db-testing | Pass | Pass | Pass |
| azuresql-db-seed | Pass | Pass | Fail |
| sqlalchemy-azure-sql | Pass | Pass | Pass |
| sql-backup-restore-to-azure-sql-vm-migration | Pass | Pass | Warn |

One sampled skill (azuresql-db-seed) carries a Snyk Fail, and three carry Snyk Warn cells; the Gen Agent Trust Hub and Socket Pass on all 20. The sample covers 20 of the 95 indexed listings.

## Limitations

- Snapshot data, verified December 12, 2026: 7,672 combined installs across 95 indexed listings; 81 GitHub stars; NOASSERTION; last pushed 2026-12-03. Counts drift over time.
- The GitHub license field reports NOASSERTION, while the README states the content is released under the MIT License; the separately downloaded SQL Tools MCP NuGet package has its own Microsoft software license terms.
- The complete and VS Code plugins primarily target Azure SQL Database; they do not silently treat Azure SQL Managed Instance, Fabric SQL, or self-managed SQL Server as the same product.
- Only 20 of 95 indexed listings were sampled for security verdicts; the remaining 75 have no published verdicts here.
- microsoft-sql-vscode deliberately excludes the Data API Builder configuration skills (dab-rest-and-graphql and azuresql-db-dab) and the build-app-on-azure-sql router so it does not compete with the MSSQL extension.

## Related

- [MariaDB Skills - Database Engineering for Agents](/hermes/skills/catalog/mariadb-skills-setup)
- [pg-aiguide - Postgres Skills from Timescale](/hermes/skills/catalog/pg-aiguide-setup)
- [Neon Postgres Skills - Database Design and Performance](/hermes/skills/catalog/neon-postgres-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only one of microsoft-sql or microsoft-sql-vscode: the VS Code plugin is tailored to the MSSQL extension and overlaps with the complete bundle.
- Add microsoft-sql-admin alongside microsoft-sql for live Query Store, blocking, deadlock, and resource diagnostics.
- The local Azure SQL Database container is for development and CI, not production hosting: it reports SERVERPROPERTY('EngineEdition') = 5 and is not the SQL Server container image.
- Review the SKILL.md files before installing; none of the supported hosts requires cloning the repository.
- For SSMS, copy the skills/ directory to one documented skill root and use only one location to avoid duplicates.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
