---
title: "CData CLI Skills - Data Connectivity Suite Setup"
description: "cdatasoftware/cli-skills: 0.5K combined installs across 5 listings; CData CLI skills to connect AI coding tools to SaaS and database data."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cdatasoftware-cli-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "data connectivity", "sql", "etl"]
---

# CData CLI Skills - Setup Guide

**Source:** [cdatasoftware/cli-skills](https://www.skills.sh/cdatasoftware/cli-skills) via skills.sh - 0.5K combined installs across 5 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 3 stars, MIT license, `main` branch, last pushed 2026-12-22, five skills under `skills/<name>/SKILL.md`, 8 files.
**Category:** Data connectivity for AI coding tools (SaaS, ERP and database access via CData drivers)
**Quality Tier:** 🟠 Orange. 5 of 5 sampled skills, 3 scanners each: 10 Pass, 1 Warn, 4 Fail.

CData CLI Skills are official CData skills for the CData CLI, letting AI coding agents read and write live data in Salesforce, NetSuite, Jira, SAP, QuickBooks and hundreds of other SaaS apps and databases through CData Drivers. cdata-cli is the discovery foundation; four build skills (python, java, adonet, odbc) generate application code against a chosen driver.

Each skill is a directory under `skills/` with a `SKILL.md` carrying YAML frontmatter and agent instructions, following the vercel-labs/skills standard. The cdata-cli skill starts discovery, and the build skills assume it for connection and SQL testing before generating code.

## Installation

Install all skills, or individual skills by name:

```bash
npx skills add CDataSoftware/cli-skills
npx skills add CDataSoftware/cli-skills --skill cdata-cli
```

The skills drive the `cdatacli` executable, a Java CLI that needs Java 17+. Install it with the OS script from downloads.cdata.com, then fetch drivers with `cdatacli drivers download`. The build skills assume cdata-cli for discovery, so install it alongside whichever build skill you need.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cdata-cli | 173 | Connect to SaaS and databases, explore schema, run SQL and manage JDBC drivers via cdatacli. |
| cdata-cli-odbc | 95 | Build Node.js and non-JVM apps with the CData ODBC Driver. |
| cdata-cli-python | 92 | Build Python apps with the CData Python Connector (DB-API 2.0). |
| cdata-cli-java | 91 | Build Java apps with the CData JDBC Driver. |
| cdata-cli-adonet | 85 | Build C# and .NET apps with the CData ADO.NET Data Provider. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

An agent that needs live business data usually has two bad options: hand-write a REST client against a SaaS API, or hallucinate schema and SQL. CData CLI Skills give it a third path: query the source with standard SQL through a driver, inspect tables and columns first, then generate app code in the target language. For a Hermes agent, this turns "connect to Salesforce and list open opportunities" into a scripted flow of driver download, connection, metadata inspection, SQL validation and code generation. The division of labor is clean: cdata-cli does discovery, and the build skill you pick emits code for Python, Java, .NET or ODBC consumers.

## Usage

| You say | What happens |
|---|---|
| "Connect to Salesforce and list open opportunities" | Loads cdata-cli, finds and activates the driver, then queries the schema and validates SQL. |
| "Build a Python app against NetSuite" | Loads cdata-cli-python and generates DB-API 2.0 code with the CData Python Connector. |
| "Build a Java service against Snowflake" | Loads cdata-cli-java and generates JDBC code. |
| "Pull Jira issues into a DataFrame" | Loads cdata-cli-python and reads the source through standard SQL into a DataFrame. |
| "Test a SQL query before writing app code" | Loads cdata-cli and runs the query in the terminal against the live connection. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/cdatasoftware/cli-skills/main/skills/cdata-cli/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/cdatasoftware/cli-skills/main/skills/cdata-cli-odbc/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cdata-cli | Fail | Pass | Fail |
| cdata-cli-odbc | Pass | Pass | Warn |
| cdata-cli-python | Pass | Pass | Fail |
| cdata-cli-java | Pass | Pass | Pass |
| cdata-cli-adonet | Pass | Pass | Fail |

The sample covers all 5 indexed listings, with 10 Pass, 1 Warn and 4 Fail across the three scanners. The four Fail cells land in cdata-cli (Gen Agent Trust Hub and Snyk), cdata-cli-python (Snyk) and cdata-cli-adonet (Snyk); cdata-cli-odbc carries the single Warn (Snyk). Re-check these pages before production use, especially since the skills execute the cdatacli driver machinery.

## Limitations

- Snapshot data, verified 2026-12-25: 536 combined installs across 5 indexed listings; 3 GitHub stars; MIT; last pushed 2026-12-22. Counts drift over time.
- Four Fail verdicts across the suite (cdata-cli, cdata-cli-python, cdata-cli-adonet); review before trusting them in production.
- The skills download, install and activate proprietary CData drivers, which need a license key and talk to CData's servers.
- README install commands use the CDataSoftware casing while the skills.sh source is lowercase cdatasoftware.
- The build skills assume cdata-cli is present; installing only a build skill leaves discovery missing.

## Related

- [pg-aiguide - Postgres Skills from Timescale](/hermes/skills/catalog/pg-aiguide-setup)
- [Neon Postgres Skills - Database Design and Performance](/hermes/skills/catalog/neon-postgres-skills-setup)
- [MariaDB Skills - Database Engineering for Agents](/hermes/skills/catalog/mariadb-skills-setup)
- [Microsoft SQL Skills - Azure Database Agent Setup](/hermes/skills/catalog/microsoft-microsoft-sql-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always install cdata-cli alongside a build skill; it tests the connection and SQL first.
- Install one build skill for the language you actually ship in, not all four.
- Use `cdatacli metadata tables` before writing code, so the agent works from the real schema.
- Keep the model key out of prompts; the driver activation uses the CData license flow.
- Set `CDATACLI_HOME` to pin where drivers live if the default per-user library directory does not suit your environment.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
