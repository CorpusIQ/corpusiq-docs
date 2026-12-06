---
title: "MariaDB Skills - Database Engineering for Agents"
description: "mariadb/skills: 1,823 installs across 8 listings; MariaDB skills for query tuning, vectors, replication, temporal tables, MCP and migrations."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mariadb-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-06"
tags: ["hermes skill", "agent skill", "skill setup", "mariadb", "database", "sql"]
---

# MariaDB Skills - Setup Guide

**Source:** [mariadb/skills](https://www.skills.sh/mariadb/skills) via skills.sh - 1.8K combined installs across 8 indexed listings; first seen 2026-12-06 (morning sweep).

**GitHub:** [mariadb/skills](https://github.com/mariadb/skills), 21 stars, MIT license, branch main, last pushed 2026-11-11, not archived. Eight SKILL.md briefings at the repository root, one per topic, installed on the agent rather than on the database server.

**Category:** Database and Data Skills - MariaDB query optimization, features, vectors, replication, temporal tables, MCP and migration.

**Quality Tier:** 🟡 Yellow - the trust and Socket scanners pass every sampled skill, with Warn cells on three Snyk rows and no Fail.

This is the vendor's own knowledge set, and it exists because agents trained on MySQL keep getting MariaDB wrong. The premise is stated plainly in the README: MariaDB is not MySQL. The skills attack the places where that matters. `mysql-to-mariadb` covers the compatibility gaps in authentication plugins, JSON, GTID replication and SQL features; `oracle-to-mariadb` covers the PL/SQL compatibility path. `mariadb-query-optimization` covers indexing, EXPLAIN, pagination and histogram statistics with MariaDB-specific optimizer settings. `mariadb-features` lists what MariaDB does that MySQL does not.

The rest are newer MariaDB capabilities an agent is unlikely to know. `mariadb-vector` covers native vector support since 11.7 for RAG and semantic search, and it is emphatic that this is built in, not a plugin like pgvector. `mariadb-replication-and-ha` covers Galera, GTID, semi-synchronous and parallel replication, with a warning that MariaDB GTID is incompatible with MySQL GTID. `mariadb-system-versioned-tables` covers built-in temporal tables for audit trails and point-in-time queries. `mariadb-mcp` shows how to connect an agent to MariaDB over the Model Context Protocol so it can query schemas and run read-only SQL.

## Installation

```bash
# Interactive install, choose skills and agents
npx skills add mariadb/skills

# Install everything to Claude Code non-interactively
npx --yes skills add mariadb/skills -a claude-code -y
```

Skills install on the AI agent, not on your MariaDB server, so no database-side change is required. The mariadb-mcp skill is separate from the MariaDB MCP server it describes; read it before wiring the server.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| mariadb-query-optimization | 408 | Diagnose slow queries, design indexes and tune MariaDB optimizer settings with EXPLAIN. |
| mariadb-features | 374 | Learn what MariaDB does beyond MySQL, and review a codebase for MariaDB improvements. |
| mariadb-mcp | 212 | Connect an agent to MariaDB over MCP for schema queries and read-only SQL. |
| mysql-to-mariadb | 187 | Migrate a MySQL application and avoid the authentication, JSON and GTID differences. |
| mariadb-replication-and-ha | 177 | Set up Galera, GTID, semi-synchronous and parallel replication for high availability. |
| mariadb-system-versioned-tables | 171 | Track row history with built-in temporal tables for audit and point-in-time queries. |
| mariadb-vector | 168 | Build RAG and semantic search on native MariaDB vector columns since 11.7. |
| oracle-to-mariadb | 126 | Migrate Oracle schemas and PL/SQL to MariaDB through sql_mode=ORACLE. |

No indexed listings fall below the threshold; all 8 appear above.

## Why This Matters for Hermes Agents

An agent working on a MariaDB codebase defaults to MySQL assumptions unless told otherwise, and several of those assumptions are wrong in ways that break at runtime: GTID formats that do not interoperate, authentication plugins that differ, a vector feature that does not need an extension but is often "fixed" by installing one. This set is the corrective context. The migration skills are the highest-leverage for a builder moving off MySQL or Oracle, because they name the exact divergences instead of a generic "check compatibility". The MCP skill matters for anyone building an agent that queries a live MariaDB, since it defines the read-only access pattern. It is vendor-authored, so it is the most authoritative source for these behaviors short of the manual.

## Usage

| You say | What happens |
|---|---|
| "Why is this query slow on MariaDB?" | mariadb-query-optimization reads EXPLAIN and proposes indexes and settings. |
| "Can we use MariaDB vectors for RAG?" | mariadb-vector explains native 11.7 support without an extension. |
| "Migrate our MySQL app to MariaDB" | mysql-to-mariadb maps the authentication, JSON and GTID differences. |
| "Set up Galera for HA" | mariadb-replication-and-ha covers the cluster and app patterns. |
| "Add audit history to this table" | mariadb-system-versioned-tables applies temporal tables. |
| "Connect the agent to MariaDB" | mariadb-mcp wires the MCP server for schema and read-only SQL. |

## Verification

```bash
# Confirm the skill landed
ls ~/.claude/skills/ | grep mariadb
# Read the query-optimization contract
curl -s https://raw.githubusercontent.com/mariadb/skills/main/mariadb-query-optimization/SKILL.md | head -n 12
```

## Security

skills.sh verdicts for sampled skills (verified Dec 6, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| mariadb-query-optimization | Pass | Pass | Warn |
| mariadb-features | Pass | Pass | Pass |
| mariadb-mcp | Pass | Pass | Warn |
| mysql-to-mariadb | Pass | Pass | Pass |
| mariadb-replication-and-ha | Pass | Pass | Warn |
| mariadb-system-versioned-tables | Pass | Pass | Pass |
| mariadb-vector | Pass | Pass | Pass |
| oracle-to-mariadb | Pass | Pass | Pass |

Of the 24 sampled cells, 21 are Pass, 3 are Warn, and 0 are Fail (no sampled skill carries a Fail cell).

## Limitations

- Snapshot data, verified 2026-12-06: 1,823 combined installs across 8 indexed listings; 21 GitHub stars; MIT; last pushed 2026-11-11. Counts drift over time.
- These are knowledge briefings, not executable tooling; they inform the agent, and the mariadb-mcp server is a separate install.
- Version-specific behavior (vector support since 11.7, Galera requirements) must match your server version.
- Last push was 2026-11-11; newer MariaDB releases may carry features not yet covered.
- The migration skills are guides, not automated converters; expect manual work on complex schemas.

## Related

- [AgentSeek Skills - LangChain and LangSmith Dev Setup](/hermes/skills/catalog/agentseek-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load mariadb-features first if the agent keeps suggesting MySQL-only approaches.
- For vector work, do not install pgvector or any extension; native support is built in since 11.7.
- Keep mariadb-mcp's read-only pattern: let the agent query schemas and run SELECTs, not writes.
- Use the temporal-tables skill for audit trails instead of hand-rolled history triggers.
- The GTID incompatibility warning is worth repeating: MariaDB GTID does not interoperate with MySQL GTID.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
