---
title: "Grain SQL MCP - Query Databases With a Visible SQL Log"
description: "Local MCP for ten databases plus CSV, Parquet and JSON: read-only safe mode on by default, and the SQL and rows behind every agent query."
category: "Database & Data Engineering"
stars: "3 (pattrnlabs/grain at read 2026-12-29; program free and proprietary, plugin files MIT)"
added: 2026-12-29
source: "chatmcp/mcpso issue #11000 filed 2026-12-29T17:08:55Z; npm grain-tools 1.0.1 installed and driven over stdio 2026-12-29 18:02Z to 18:04Z (initialize, tools/list, resources/list, list_connectors, list_connections, run_query, request_folder_access, list_runs); npm record grain-tools 1.0.1 published 2026-12-29T10:57:40Z; official registry io.github.pattrnlabs/grain 1.0.1 (59 versions); GitHub pattrnlabs/grain and grain.tools/docs/mcp plus /docs/safe-mode read the same hour"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday-supplement, database, sql, duckdb, postgresql, sqlite, trino, read-only, local, stdio]
last_updated: "2026-12-29"
---

# Grain SQL MCP

**A local MCP server for the database you already run: ten connectors (PostgreSQL, MySQL, SQLite, DuckDB, SQL Server, Trino, Snowflake, BigQuery, StarRocks, Elasticsearch) plus CSV, Parquet and JSON files, read-only safe mode on by default, and every agent query shown with its SQL and its rows in the Grain panel.**

```
Server type:   Local (stdio, npm grain-tools 1.0.1)
Install:       npx -y grain-tools --stdio   (or the Grain installer plus: grain connect)
Auth:          none for the MCP surface; database passwords are typed in Grain's own workspace, never in chat
serverInfo:    grain-daemon-stdio 1.0.1, protocol 2025-06-18
Tools:         25 (query, schema, connection, saved-query and chart tools)
Resources:     2 (grain://guides/welcome, grain://skills/grain/SKILL)
Connectors:    10 database types, all reported ready (list_connectors)
Safe mode:     on by default; agent write SQL refused (sql_policy_agent_denied)
Registry:      io.github.pattrnlabs/grain 1.0.1 (59 versions, latest published 2026-12-29)
Repo:          github.com/pattrnlabs/grain (3 stars at read; program proprietary, plugin files MIT)
Docs:          grain.tools/docs/mcp · grain.tools/docs/safe-mode · grain.tools/docs/connectors
Vendor:        pattrnlabs (support@pattrnlabs.com), free with no account
```

## The handshake, measured

`npm install --prefix <dir> grain-tools@1.0.1` then `grain-tools --stdio` answered `initialize` **200** on protocol **2025-06-18** as **grain-daemon-stdio** **1.0.1**, with `resources` (listChanged), `tools` and `prompts` capabilities. The initialize instructions name the contract: *"Grain queries databases and local files: read_csv('/absolute/path/orders.csv'). Answer data questions with run_query and cite its result; a file's text or the schema alone is not an answer."* The same instructions say the standalone daemon runs in isolation mode, *"this private daemon is not connected to Grain editor surfaces, so runs will not appear in the user's results panel."*

`tools/list` returned **25** tools, `resources/list` **2** (`grain://guides/welcome` and `grain://skills/grain/SKILL`, the latter carrying the full agent procedure), `prompts/list` **0**. The `resources/read` on the skill returned a markdown procedure that tells the agent to call `list_connections` first and to query local data files through Grain rather than reading them with shell commands.

| Tool | Purpose |
|---|---|
| `run_query` | Run one SQL statement on `connectionId` or a `connectionProfile`; returns rows, schema, runId and timing |
| `list_connectors` | The 10 connector types with their configuration JSON schemas |
| `list_connections` | Saved connections plus the built-in Grain Engine entry for CSV, Parquet and JSON |
| `list_schemas`, `list_tables`, `describe_table` | Schema exploration on a connection or an ad-hoc `connectionProfile` |
| `create_connection_draft`, `finish_connection_draft`, `request_connection_credentials` | Connection setup without the password in chat; a one-time setup link is returned |
| `test_connection`, `delete_connection` | Connectivity test and connection removal |
| `list_queries`, `read_query`, `save_query`, `list_query_versions` | Saved `.sql` files in the queries folder, unsaved queries, version history |
| `get_run`, `get_result`, `list_runs`, `cancel_run`, `open_result_view` | Run history, paged result rows and cancellation |
| `render_chart`, `save_chart`, `list_charts` | Charts built from a finished run (the tool descriptions mark these Experimental) |
| `get_demo_dataset`, `request_folder_access` | Built-in demo data and folder approval (both Experimental) |

