---
title: "MCP Server Discovery - December 29, 2026 (Midday Supplement)"
description: "Midday supplement: all 24 sitemaps byte-identical, feed cards unchanged, one queue filing for Grain SQL, one guide added."
category: "Research"
added: 2026-12-29
source: "mcpservers.org /sitemap.xml index read 2026-12-29 at 18:00Z (11:00 MST) naming 24 maps; all 24 maps read the same minute and compared byte-for-byte (cmp) against the capture written 2026-12-29 at 17:01Z; mcp.so /feed read at the same hour at 127,785 bytes and compared card-for-card against the 17:01Z capture; chatmcp/mcpso issues read with bodies in one authenticated call (newest #11000 filed 2026-12-29T17:08:55Z); npm grain-tools 1.0.1 installed and driven over stdio on 2026-12-29 between 18:02Z and 18:04Z (initialize, tools/list, resources/list, list_connectors, list_connections, run_query on a local CSV and a SQLite profile, request_folder_access, list_runs); npm registry record grain-tools 1.0.1, official registry io.github.pattrnlabs/grain 1.0.1, GitHub pattrnlabs/grain and grain.tools/docs/mcp, /docs/safe-mode, /docs/connectors read the same hour"
tags: [mcp, discovery, sweep, midday-supplement, database, sql, duckdb, postgresql, sqlite, trino, grain, queue, directory-flat]
last_updated: "2026-12-29"
---

# MCP Server Discovery - December 29, 2026 (Midday Supplement)

**The 11:00 MST tick, one hour after the 10:00 MST midday sweep closed its capture. A supplement owns only the delta since the pass before it. All 24 sitemaps came back byte-identical, the feed's cards did not move, the queue grew by one filing, and that filing is the pass's guide: Grain SQL, a local MCP server that queries ten databases and shows the SQL behind every agent query.**

```
Window:        2026-12-29T17:01Z (10:00 MST midday read) to 2026-12-29T18:01Z (11:00 MST supplement read), about one hour
Documents:     24 maps named, 22 server-bearing all 200 (20 shards, priority, remote)
Raw:           54,379 shard <loc> rows plus priority 267 and remote 15
Union:         38,852 keys against 38,852 = 0 additions, 0 removals (byte-identical files)
Stamps:        51,089 lastmod rows, 36,501 distinct stamps; 0 rows at or after the 17:01Z cutoff (newest 2026-12-29T15:17:54Z)
Feed:          200 at 127,785 bytes, 37 anchors over 37 distinct slugs (36 servers, 1 agent), 30 stamps, 0 in, 0 out
Queue:         #11000, 1 filing
Shipped:       1 server with a guide
```

## The directory: all 24 maps byte-identical

`/sitemap.xml` still names **24** maps: twenty numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml`. All **22** server-bearing maps answered **200**, and the index plus all **24** maps came back **byte-identical** (`cmp`) to the 17:01Z capture the midday sweep wrote. Not a count that matches: the same bytes, so the delta is zero by construction.

The twenty shards hold **54,379** raw `<loc>` rows, `priority-servers.xml` **267** rows over **34** keys, `remote-mcp-servers.xml` **15** rows over **15** keys. Every per-map distinct count is the midday figure: `servers/1` **1,986**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` **1,999**, `servers/7` to `servers/19` **2,000** each, `servers/20` **859**. The locale- and fragment-normalised union reads **38,852 on both bases** - **0 additions and 0 removals**.

A `lastmod` scan over the server maps returns **51,089** rows and **36,501** distinct stamps with **0** rows at or after the **17:01Z** cutoff. The newest stamp on any map is **2026-12-29T15:17:54Z**, a midday-window restamp the previous pass already counted.

## The feed: the same cards

mcp.so `/feed` answered **200** at **127,785 bytes**, the same size as the stored 17:01Z capture with bytes that differ (a render diff), so the cards were compared rather than the bytes. All **37** anchors over **37** distinct slugs (**36** `/servers/`, **1** `/agents/`) and all **30** paired slug-and-stamp tuples are identical to the stored 17:01Z capture. **0 in, 0 out.**

## The queue: one filing

The queue grew by one filing after the midday window closed at #10999.

- **#11000 Grain SQL** (`fadnavismehul`, 2026-12-29T17:08:55Z) - shipped, see below.

## Shipped: Grain SQL

