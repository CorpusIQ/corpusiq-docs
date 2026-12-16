---
title: "Traceway - OpenTelemetry Observability Setup"
description: "tracewayapp/traceway: 0.6K combined installs across 4 listings; Traceway observability setup, query, learn and write skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tracewayapp-traceway-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "opentelemetry", "observability"]
---

# Traceway - Setup Guide

**Source:** [tracewayapp/traceway](https://www.skills.sh/tracewayapp/traceway) via skills.sh - 0.6K combined installs across 4 indexed listings; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 1,841 stars, MIT license, `main` branch, last pushed 2026-12-16, skills under `skills/` (traceway-setup, traceway, traceway-learn) and `plugins/tw-write/skills/` (traceway-write).
**Category:** OpenTelemetry observability
**Quality Tier:** 🟠 Orange. 4 of 4 sampled skills, 3 scanners each: 7 Pass, 2 Warn, 3 Fail.

`tracewayapp/traceway` is an OpenTelemetry-native observability platform (logs, traces, metrics, RUM, exceptions, AI tracing and on-call) that ships four agent skills for setup, query, learning and writing. Backends export OTLP/HTTP straight to Traceway, and the platform self-hosts as one container with SQLite and DuckDB, or ClickHouse and PostgreSQL at scale.

The four skills cover the full loop: traceway-setup plans and instruments a repo, traceway operates the instance through the CLI, traceway-learn explains the product, and traceway-write changes configuration through a write CLI or MCP server.

## Installation

The README describes `skills/` as agent skills for Claude Code, Cursor, Codex and any SKILL.md-compatible agent, but carries no `npx skills` line. The skills.sh listing offers:

```bash
npx skills add tracewayapp/traceway
```

That command comes from the listing, not the README. To run the platform itself, the README self-hosts with one container:

```bash
docker run -d --name traceway \
  -p 80:80 \
  -v traceway-data:/data \
  -e JWT_SECRET="$(openssl rand -hex 32)" \
  -e DUCKDB_MEMORY_LIMIT="2GB" \
  ghcr.io/tracewayapp/traceway:duckdb
```

Then register at http://localhost/register and point any OpenTelemetry SDK at the project token.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| traceway-setup | 259 | Analyze and instrument repos for Traceway observability across backends, browsers, mobile and AI agents. |
| traceway | 258 | Operate a Traceway instance through the CLI: log in, query exceptions, logs, endpoints and metrics, debug issues. |
| traceway-learn | 62 | Full guide to the platform: issues, endpoints, traces, logs, metrics, RUM, AI traces, monitors and on-call. |
| traceway-write | 61 | Configure alerting, monitors, status pages, SLOs, on-call and dashboards through the write CLI or MCP server. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Observability is a natural agent task: ingest is OTLP, queries are structured, and the remediation loop is config changes. Traceway splits those into skills, so an agent can be pointed at a repo to instrument (setup), at an instance to investigate (traceway), or at config to change alerting and SLOs (write).

The AI tracing support is notable for agent builders: OpenTelemetry GenAI and OpenInference over OTLP/HTTP mean model calls surface with cost, tokens and latency per model, and the traceway-setup skill can instrument the LLM calls in an agent codebase directly.

Because the platform is MIT and self-hosts as one container, an agent can stand up a working observability backend with a single docker run and then operate it through the same skills.

## Usage

| You say | What happens |
|---|---|
| "/traceway-setup track ai use" | The setup skill finds the LLM calls in the codebase and instruments them with OpenTelemetry GenAI conventions. |
| "/traceway debug issue HASH" | The traceway skill investigates the exception, its logs and spans down to root cause. |
| "/traceway login" | The traceway skill authenticates the CLI against a Traceway instance. |
| "What is an impact score?" | traceway-learn explains endpoints and the impact score from the product guide. |
| "Add a status page and an SLO" | traceway-write configures status pages, SLOs and on-call routing through the write CLI or MCP server. |
| "Embed a dashboard in our app" | traceway-setup or traceway-write issues a shared dashboard link or embeds it in another application. |

## Verification

Probe the skills before installing. All four SKILL.md files return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/tracewayapp/traceway/main/skills/traceway-setup/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/tracewayapp/traceway/main/skills/traceway/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/tracewayapp/traceway/main/skills/traceway-learn/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/tracewayapp/traceway/main/plugins/tw-write/skills/traceway-write/SKILL.md | head -20
```

The tree also carries cli/pkg/skills/setup/SKILL.md and cli/.claude/skills/integration-test/SKILL.md, which are not part of the four indexed listings.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| traceway-setup | Pass | Pass | Fail |
| traceway | Fail | Pass | Warn |
| traceway-learn | Pass | Pass | Warn |
| traceway-write | Pass | Pass | Fail |

The sample covers 4 of 4 indexed listings. Two skills carry a Snyk Fail (traceway-setup and traceway-write), and traceway carries a Gen Agent Trust Hub Fail plus a Snyk Warn, which drives the Orange tier.

## Limitations

- Snapshot data, verified 2026-12-16: 640 combined installs across 4 indexed listings; 1,841 GitHub stars; MIT license; last pushed 2026-12-16. Counts drift over time.
- Two skills (traceway-setup, traceway-write) carry a Snyk Fail and traceway carries a Gen Agent Trust Hub Fail; review those scanner pages before production use.
- The README has no `npx skills` install line; the listing command is the only one-line install path and it is unverified against the README.
- The repo is large (6,378 files in the tree); the four skills sit inside a full Go backend and SvelteKit frontend monorepo.
- traceway-write requires a write credential and organization Agent Access, so it is not usable out of the box.

## Related

- [Langfuse Agent Skills - LLM Observability Setup](/hermes/skills/catalog/langfuse-agent-skills-setup)
- [Opik Skills - LLM Observability and Evaluation Setup](/hermes/skills/catalog/opik-skills-setup)
- [Superlog Skills - OpenTelemetry Instrumentation Setup](/hermes/skills/catalog/superloglabs-skills-setup)
- [VictoriaMetrics Skills - Observability and Query Setup](/hermes/skills/catalog/victoriametrics-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `/traceway-setup track ai use` first to instrument the LLM calls in an agent codebase before adding full-stack coverage.
- Self-host with the one-container duckdb image, then move to ClickHouse and PostgreSQL only when volume demands it.
- Treat any `tws_...` token as a setup token, and accept a project token plus instance URL when instrumenting.
- Point Grafana at Traceway as a Prometheus and Loki data source (PromQL and LogQL endpoints) for dashboards you already know.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
