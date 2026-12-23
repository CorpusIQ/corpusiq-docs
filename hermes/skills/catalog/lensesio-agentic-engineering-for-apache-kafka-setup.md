---
title: "Lenses.io Kafka Skills - Apache Kafka Agent Setup"
description: "lensesio/agentic-engineering-for-apache-kafka: 0.7K combined installs across 12 listings; Kafka topic audit, consumer lag, schema and security skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lensesio-agentic-engineering-for-apache-kafka-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "kafka", "streaming", "mcp"]
---

# Lenses.io Kafka Skills - Setup Guide

**Source:** [lensesio/agentic-engineering-for-apache-kafka](https://www.skills.sh/lensesio/agentic-engineering-for-apache-kafka) via skills.sh - 0.7K combined installs across 12 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 73 stars, MIT license, `main` branch, last pushed 2026-08-21, `skills/<name>/SKILL.md` layout with 49 files.
**Category:** Apache Kafka operations
**Quality Tier:** 🟡 Yellow. 12 of 12 sampled skills, 3 scanners each: 29 Pass, 7 Warn, 0 Fail.

This Lenses.io collection turns Claude Code and Cursor into Kafka-specialized assistants, pairing a Kafka MCP server (for live cluster access) with skills that teach the agent what to look for and how to fix it. Ten Kafka skills audit topics, consumer lag, schemas, connectors, DLQs, security and performance, and scaffold production clients and synthetic test data.

The skills follow the Anthropic open standard and are MCP-agnostic: they are tested against Lenses MCP but work with any Kafka MCP server exposing a similar tool surface. Two extra indexed listings (techdebt and commit-push-pr) carry a single install each and have no counterpart in the current tree.

## Installation

Claude Code: `/plugin marketplace add lensesio/agentic-engineering-for-apache-kafka` then `/plugin install kafka-skills@lensesio`. For Cursor, Codex, OpenCode and others:

```bash
npx skills add lensesio/agentic-engineering-for-apache-kafka
```

Install a single skill with `npx skills add lensesio/agentic-engineering-for-apache-kafka --skill kafka-topic-audit`, or add `-g` for a global install.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| kafka-perf-review | 78 | Review producer and consumer performance configs in the live cluster and codebase. |
| kafka-dlq-review | 77 | Review dead letter queue implementations for completeness and connector alignment. |
| kafka-consumer-lag | 77 | Analyze consumer group lag and diagnose causes with remediation suggestions. |
| kafka-topic-audit | 76 | Audit topic configs against best practices for replication, retention, partitions and naming. |
| kafka-schema-review | 76 | Review Avro, Protobuf and JSON Schema changes for compatibility and evolution. |
| kafka-security-audit | 73 | Audit authentication, encryption, ACLs and secrets across codebase and cluster. |
| kafka-connector-review | 63 | Review Kafka Connect configurations for error handling, DLQ setup and task health. |
| kafka-python-client | 54 | Scaffold a production-ready Python producer and consumer with confluent-kafka-python. |
| kafka-shadowtraffic | 44 | Generate a ShadowTraffic config and Docker command to seed a topic with synthetic data. |
| kafka-shadowtraffic-java | 41 | Scaffold a JUnit 5 TestContainers class that runs ShadowTraffic in-process. |
| techdebt | 1 | Indexed listing with no counterpart in the current repo tree; not described in the README. |
| commit-push-pr | 1 | Indexed listing with no counterpart in the current repo tree; not described in the README. |

No indexed listings fall below the table cutoff; all 12 appear above.

## Why This Matters for Hermes Agents

This collection is the clearest example of the skills-plus-MCP split: the MCP server grants access to the live cluster, and the skills grant the expertise of what to look for and how to remediate. Without the skills, an agent is a confident generalist that writes a consumer which compiles but mishandles deserialization and DLQs.

The audit skills encode concrete thresholds and remediation playbooks (topic naming, retention, replication, schema compatibility, security properties) rather than vague advice, so an agent can produce actionable findings from a single prompt instead of fifteen minutes of manual exploration.

For a Hermes agent, the MCP-agnostic design matters: the skills are portable across Kafka MCP servers, and the Python client skill discovers topic, partition count and schema from the cluster before scaffolding, which keeps generated code consistent with the real environment.

## Usage

| You say | What happens |
|---|---|
| "Run a topic audit on staging" | Uses kafka-topic-audit to check replication, retention, partitions and naming. |
| "Why are my consumers slow?" | Uses kafka-consumer-lag to diagnose lag causes and suggest remediation. |
| "Will this schema change break consumers?" | Uses kafka-schema-review to check compatibility and evolution. |
| "Build a Python consumer for the orders topic" | Uses kafka-python-client to scaffold a producer and consumer with tests. |
| "Is my cluster secure?" | Uses kafka-security-audit to check SASL, TLS, ACLs and secrets. |
| "Seed test data into my topic" | Uses kafka-shadowtraffic to generate a config and Docker command. |
| "Review my connector configs" | Uses kafka-connector-review to check error handling and DLQ setup. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/lensesio/agentic-engineering-for-apache-kafka/main/skills/kafka-perf-review/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/lensesio/agentic-engineering-for-apache-kafka/main/skills/kafka-topic-audit/SKILL.md | head -12
```

After installing, configure a Kafka MCP server (Lenses MCP recommended) and verify by asking "Run a topic audit on staging". Use the namespaced slash form `/kafka-skills:kafka-topic-audit` for explicit invocation.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| kafka-perf-review | Pass | Pass | Pass |
| kafka-dlq-review | Pass | Pass | Warn |
| kafka-consumer-lag | Pass | Pass | Warn |
| kafka-topic-audit | Pass | Pass | Warn |
| kafka-schema-review | Pass | Pass | Pass |
| kafka-security-audit | Pass | Pass | Pass |
| kafka-connector-review | Pass | Pass | Pass |
| kafka-python-client | Pass | Pass | Warn |
| kafka-shadowtraffic | Pass | Pass | Warn |
| kafka-shadowtraffic-java | Pass | Warn | Warn |
| techdebt | Pass | Pass | Pass |
| commit-push-pr | Pass | Pass | Pass |

The sample covers all 12 indexed listings. No listing carries a Fail; seven Warn verdicts sit on Socket or Snyk across six listings. The audit skills read cluster state and the Python and ShadowTraffic skills scaffold runnable code, so review them before granting cluster access.

## Limitations

- Snapshot data, verified 2026-12-22: 661 combined installs across 12 indexed listings; 73 GitHub stars; MIT license; last pushed 2026-08-21. Counts drift over time.
- Two indexed listings (techdebt and commit-push-pr) have no counterpart in the current tree and are not described in the README.
- The audit skills require a Kafka MCP server for live cluster access; without one they can only review the codebase.
- The Python client requires Python 3.10+ and confluent-kafka-python.

## Related

- [Confluent Agent Skills - Kafka and Flink Skill Suite](/hermes/skills/catalog/confluent-agent-skills-setup)
- [Beagle Skills - Agent Skill Marketplace Setup](/hermes/skills/catalog/beagle-setup)
- [Frappe Skills - ERP Development and Review](/hermes/skills/catalog/frappe-skills-setup)
- [Google ADK Python - Agent Development Kit Setup](/hermes/skills/catalog/google-adk-python-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Configure the Lenses MCP server (or any equivalent Kafka MCP) before first use; the skills discover topics and schemas from it.
- Use the namespaced slash form `/kafka-skills:kafka-topic-audit` for explicit invocation.
- The ten valid single-skill names are the kafka-* skills; techdebt and commit-push-pr are not in the current tree.
- Start with the free Lenses Community Edition to try the skills against a pre-configured single-broker cluster.
- Read TROUBLESHOOTING.md if a skill fails to load.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
