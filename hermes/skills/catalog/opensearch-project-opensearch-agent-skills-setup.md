---
title: "OpenSearch Agent Skills - Search and Observability"
description: "opensearch-project/opensearch-agent-skills: 1.2K combined installs across 14 indexed listings; skills for search and observability with OpenSearch."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/opensearch-project-opensearch-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skill setup", "opensearch", "search", "observability"]
---

# OpenSearch Agent Skills - Setup Guide

**Source:** [opensearch-project/opensearch-agent-skills](https://www.skills.sh/opensearch-project/opensearch-agent-skills) via skills.sh - 1.2K combined installs across 14 indexed listings; first seen December 8, 2026 (Dec 8 evening sweep)

**GitHub:** [opensearch-project/opensearch-agent-skills](https://github.com/opensearch-project/opensearch-agent-skills), 64 stars, Apache-2.0 license, branch main, last pushed 2026-11-18, not archived. Skills are organized in a tree under skills/opensearch-skills/ with a top-level router (SKILL.md), shared scripts and a CLI reference, and search, observability, ingest, and cloud category directories; solr-opensearch-migration-advisor is indexed but has no counterpart directory in the current tree.

**Category:** Search application and observability skills for OpenSearch.

**Quality Tier:** 🟠 Orange. 29 Pass, 11 Warn, 2 Fail across 14 sampled skills; opensearch-skills and aiven-setup each carry a Snyk Fail.

opensearch-project/opensearch-agent-skills is OpenSearch's own agent-skill collection for building search applications and analyzing observability data. A top-level meta-skill routes to category skills that cover search (BM25, semantic, vector, hybrid, agentic), observability (log analytics with PPL, trace analytics), local document ingestion via Docling, and cloud deployment on AWS and Aiven.

The collection runs its scripts directly with no MCP server required, but has real prerequisites: Python 3.11+ with uv, and Docker. The install index lists 14 skills; 6 carry 50 or more installs and appear in the table below, while the rest are narrow sub-skills plus one indexed name with no directory in the current tree.

## Installation

Install the whole collection:

```bash
npx skills add opensearch-project/opensearch-agent-skills
```

Install a specific skill with full depth:

```bash
npx skills add opensearch-project/opensearch-agent-skills@opensearch-launchpad --full-depth
```

Install options: `-a claude-code` targets a specific agent, `-g` installs globally, `--all` installs to all detected agents, and `--list` lists available skills before installing.

Claude Code community marketplace:

```
/plugin marketplace add anthropics/claude-plugins-community
/plugin install opensearch-agent-skills@claude-community
/reload-plugins
```

Prerequisites from the README: Python 3.11+ and uv, plus Docker installed and running. AWS credentials are optional, for the AWS deployment skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| opensearch-skills | 626 | Top-level meta-skill that routes to the search, observability, ingest, and cloud category skills. |
| opensearch-launchpad | 150 | Build search applications from scratch: BM25, semantic, hybrid, and agentic search. |
| log-analytics | 139 | Query and analyze logs in OpenSearch with PPL and Query DSL: error patterns and anomaly detection. |
| trace-analytics | 85 | Investigate distributed traces and spans in OpenSearch: slow spans, service maps, agent invocations. |
| solr-opensearch-migration-advisor | 65 | Solr to OpenSearch migration guidance; this indexed listing has no counterpart directory in the current tree. |
| aws-setup | 50 | Deploy to Amazon OpenSearch Service or Serverless, including Bedrock connectors and IAM roles. |

The remaining 8 indexed listings range from 1 to 26 installs.

## Why This Matters for Hermes Agents

Search and observability are two areas where agents commonly hallucinate API specifics. This collection grounds both: the search skills encode OpenSearch's own guidance for building semantic, vector, hybrid, and agentic search, and the observability skills teach PPL log queries and distributed trace investigation against real OpenSearch data. Because the meta-skill routes on intent, an agent gets pointed at the right category without the whole tree being loaded at once.

The collection also runs without an MCP server: skills drive the bundled Python scripts directly, which keeps setup light but brings real prerequisites (Python 3.11+, uv, Docker). For builders, the tree is a clean reference for a nested skill taxonomy, with a router skill, per-category skills, leaf sub-skills, and shared scripts that every category reuses.

## Usage

| You say | What happens |
|---|---|
| Build a semantic search app with OpenSearch | opensearch-launchpad walks index setup, embeddings, and hybrid and agentic search patterns. |
| Analyze these logs for error patterns | log-analytics queries logs with PPL and Query DSL for error patterns and anomalies. |
| Investigate this slow request across services | trace-analytics reconstructs distributed traces and slow spans from trace data. |
| Deploy my search app to AWS | aws-setup provisions an OpenSearch domain or serverless collection on AWS. |
| Deploy to Aiven instead | The cloud/aiven-setup skill provisions a managed OpenSearch service on Aiven. |
| Ingest these PDFs into a search index | ingest/document-processing converts PDFs into search-ready JSONL chunks with Docling. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/opensearch-project/opensearch-agent-skills/main/skills/opensearch-skills/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/opensearch-project/opensearch-agent-skills/main/skills/opensearch-skills/search/opensearch-launchpad/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/opensearch-project/opensearch-agent-skills
```

The opensearch-skills SKILL.md, the opensearch-launchpad SKILL.md, and the skills.sh source page all resolve (all three paths return 200).

## Security

skills.sh verdicts for sampled skills (verified December 8, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| opensearch-skills | Pass | Warn | Fail |
| opensearch-launchpad | Warn | Warn | Pass |
| log-analytics | Pass | Pass | Warn |
| trace-analytics | Pass | Warn | Warn |
| solr-opensearch-migration-advisor | Warn | Warn | Pass |
| aws-setup | Pass | Warn | Pass |
| observability | Pass | Pass | Pass |
| search | Pass | Pass | Pass |
| cloud | Pass | Pass | Pass |
| ingest | Pass | Pass | Pass |
| document-processing | Pass | Pass | Pass |
| managed-ingestion-service | Pass | Pass | Pass |
| aiven-setup | Pass | Warn | Fail |
| querying-opensearch-catalog-assets | Pass | Pass | Warn |

opensearch-skills and aiven-setup carry a Snyk Fail; 11 cells carry a Warn across Gen Agent Trust Hub, Socket, and Snyk.

## Limitations

- Snapshot data, verified December 8, 2026: 1,237 combined installs across 14 indexed listings; 64 GitHub stars; Apache-2.0 license; last pushed 2026-11-18. Counts drift over time.
- solr-opensearch-migration-advisor is indexed (65 installs) but has no counterpart directory in the current tree; its behavior is not documented in the repo.
- Eight of the fourteen listings sit below 50 installs; most are narrow sub-skills rather than entry points.
- Running the scripts requires Python 3.11+ with uv and Docker, which is more setup than a documentation-only skill.
- Security verdicts are sampled on all 14 listings; two carry a Snyk Fail and several carry Warnings, so review the pages before production use.

## Related

- [SigNoz Agent Skills - Dashboards, Queries, Alerts](/hermes/skills/catalog/signoz-agent-skills-setup)
- [OpenTelemetry Agent Skills - Instrumentation and SDK Setup](/hermes/skills/catalog/ollygarden-opentelemetry-agent-skills-setup)
- [Elastic Agent Skills - Elasticsearch and Kibana Suite](/hermes/skills/catalog/elastic-agent-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the full collection, then let the meta-skill route by intent; individual skills install with `@name --full-depth`.
- Run `--list` before installing so the agent can show you the available skills rather than installing blind.
- Have Docker and uv ready before asking for a search build, since the bundled scripts depend on both.
- Use the search category for relevance work and the observability category for log and trace questions, rather than treating them as one bucket.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
