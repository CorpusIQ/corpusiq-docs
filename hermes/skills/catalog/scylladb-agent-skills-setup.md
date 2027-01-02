---
title: "ScyllaDB Agent Skills - Database Engineering Setup"
description: "scylladb/agent-skills: 0.3K combined installs across 8 listings; official ScyllaDB skills for data modeling, vector search, cloud and Kubernetes."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/scylladb-agent-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "scylladb", "database", "vector search", "kubernetes"]
---

# ScyllaDB Agent Skills - Setup Guide

**Source:** [scylladb/agent-skills](https://www.skills.sh/scylladb/agent-skills) via skills.sh - 0.3K combined installs across 8 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 9 stars, Apache-2.0 license, main branch, last pushed 2026-12-08, one skill per folder under `skills/` each with SKILL.md, references and scripts, 70 files.
**Category:** ScyllaDB database engineering: data modeling, vector search, cloud setup, Kubernetes, benchmarking and the Cloud MCP server
**Quality Tier:** 🟠 Orange. 8 of 8 sampled skills, 3 scanners each: 21 Pass, 2 Warn, 1 Fail.

ScyllaDB Agent Skills is the official collection of coding-agent skills for ScyllaDB, giving agents deep knowledge of the database without reading the whole manual. The skills cover CQL data modeling, vector and full-text search, cloud connection setup, Kubernetes operations, the DynamoDB-compatible Alternator API, benchmarking and the ScyllaDB Cloud MCP server.

The suite is arranged as a parent skill plus specialists: the `scylladb` skill is an overview and a map that routes to the right child skill, so an agent can start there and load only the area it needs.

## Installation

The README recommends installing the `scylladb` parent skill first, which gives the agent an overview and a map of the other skills:

```bash
npx skills add scylladb/agent-skills --skill scylladb
```

Install all skills, or pick specific ones:

```bash
npx skills add scylladb/agent-skills
npx skills add scylladb/agent-skills --skill scylladb-data-modeling
```

As a Claude Code plugin, run `/plugin install scylladb --marketplace scylladb/agent-skills`, which adds the skills plus the ScyllaDB Cloud MCP server. A Cursor plugin is also available on the Cursor Marketplace. For a manual install, clone the repo and copy the skill folders into your agent's skills directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| scylladb-data-modeling | 88 | CQL data modeling patterns and anti-patterns: partition keys, compaction, TTL, tombstones and LWT. |
| scylladb-vector-search | 62 | Vector and full-text search: embeddings, HNSW indexes, ANN queries, filtering, BM25 and hybrid search. |
| scylladb-cloud-setup | 57 | Connect to a ScyllaDB Cloud cluster: pick a driver, configure credentials and set the consistency level. |
| scylladb-cloud-mcp | 25 | Set up and use the ScyllaDB Cloud MCP server to manage clusters via AI agents. |
| scylladb-alternator | 19 | Build against the DynamoDB-compatible Alternator API: write isolation, load balancing and porting guidance. |
| scylladb-kubernetes | 18 | Deploy and operate ScyllaDB on Kubernetes via the ScyllaDB Operator. |
| scylladb | 16 | Overview of ScyllaDB and a map of the skills; the entry point for starting or migrating a project. |
| scylladb-benchmark | 14 | Run a repeatable cassandra-stress load test of a ScyllaDB Cloud cluster and write a report. |

No indexed listings fall below the threshold; all 8 appear above.

## Why This Matters for Hermes Agents

Database advice is where agents hurt themselves most: a schema that hot-partitions, a query that filters on the client, or a benchmark run against the wrong cluster shape. These skills encode ScyllaDB's own patterns and anti-patterns, so a Hermes agent designs a partition key correctly and catches ALLOW FILTERING and unpaged queries before they ship.

The parent-plus-specialists structure is the practical win: the `scylladb` skill routes to the right child instead of one giant prompt, which keeps context small and the answer specific. The data-modeling skill names the anti-patterns directly (hot partitions, large partitions, multi-partition batches), which is faster than an agent rediscovering them.

For builders wiring agents into operations, the Cloud MCP skill and the benchmark skill close the loop: an agent can manage clusters programmatically and then prove a cluster size is enough with a measured p99 report rather than a guess.

## Usage

| You say | What happens |
|---|---|
| "Design a schema for my time-series table" | Loads scylladb-data-modeling and applies query-first design with compaction and TTL guidance. |
| "Add vector search to my RAG app" | Loads scylladb-vector-search and configures embeddings, HNSW and ANN queries. |
| "Connect my Python app to ScyllaDB Cloud" | Loads scylladb-cloud-setup and picks the driver, version and credentials. |
| "Deploy ScyllaDB on Kubernetes" | Loads scylladb-kubernetes and configures the ScyllaDB Operator and ScyllaCluster. |
| "Benchmark my cluster's max throughput" | Loads scylladb-benchmark and runs a cassandra-stress test with a latency SLA. |
| "Port my DynamoDB app to ScyllaDB" | Loads scylladb-alternator and covers write isolation and load-balancing differences. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/scylladb/agent-skills/main/skills/scylladb/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/scylladb/agent-skills/main/skills/scylladb-data-modeling/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| scylladb-data-modeling | Pass | Pass | Warn |
| scylladb-vector-search | Pass | Pass | Pass |
| scylladb-cloud-setup | Pass | Pass | Pass |
| scylladb-cloud-mcp | Pass | Pass | Pass |
| scylladb-alternator | Pass | Pass | Pass |
| scylladb-kubernetes | Pass | Pass | Pass |
| scylladb | Pass | Pass | Warn |
| scylladb-benchmark | Pass | Pass | Fail |

The sample covers all 8 indexed listings, with 21 Pass, 2 Warn and 1 Fail across the three scanners. The single Fail cell is scylladb-benchmark on Snyk; the Warn cells are scylladb-data-modeling and scylladb on Snyk. The benchmark skill also calls the ScyllaDB Cloud REST API and AWS APIs with your credentials.

## Limitations

- Snapshot data, verified 2027-01-02: 299 combined installs across 8 indexed listings; 9 GitHub stars; Apache-2.0; last pushed 2026-12-08. Counts drift over time.
- The scylladb-benchmark skill carries a Snyk Fail and calls cloud and AWS APIs with your credentials; review it before use.
- The Cloud MCP server needs an optional ScyllaDB Cloud API token; without it the skills work but the MCP server does not connect.
- One description references a scylladb-java-driver-migration skill that is not in the current indexed listings; treat the catalog as the live source.
- The skills target ScyllaDB specifically; general SQL or other-database questions should route elsewhere.

## Related

- [CockroachDB Agent Skills - Operational Database Setup](/hermes/skills/catalog/cockroachdb-agent-skills-setup)
- [MariaDB Skills - Database Engineering for Agents](/hermes/skills/catalog/mariadb-skills-setup)
- [Altinity Skills - ClickHouse DBA and Dev Setup](/hermes/skills/catalog/altinity-skills-setup)
- [Materialize Agent Skills - Streaming SQL Setup](/hermes/skills/catalog/materializeinc-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the `scylladb` parent skill first; it maps to the specialist you actually need.
- Route schema design to scylladb-data-modeling and vector work to scylladb-vector-search instead of one general answer.
- Use the benchmark skill's default fast path to measure p99 at a target rate before trusting a cluster size.
- Keep the Cloud MCP token optional; the skills work without it, only the cluster-management server needs it.
- Run `./tests/validate-skills.sh` (requires Go) if you contribute or modify a skill locally.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
