---
title: "KubeSense MCP Skills - Kubernetes Observability Setup"
description: "kubesense-ai/kubesense-mcp-skills: 1.6K combined installs across 13 indexed listings; KubeSense observability for logs, traces, metrics and SLOs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kubesense-ai-kubesense-mcp-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "kubernetes", "observability", "mcp"]
---

# KubeSense MCP Skills - Setup Guide

**Source:** [kubesense-ai/kubesense-mcp-skills](https://www.skills.sh/kubesense-ai/kubesense-mcp-skills) via skills.sh - 1.6K combined installs across 13 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 2 stars, no LICENSE file, `main` branch, last pushed 2026-12-10, 11 skill directories plus a root umbrella SKILL.md and a `drafts/` folder (36 files).
**Category:** Kubernetes / observability MCP
**Quality Tier:** 🟡 Yellow. 13 of 13 sampled skills, 3 scanners each: 35 Pass, 4 Warn, 0 Fail.

KubeSense ships observability skills for AI agents, grouped by telemetry surface: one skill per thing you query (logs, traces, metrics, RUM, SQL, SPL, infra, alerts, dashboards, SLOs) plus a hub skill for the shared tool layer. The same skills work across Claude Code, Cursor, OpenCode, Codex CLI, Gemini CLI and Windsurf.

The one detail that matters on install is the `--full-depth` flag: the repo has a root umbrella SKILL.md, and the installer stops there unless told to search deeper, silently finding 1 skill instead of 12. Every top-level directory with a SKILL.md is independently installable, and skills degrade gracefully by stating their own hard facts rather than depending on a sibling being installed.

## Installation

Always pass `--full-depth`; without it the installer stops at the root umbrella and reports 1 skill instead of 12:

```bash
npx skills add kubesense-ai/kubesense-mcp-skills --full-depth
```

For a single skill, name it and keep the flag:

```bash
npx skills add kubesense-ai/kubesense-mcp-skills --skill kubesense-dashboards --full-depth
```

Unattended installs pair `-y` with `-g`; `-y` alone falls back to project scope, so add `-g` for a global install:

```bash
npx skills add kubesense-ai/kubesense-mcp-skills --full-depth -g -y
```

Verify the install with `npx skills add kubesense-ai/kubesense-mcp-skills --list --full-depth`, which should report 12 skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| kubesense-mcp | 172 | Tool layer: connection, auth, full tool inventory, WHERE and field-name contract. |
| kubesense-dashboards | 168 | Create and edit dashboards over metrics, logs, traces, RUM and host maps. |
| kubesense-alerts | 167 | Survey, inspect and create alerts; migrate Datadog monitors. |
| kubesense-metrics | 154 | PromQL/MetricsQL over Kubernetes, infrastructure and cloud metrics. |
| kubesense-logs | 154 | Search and aggregate Kubernetes logs via the log field catalog. |
| kubesense-traces | 149 | Spans and distributed traces: latency percentiles and error rates. |
| kubesense-infra | 149 | Cluster, node, pod and workload inventory; infra failures and changes. |
| kubesense-skills | 136 | Umbrella index over the observability skills; the entry point for the tool layer. |
| kubesense-sql | 119 | Raw ClickHouse SQL over logs and traces via execute-sql and validate-sql. |
| kubesense-spl | 118 | Write, validate and run KubeSense SPL, the piped log query language. |
| kubesense-slo | 96 | Create, read and manage SLOs over the REST API; error budgets and burn rates. |
| kubesense-rum | 56 | Aggregate real user monitoring data: sessions, views, actions and errors. |
| kubesense-apm | 6 | Indexed listing with no matching directory in the current tree. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

Observability data lives behind field names that differ from what operators expect: logs and traces take catalog labels, not storage column names, and the server rejects storage names at every input slot rather than silently returning nothing. KubeSense encodes that contract once in a hub skill and inherits it across every query skill, so an agent that has read it stops guessing wrong field names.

The suite is a clean example of progressive disclosure done well. Each skill states its own hard facts and carries references only for the surface it covers, and skills degrade gracefully when a sibling is not installed. For a builder wiring an agent to a telemetry backend, that layout is directly reusable.

The offline skills matter too: dashboards, alerts and SLO can generate import JSON without the MCP server, which means an agent can prepare a dashboard or an alert rule as a reviewable artifact before anything is created on the cluster. The REST-driven SLO skill and the raw ClickHouse SQL skill show the same backend exposed at two levels of abstraction.

## Usage

| You say | What happens |
|---|---|
| "Show me errors in checkout" | kubesense-logs searches and aggregates the matching log lines. |
| "Which hop is slow at p99?" | kubesense-traces computes latency percentiles and traces the waterfall. |
| "Am I near the memory limit?" | kubesense-metrics runs a MetricsQL query over node and container metrics. |
| "Why is this pod restarting?" | kubesense-infra reports infra failures like OOM, CrashLoop and probes. |
| "Alert me when 5xx goes over 1%" | kubesense-alerts creates a rule, or generates import JSON to review. |
| "Build a dashboard for the payments service" | kubesense-dashboards creates or edits the dashboard over the relevant panels. |
| "Are we meeting 99.9%?" | kubesense-slo reads the SLO and its error budget over the REST API. |

## Verification

Confirm the root umbrella and the hub skill exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/kubesense-ai/kubesense-mcp-skills/main/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/kubesense-ai/kubesense-mcp-skills/main/kubesense-mcp/SKILL.md | head -12
```

After installing, run the `--list --full-depth` command above and confirm it reports 12 skills; if it says 1, the `--full-depth` flag is missing.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| kubesense-mcp | Pass | Pass | Pass |
| kubesense-dashboards | Pass | Pass | Pass |
| kubesense-alerts | Pass | Pass | Pass |
| kubesense-metrics | Pass | Pass | Pass |
| kubesense-logs | Pass | Pass | Warn |
| kubesense-traces | Pass | Pass | Pass |
| kubesense-infra | Pass | Pass | Warn |
| kubesense-skills | Pass | Pass | Pass |
| kubesense-sql | Pass | Pass | Pass |
| kubesense-spl | Pass | Pass | Pass |
| kubesense-slo | Pass | Pass | Pass |
| kubesense-rum | Pass | Pass | Warn |
| kubesense-apm | Pass | Pass | Warn |

The sample covers 13 of 13 indexed listings: 35 Pass, 4 Warn (Snyk on logs, infra, rum and apm) and 0 Fail. The skills authenticate to your KubeSense host with an API key or JWT, so confirm the host and credentials are yours before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 1,644 combined installs across 13 indexed listings; 2 GitHub stars; no LICENSE file; last pushed 2026-12-10. Counts drift over time.
- The repo README states MIT, but the repository carries no LICENSE file and GitHub reports no license; treat licensing as unconfirmed.
- The indexed listing kubesense-apm (6 installs) has no matching directory in the current tree; the other 12 listings map to a skill directory or the root umbrella.
- Most skills need the KubeSense MCP server (served at `/mcp` over Streamable HTTP); dashboards, alerts and SLO can generate JSON offline but need it to validate or create.
- `drafts/` holds work-in-progress skills with no SKILL.md, so the installer does not discover them and `--list` does not show them.
- Forgetting `--full-depth` installs only the root umbrella skill and does so silently.

## Related

- [SigNoz Agent Skills - Dashboards, Queries, Alerts](/hermes/skills/catalog/signoz-agent-skills-setup)
- [Dagster Skills - Data Orchestration Setup](/hermes/skills/catalog/dagster-skills-setup)
- [VictoriaMetrics Skills - Observability and Query Setup](/hermes/skills/catalog/victoriametrics-skills-setup)
- [GitNexus - Code Intelligence Engine Skills Setup](/hermes/skills/catalog/abhigyanpatwari-gitnexus-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the kubesense-mcp hub skill first when a tool returns a field-name or WHERE error; the contract lives there.
- Run get-fields with the right signal (logs or traces) to get the authoritative field list for your window; keys are window-scoped.
- Keep log severity as `type`, pod as `instance`, service as `service`; the server rejects the storage names instead of guessing.
- Generate dashboard, alert and SLO JSON offline, review it, then validate with the matching validate tool before importing.
- Prefer an API key for agents; it does not expire, unlike the JWT access token.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
