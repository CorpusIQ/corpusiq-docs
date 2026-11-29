---
title: "Confluent Agent Skills - Kafka and Flink Skill Suite"
description: "confluentinc/agent-skills: 1.6K combined installs. Confluent's AI skills for building Kafka, Flink and streaming data pipelines with coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/confluent-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-28"
tags: ["hermes skill", "agent skill", "skill setup", "apache kafka", "apache flink", "data streaming"]
---

# Confluent Agent Skills - Setup Guide

**Source:** [confluentinc/agent-skills](https://www.skills.sh/confluentinc/agent-skills) via skills.sh - 1.6K combined installs across 12 indexed listings; first seen Nov 28 2026 (evening sweep)

**GitHub:** [confluentinc/agent-skills](https://github.com/confluentinc/agent-skills) - 67 stars, Apache-2.0 license, branch main, last pushed 2026-11-11; skills live under `skills/<name>/SKILL.md` with `evals/` and `references/` beside each, plus `.claude-plugin/` and `.cursor-plugin/` manifests and a `tools/` directory for review and release scripts.

**Category:** Data streaming and event processing - Apache Kafka, Flink, Schema Registry, Confluent Cloud and WarpStream

**Quality Tier:** 🟡 Yellow - Apache-2.0 and 67 stars, but four of the 12 sampled listings carry a Warn cell (kafka-schema-registry on Socket; confluent-skill-creator, msk-migration and confluent-cloud-provider-integration on Snyk); no Fails across the sample.

Confluent Agent Skills is Confluent's official skill library for building data streaming applications and pipelines on Apache Kafka, Flink, Confluent Cloud and WarpStream. Each skill is a standalone SKILL.md under `skills/<name>/` with bundled `evals/` fixtures and `references/` material, so a coding agent gets guided assistance and code generation for production-ready Kafka producers and consumers, Kafka Streams topologies, Flink SQL and UDFs, Schema Registry registration, CDC pipelines and MSK migrations.

The skills.sh index lists all 12 skills at 1,608 combined installs, and every listing has a matching directory in the current tree, each shipping its own eval fixtures plus reference material. The repository also carries Claude and Cursor plugin manifests (`.claude-plugin/`, `.cursor-plugin/`) and a `tools/` directory with review and release scripts, so the suite works both as a Claude Code plugin and as individual skills installed through the skills CLI.

## Installation

The README offers two install paths: the skills CLI to pick specific skills, or a Claude Code plugin for the whole suite.

```bash
npx skills add confluentinc/agent-skills
```

Claude Code:

```text
/plugin marketplace add confluentinc/agent-skills
/plugin install streaming-skills-plugin@confluent-agent-skills
```

If you use IBM Bob, copy the skill into your `~/.bob/skills` folder so it loads on startup. After installing, open a project and ask your agent to build a Kafka producer or Flink application; the relevant skill activates based on the request.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| kafka-schema-registry | 218 | Scan a project for Kafka apps, extract schemas from data models, tag PII fields, generate Schema Registry Terraform and a migration report with rollout ordering. |
| developing-kafka-python-client | 201 | Scaffold a Python Kafka producer or consumer with confluent-kafka-python and Schema Registry serialization (Avro, JSON Schema or Protobuf). |
| kafka-streams-programming | 193 | Architect, build and debug JVM-embedded Kafka Streams apps: topology design, joins, windows, aggregations and production troubleshooting. |
| confluent-cloud-cdc-tableflow | 168 | Set up end-to-end CDC pipelines on Confluent Cloud with Debezium connectors, Flink transforms and Tableflow into Iceberg or Delta Lake. |
| confluent-skill-reviewer | 140 | Audit a Confluent agent skill against the Agent Skills spec, CLAUDE.md conventions and PR-template gates. |
| flink-udf | 139 | Build and deploy Apache Flink UDFs, UDTFs and PTFs in Java to Confluent Cloud or local Docker. |
| confluent-skill-creator | 134 | Create new Confluent-specific skills tested against real Cloud, Platform, Kafka or WarpStream environments. |
| developing-kafka-java-client | 126 | Scaffold a Java Kafka producer/consumer project with KafkaProducer and KafkaConsumer plus Schema Registry serialization. |
| msk-migration | 104 | Assess and plan an AWS MSK to Confluent Cloud migration: KCP scanning, cluster sizing and switchover planning. |
| confluent-cloud-flink-sql | 97 | Write, validate and debug Flink SQL on Confluent Cloud, enforcing the Confluent Cloud vs Apache Flink dialect boundary. |
| confluent-tuning-advisor | 75 | Read-only Kafka tuning for Confluent Cloud or Confluent Platform by latency, throughput, availability or durability. |
| confluent-cloud-provider-integration | 13 | Set up and validate a Confluent Cloud provider integration (AWS IAM, Azure Entra ID or Google Cloud) for connectors and Tableflow. |

All 12 indexed listings clear the 13-install threshold and appear in the table above.

## Why This Matters for Hermes Agents

Confluent Agent Skills is a clean reference for vendor-authored streaming skills: every SKILL.md bundles `evals/` fixtures (including mock repos and mock MSK environments) and a `references/` folder the skill lazy-loads, a layout a Hermes builder can copy for a domain skill suite of its own. The distribution story covers both a Claude Code plugin manifest and the skills CLI (`npx skills add`), so one repository reaches multiple agent runtimes. The cross-skill routing is worth studying: each SKILL.md names explicit trigger phrases and anti-triggers that hand work to the correct sibling (Flink SQL versus flink-udf versus CDC versus Kafka Streams), which keeps a multi-skill agent from stepping on itself. For agents doing real data work, the suite spans the full streaming path: client scaffolding in Python and Java, Schema Registry governance with PII tagging, Streams topologies, Flink SQL and UDFs, CDC into Iceberg or Delta Lake, and MSK-to-Confluent migration. The meta-skills (confluent-skill-creator and confluent-skill-reviewer) show how a vendor bootstraps its own skill ecosystem behind an evals-as-contract review gate.

## Usage

| You say | What happens |
|---|---|
| "Create a Kafka producer that sends user profile updates to Confluent Cloud" | Uses developing-kafka-python-client to scaffold a confluent-kafka-python producer with Schema Registry serialization. |
| "Write a Flink SQL job for my Confluent Cloud compute pool" | Uses confluent-cloud-flink-sql to validate the SQL against Confluent Cloud dialect traps. |
| "Migrate our AWS MSK cluster to Confluent Cloud" | Uses msk-migration to assess the cluster, size the target and plan the switchover. |
| "Add a custom Flink function to extend my SQL" | Uses flink-udf to build and deploy a Java UDF, UDTF or PTF. |
| "Stream database changes into Iceberg or Delta Lake" | Uses confluent-cloud-cdc-tableflow to set up the CDC pipeline with Tableflow. |
| "Scan our repo for Kafka apps and register the schemas" | Uses kafka-schema-registry to extract schemas, tag PII fields and generate Terraform. |
| "Audit a new Confluent skill before the PR merges" | Uses confluent-skill-reviewer to check it against the Agent Skills spec and CLAUDE.md conventions. |

## Verification

The skills live under `skills/<name>/SKILL.md` on branch main. Fetch one directly to review its frontmatter and instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/confluentinc/agent-skills/main/skills/kafka-schema-registry/SKILL.md
```

After a clone, confirm the skill directories and the plugin manifest:

```bash
git clone --depth 1 https://github.com/confluentinc/agent-skills.git /tmp/confluent-agent-skills
ls /tmp/confluent-agent-skills/skills/
cat /tmp/confluent-agent-skills/.claude-plugin/plugin.json
```

The skills directory holds 12 skill folders, each with its SKILL.md, an `evals/` directory and a `references/` directory.

## Security

skills.sh verdicts for sampled skills (verified Nov 28 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| kafka-schema-registry | Pass | Warn | Pass |
| developing-kafka-python-client | Pass | Pass | Pass |
| kafka-streams-programming | Pass | Pass | Pass |
| confluent-cloud-cdc-tableflow | Pass | Pass | Pass |
| confluent-skill-reviewer | Pass | Pass | Pass |
| flink-udf | Pass | Pass | Pass |
| confluent-skill-creator | Pass | Pass | Warn |
| developing-kafka-java-client | Pass | Pass | Pass |
| msk-migration | Pass | Pass | Warn |
| confluent-cloud-flink-sql | Pass | Pass | Pass |
| confluent-tuning-advisor | Pass | Pass | Pass |
| confluent-cloud-provider-integration | Pass | Pass | Warn |

All 12 indexed listings were sampled. This guide is Yellow because four listings carry a Warn cell and none carries a Fail: kafka-schema-registry (Socket) and confluent-skill-creator, msk-migration and confluent-cloud-provider-integration (Snyk).

## Limitations

- Snapshot data, verified Nov 28 2026: 1,608 combined installs across 12 indexed listings; 67 GitHub stars; Apache-2.0 license; last pushed 2026-11-11. Counts drift over time.
- Install counts are low across the board: the top listing has 218 installs and confluent-cloud-provider-integration has 13, so treat adoption as early despite official Confluent authorship.
- Generated code and configurations are guidance, not verified production output: Confluent's README states skill performance varies by model and all outputs should be reviewed and tested.
- The tuning advisor is advisory-only; it inspects configuration read-only and an administrator must apply any recommended changes.
- Several skills assume a Confluent Cloud or Confluent Platform context, and msk-migration is scoped to a single migration path (AWS MSK to Confluent Cloud).

## Related

- [Astronomer Agents - Airflow Data Engineering Setup](/hermes/skills/catalog/astronomer-agents-setup)
- [Dagster Skills - Data Orchestration Setup](/hermes/skills/catalog/dagster-skills-setup)
- [Neo4j Skills - Graph Database Agent Suite](/hermes/skills/catalog/neo4j-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer `npx skills add confluentinc/agent-skills` for reproducibility; the Claude plugin route installs the whole suite in one step.
- Read a SKILL.md before relying on it: each skill is a single frontmatter file whose `references/` folder holds the detail it lazy-loads.
- Use the trigger and anti-trigger phrases in each SKILL.md to confirm which sibling should handle a request before the agent routes it.
- confluent-skill-creator and confluent-skill-reviewer are meta-skills for building your own Confluent skills, not for using the products themselves.
- Treat this as an early-stage but official vendor suite: the signal is Confluent's authorship, not adoption volume.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
