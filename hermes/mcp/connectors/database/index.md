---
title: "CorpusIQ Database Connectors - CorpusIQ Docs"
description: "SQL and NoSQL database connectors for CorpusIQ MCP. Query PostgreSQL, SQL Server, Azure Cosmos DB, and MongoDB through AI agents with read-only access."
category: mcp
tags: [corpusiq, mcp-connector]
last_updated: 2026-11-30
canonical: "https://www.corpusiq.io/docs/hermes/mcp/connectors/database/"
robots: "index,follow"

---

# CorpusIQ Database Connectors

## What It Is

CorpusIQ connects to operational databases, giving AI agents read-only query access. Agents can explore schemas, run SELECT-style queries, and analyze data for an answer without modifying the source system.

## Connectors

| Connector | Description | Status |
|-----------|-------------|--------|
| PostgreSQL connector | Direct SQL queries, table listing, schema inspection | Available |
| Microsoft SQL Server connector | Direct SQL queries, table listing, schema inspection | Available |
| Azure Cosmos DB connector | SQL queries, container listing, partition-aware queries | Available |
| MongoDB connector | Document queries, collection listing | Request-only |

MySQL, MongoDB, and Supabase connectors are on the request list. Ask for one from the [connectors page](https://www.corpusiq.io/connectors).

## Quick Start

Add the connector through the [CorpusIQ dashboard](https://corpusiq.io/dashboard). SQL databases authenticate with a connection you control, scoped to a read-only database user; Azure Cosmos DB uses a read-only API key.

## See Also

- [All Connectors](/hermes/mcp/connectors)
- [External MCP Servers](/hermes/mcp/servers/external)
- [CorpusIQ Docs](https://corpusiq.io/docs)