## Ten connectors, one built-in connection

`list_connectors` returned **10** connector types, each `ready: true`: **duckdb**, **trino**, **postgres**, **sqlite**, **mysql**, **starrocks**, **mssql**, **snowflake**, **bigquery**, **elasticsearch**. `list_connections` returned one entry, the built-in **Grain Engine** (`id: built-in-duckdb`) that queries CSV, Parquet and JSON files by absolute path (`SELECT * FROM read_csv('/path/orders.csv')`), and takes a `connectionProfile` with `databasePath` for a `.sqlite` or `.duckdb` file.

## Gates measured in the standalone daemon

- **Safe mode blocks agent writes.** `run_query` with `CREATE TABLE t AS SELECT 1 AS x` returned `isError` with `errorId` **sql_policy_agent_denied** and the message *"Safe mode blocked a write statement (CREATE). Safe mode permits read-only SQL only..."*.
- **Folders are shared by a person, not by the agent.** `run_query` against a CSV in a temp folder and against a SQLite `connectionProfile` both returned `errorCode` **folder_not_shared** with a workspace link (`http://localhost:<port>`). `request_folder_access` on that path answered `status: unavailable` with the same link. The docs describe the flow: Grain asks the person in the workspace with Allow and Deny buttons, the agent hears back within 45 seconds if no answer comes, and folders are managed under Settings, MCP server, Folders agents can read.
- **The demo dataset was not available standalone.** `get_demo_dataset` returned `errorKind: config`, `errorId: demo_dataset_unavailable`, "Demo dataset is unavailable" on the isolated daemon.
- **Defaults read from the daemon config:** `mcp.safeMode true`, `mcp.confirmWrites true`, `query.maxRows 10000`, `query.timeoutMs 300000`, `queryHistory.saveEnabled true` with `retentionDays 90` and `maxSizeMb 1024`, `telemetry.enabled true`, `agentFolderScope true`.

## What safe mode actually enforces

The vendor's safe-mode page classifies read-only as starting with `SELECT`, `SHOW`, `DESCRIBE`, `EXPLAIN` or `WITH` (SQL Server: `SELECT` and `WITH` only) and containing no write keyword, locking clause or blocked side-effect function. Write keywords include `ALTER`, `ATTACH`, `CALL`, `COPY`, `CREATE`, `DELETE`, `DROP`, `EXEC`, `EXECUTE`, `EXPORT`, `GRANT`, `INSERT`, `INSTALL`, `LOAD`, `MERGE`, `REPLACE`, `REVOKE`, `SET`, `TRUNCATE`, `UPDATE`, `VACUUM`. Multiple statements in one call are refused for agents, and an unknown SQL dialect fails closed.

The second barrier differs by connector: **PostgreSQL** sets `default_transaction_read_only`, **SQLite** loads the file in memory and never writes it back, **DuckDB** runs file queries in a read-only transaction. The other seven (MySQL, StarRocks, SQL Server, Trino, Snowflake, BigQuery, Elasticsearch) are **advised** only, meaning the classifier is the single boundary.

## Installation

```bash
# MCP server only, any MCP client
npx -y grain-tools --stdio

# Full desktop app with the Grain panel and connection manager
curl -fsSL https://grain.tools/install.sh | sh
grain connect
```

```json
{
  "mcpServers": {
    "grain": {
      "command": "npx",
      "args": ["-y", "grain-tools", "--stdio"]
    }
  }
}
```

The vendor's `grain connect` command registers Claude Desktop, Claude Code, VS Code, Cursor, Windsurf and Codex. Its docs say `grain --stdio` is the whole setup contract for every client and that Claude Desktop needs the full path to the `grain` binary.

## Why This Matters for Operators

An agent that answers a business question from a database is only as trustworthy as the query it ran. Grain's differentiating move is to show that query: agent runs appear in the Grain panel with the SQL text and the rows, alongside the operator's own saved `.sql` files.