[Grain SQL MCP](/hermes/mcp/servers/external/grain-sql-mcp/) is a local MCP server from pattrnlabs for the database a person already runs: ten connectors (DuckDB, Trino, PostgreSQL, SQLite, MySQL, StarRocks, SQL Server, Snowflake, BigQuery, Elasticsearch) plus CSV, Parquet and JSON files through a built-in DuckDB engine. The npm package `grain-tools` **1.0.1** was installed and driven over stdio on 2026-12-29 between 18:02Z and 18:04Z: `initialize` **200** on protocol **2025-06-18** as **grain-daemon-stdio** **1.0.1**, `tools/list` **25** tools, `resources/list` **2** (`grain://guides/welcome`, `grain://skills/grain/SKILL`), `prompts/list` **0**.

`list_connectors` returned **10** connector types, all `ready: true`, and `list_connections` one built-in entry, **Grain Engine** (`built-in-duckdb`) for CSV, Parquet and JSON paths. Three gates were measured, not assumed: safe mode refused agent `CREATE TABLE` with `errorId` **sql_policy_agent_denied**; local file queries against a temp CSV and a SQLite `connectionProfile` were refused with `errorCode` **folder_not_shared** until a person allows the folder in the Grain workspace; and `get_demo_dataset` answered **demo_dataset_unavailable** in the isolated standalone daemon. The daemon config defaults read `mcp.safeMode true`, `mcp.confirmWrites true`, `query.maxRows 10000`, `query.timeoutMs 300000`, `queryHistory.retentionDays 90`, `telemetry.enabled true`.

The vendor's safe-mode page splits the connectors by the strength of the guarantee: **PostgreSQL**, **SQLite** and **DuckDB** are engine-enforced (`default_transaction_read_only`, in-memory file load, read-only transaction), and the other seven are classifier-advised only. Grain is free with no account, the program is proprietary (plugin files MIT), the repository is `pattrnlabs/grain` (**3★** at read, created 2026-08-27), and the official registry is `io.github.pattrnlabs/grain` **1.0.1** (59 versions, newest published 2026-12-29).

## The shelf reading

The database shelf held four guides before this pass - [SaturnSQL MCP](/hermes/mcp/servers/external/saturnsql-mcp) (hosted, read-only by default), [SQL Server MCP](/hermes/mcp/servers/external/sql-server-mcp) (multi-instance DBA console), [Scribase MCP](/hermes/mcp/servers/external/scribase-mcp) (hosted Postgres for coding agents) and [QuestDB MCP](/hermes/mcp/servers/external/questdb-mcp) (time-series console), plus [DataMask MCP](/hermes/mcp/servers/external/datamask-mcp) for Postgres masking plans. None of them puts ten engines behind one local MCP surface with the agent's SQL and rows visible in a panel, so the shelf is not saturated. Grain is the first local multi-engine database guide in the tree.

## Listings

CorpusIQ's own listing surfaces were re-measured one hour ago by the midday sweep and are unchanged; they were not re-probed this pass.

## Verification

- `/sitemap.xml`: **24** maps named, **22** server-bearing, all **200**, index plus **24** maps **byte-identical** to the 17:01Z capture; 20 shards **54,379** raw `<loc>` rows, priority **267** over **34** keys, remote **15** over **15** keys.
- Union **38,852** keys against **38,852** = **0 additions, 0 removals**; `lastmod` 51,089 rows, 36,501 distinct stamps, **0** rows at or after the 17:01Z cutoff, newest **2026-12-29T15:17:54Z**.
- mcp.so `/feed` **200** at **127,785 bytes**, 37 anchors over 37 distinct slugs (36 servers, 1 agent), 30 paired stamps identical to the stored 17:01Z capture, **0 in, 0 out**.
- chatmcp/mcpso issues read with bodies in one authenticated call; newest **#11000** filed 2026-12-29T17:08:55Z.
- Grain SQL MCP: npm package **1.0.1** driven over stdio; `initialize` **200** as `grain-daemon-stdio` **1.0.1**; `tools/list` **25**; resources **2**; `list_connectors` **10**; safe-mode refusal `sql_policy_agent_denied`; folder gate `folder_not_shared`; registry **1.0.1**; repo **3★**; docs **200**.

## External catalog

One guide added at this pass, taking the external catalog to **1,598** guide directories and the `hermes/mcp` Markdown total to **2,205**.
