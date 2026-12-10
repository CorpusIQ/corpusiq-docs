---
title: "VictoriaMetrics Skills - Observability and Query Setup"
description: "VictoriaMetrics/skills: 3.8K combined installs across 16 indexed listings; official skills for querying and operating VictoriaMetrics observability."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/victoriametrics-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-10"
tags: ["hermes skill", "agent skill", "skill setup", "observability", "victoriametrics", "promql"]
---

# VictoriaMetrics Skills - Setup Guide

**Source:** [VictoriaMetrics/skills](https://www.skills.sh/victoriametrics/skills) via skills.sh - 3.8K combined installs across 16 indexed listings; surfaced in the December 10, 2026 sweep

**GitHub:** [VictoriaMetrics/skills](https://github.com/VictoriaMetrics/skills), 64 stars, Apache-2.0 license, branch main, last pushed 2026-12-02, not archived. Skills are grouped under plugins/<plugin>/skills/<name>/SKILL.md for the query, diagnostics, vmanomaly, and docs plugins.

**Category:** Metrics, logs, and traces querying and observability for VictoriaMetrics.

**Quality Tier:** 🟡 Beta. 4 Warn cells across 8 sampled skills, no Fail; all sampled listings pass Gen Agent Trust Hub and Socket.

VictoriaMetrics/skills is the official agent skill collection for the VictoriaMetrics ecosystem, split into four plugins: query (metrics, logs, traces, alerts, rules), diagnostics (trace analysis, multi-signal investigations, cardinality, unused metrics, stream aggregation), vmanomaly (anomaly detection config, query, review, sizing), and docs (flag, API, and query lookup). Each skill is independently installable.

The skills are curl-driven and expect VM_* environment variables pointing at your endpoints, with credentials passed through a mode-0600 curl config file rather than command-line arguments so tokens stay out of process listings and agent transcripts.

## Installation

Install all skills:

```bash
npx skills add VictoriaMetrics/skills
```

Or install a specific skill:

```bash
npx skills add VictoriaMetrics/skills --skill victoriametrics-query
npx skills add VictoriaMetrics/skills --skill victorialogs-query
```

Claude Code plugin marketplace alternative:

```bash
/plugin marketplace add VictoriaMetrics/skills
/plugin install query@victoriametrics-tools
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| victoriametrics-query | 497 | Run PromQL/MetricsQL queries, discover metrics and labels, inspect alerts, rules, TSDB status, and debug configs. |
| victorialogs-query | 436 | Search logs with LogsQL, run stats queries, discover fields and streams, and analyze log volume. |
| investigating-with-observability | 368 | Orchestrate multi-signal investigations across metrics, logs, and traces with structured phases. |
| victoriametrics-cardinality-analysis | 366 | Analyze time series cardinality to find optimization opportunities (unused metrics, high-cardinality labels, histogram bloat). |
| victoriametrics-unused-metrics-analysis | 345 | Find unused and rarely-queried metrics, then suggest drop rules and relabel configs to reduce waste. |
| alertmanager-query | 339 | List active/silenced alerts, create and manage silences, and check alert inhibition state via the v2 API. |
| victoriatraces-query | 316 | Discover services and operations, search traces by duration and tags, retrieve traces by ID, and map dependencies. |
| vm-trace-analyzer | 303 | Analyze VictoriaMetrics query trace JSON to diagnose slow queries and produce performance reports. |
| stream-aggregation-helper | 223 | Design vmagent stream aggregation rules, generate YAML, plan rollout, and verify with vm_streamaggr_* metrics. |

The remaining 7 indexed listings range from 19 to 131 installs.

## Why This Matters for Hermes Agents

The collection turns raw PromQL, LogsQL, and trace querying into named, auditable steps an agent can follow, which is more reliable than regenerating query syntax from memory. The cardinality and unused-metrics skills give an agent a concrete cost-reduction workflow, producing drop rules and relabel configs instead of vague advice. The investigating-with-observability skill encodes a structured multi-signal investigation across metrics, logs, and traces, so an agent does not settle for the first signal it finds. The credentials-through-curl-config pattern is worth copying: tokens stay out of process listings and transcripts. The vmanomaly plugin is the strongest differentiator, covering anomaly detection configuration, review, and sizing in one place. For a Hermes builder, the main caveats are the VM_* environment variable requirements and the beta-tier status, so set the endpoints before relying on the query skills.

## Usage

| You say | What happens |
|---|---|
| What metrics are available for this service | victoriametrics-query runs MetricsQL label and series discovery against the endpoint. |
| Search logs for namespace production in the last hour | victorialogs-query runs a LogsQL query and returns matching log entries. |
| Why is this query slow | vm-trace-analyzer parses the query trace JSON and produces a bottleneck and optimization report. |
| Which metrics have the highest cardinality | victoriametrics-cardinality-analysis finds high-cardinality labels and histogram bloat and suggests relabeling. |
| Which alerts are firing right now | alertmanager-query lists active and silenced alerts via the v2 API. |
| Investigate why this pod is crash looping | investigating-with-observability runs a structured multi-signal investigation across metrics, logs, and traces. |
| Design stream aggregation for this metric | stream-aggregation-helper generates the vmagent rules YAML and plans the rollout. |

## Verification

```bash
npx skills list | grep -E 'victoriametrics|victorialogs|victoriatraces'
curl -sL https://raw.githubusercontent.com/VictoriaMetrics/skills/main/plugins/query/skills/victoriametrics-query/SKILL.md | head -20
```

The victoriametrics-query SKILL.md path resolves (HTTP 200), and the skills.sh source page resolves (HTTP 200).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-10) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| victoriametrics-query | Pass | Pass | Warn |
| victorialogs-query | Pass | Pass | Warn |
| investigating-with-observability | Pass | Pass | Warn |
| victoriametrics-cardinality-analysis | Pass | Pass | Pass |
| victoriametrics-unused-metrics-analysis | Pass | Pass | Pass |
| alertmanager-query | Pass | Pass | Pass |
| victoriatraces-query | Pass | Pass | Warn |
| vm-trace-analyzer | Pass | Pass | Pass |

8 of 16 indexed listings sampled carry real verdicts.

## Limitations

- Snapshot data, verified 2026-12-10: 3,815 combined installs across 16 indexed listings; 64 GitHub stars; Apache-2.0 license; last pushed 2026-12-02. Counts drift over time.
- The vmanomaly-sizing skill is experimental and targets v1.31.0+.
- The query skills expect VM_METRICS_URL, VM_LOGS_URL, VM_TRACES_URL, and related environment variables; unset endpoints make the curl calls return nothing.
- Credentials are passed through a curl config file; the older VM_AUTH_HEADER variable is no longer used by any skill.
- Security verdicts are sampled on 8 of 16 listings; re-check the security pages on skills.sh before production use.

## Related

- [SigNoz Agent Skills - Dashboards, Queries, Alerts](/hermes/skills/catalog/signoz-agent-skills-setup)
- [OpenTelemetry Agent Skills - Instrumentation and SDK Setup](/hermes/skills/catalog/ollygarden-opentelemetry-agent-skills-setup)
- [OpenSearch Agent Skills - Search and Observability](/hermes/skills/catalog/opensearch-project-opensearch-agent-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Set the VM_* environment variables before relying on the query skills; unset endpoints make the curl calls return nothing.
- Pass credentials through a mode-0600 curl config file and point VM_CURL_CONFIG at it instead of putting tokens in flags.
- Use victoriametrics-rules when a vmalert rule fired late or not at all; it is the rule-debugging counterpart to the query skill.
- Install per plugin with /plugin install if you only need one area, or per skill with --skill <name>.
- Treat the vmanomaly sizing skill as experimental (v1.31.0+) and confirm its estimates against your own workload.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