Two design decisions make that safe to hand to an agent. Safe mode is on at install and a write statement from an agent is refused before it reaches the database, with an engine-level barrier on the three engines that can provide one. And the connection flow keeps credentials out of the conversation: the agent creates a draft, the person types the password on a local setup page, and the packaged bridge never sees stored passwords.

## Business Relevance

- **Operators running their own database** ask questions in plain language and check the SQL behind each answer in the panel.
- **Analysts** keep `.sql` files in the same workspace the agent reads, with version history per query.
- **Data teams** get one MCP surface across Postgres, MySQL, SQLite, DuckDB, SQL Server, Trino, Snowflake, BigQuery, StarRocks and Elasticsearch instead of one server per engine.
- **Finance and operations leads** can query CSV, Parquet and JSON exports without loading them into a warehouse, with the folder scope set by a person.
- **Consultants and agencies** can move between client databases without pasting connection strings into an agent chat.

## Integration with CorpusIQ

Grain sits on the database side while CorpusIQ's connectors sit on the SaaS side. A team can connect Stripe, QuickBooks, HubSpot and a GA4 property in CorpusIQ for the source-cited business answer, and point Grain at the warehouse (PostgreSQL, BigQuery, Snowflake) when the question needs row-level detail the SaaS APIs do not expose. Both are read-only by design: CorpusIQ retrieves from external sources without storing data, and Grain refuses agent writes while safe mode is on.

## Limitations

- **Brand new at 1.0.1**, released the same day as this listing, with **3** GitHub stars at read and no track record.
- **Not open source.** The Grain program is free and proprietary (plugin files MIT).
- **The standalone daemon cannot approve folders.** Local file queries returned `folder_not_shared` until a person allows the folder in the Grain workspace; a headless `npx` client is gated until that happens.
- **The demo dataset failed standalone** with `demo_dataset_unavailable`.
- **Advice-only safe mode on seven connectors.** MySQL, StarRocks, SQL Server, Trino, Snowflake, BigQuery and Elasticsearch rely on the SQL classifier; the vendor recommends a read-only database role there.
- **Telemetry is on by default** (anonymous usage data and redacted crash reports; the vendor states SQL text, results, credentials and table names are never included).
- **The chart tools are Experimental**, per the tool descriptions.

## FAQ

### Is Grain SQL free?

Yes, with no account. The repository README states Grain is free to use for personal and business work and that Grain has no hosted service and no AI model of its own. The npm package `grain-tools` 1.0.1 is public.

### Which databases does Grain SQL support?

Ten connectors, all reported ready by `list_connectors`: DuckDB, Trino, PostgreSQL, SQLite, MySQL, StarRocks, SQL Server, Snowflake, BigQuery and Elasticsearch. It also queries CSV, Parquet and JSON files through the built-in Grain Engine connection.

### Does safe mode really stop an agent from changing data?

On PostgreSQL, SQLite and DuckDB yes, with an engine-level barrier on top of the SQL classifier. On the other seven connectors the classifier is the only boundary, so connect with a role that has no write grants if that matters. Measured on this pass: a `CREATE TABLE` call was refused with `sql_policy_agent_denied`.

### Do database passwords reach the agent?

No. The connection flow returns a one-time setup link and the password is typed on a local page; the vendor's safe-mode page states an agent attached through the packaged bridge never sees stored passwords and cannot delete a saved connection.

### Why did a local file query return folder_not_shared?

Because the file sits outside the folders a person has shared with Grain. Grain asks the person in the workspace with Allow and Deny, or the folder is added under Settings, MCP server, Folders agents can read. The standalone `npx` daemon returned the same refusal with a workspace link.

## Related guides

- [SaturnSQL MCP - Ask Your Database from Any Agent](/hermes/mcp/servers/external/saturnsql-mcp)
- [SQL Server MCP - Multi-Instance DBA Console](/hermes/mcp/servers/external/sql-server-mcp)
- [Scribase MCP - Hosted Postgres for Coding Agents](/hermes/mcp/servers/external/scribase-mcp)
- [DataMask MCP - Postgres PII Masking Plan for Agents](/hermes/mcp/servers/external/datamask-mcp)
- [QuestDB MCP Server - Time-Series Database Queries](/hermes/mcp/servers/external/questdb-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
