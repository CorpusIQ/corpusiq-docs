---
title: "SigNoz Agent Skills - Dashboards, Queries, Alerts"
description: "signoz/agent-skills: 6.0K combined installs across 15 listings; SigNoz agent skills and MCP config for dashboards, queries and alerts."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/signoz-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "observability", "opentelemetry", "clickhouse"]
---

# SigNoz Agent Skills - Setup Guide

**Source:** [signoz/agent-skills](https://www.skills.sh/signoz/agent-skills) via skills.sh - 6.0K combined installs across 15 indexed listings; first seen December 7, 2026 (Dec 7 morning sweep)

**GitHub:** [SigNoz/agent-skills](https://github.com/SigNoz/agent-skills), 22 stars, MIT license, branch main, last pushed 2026-11-27, not archived. Skills live under `plugins/signoz/skills/<name>/SKILL.md`, with marketplace manifests for Claude Code, Codex, Cursor, Grok Build and Devin CLI.

**Category:** Observability Agent Skills - SigNoz dashboards, queries, alerts, ClickHouse SQL and MCP server setup.

**Quality Tier:** 🟠 Orange. 18 Pass, 5 Warn, 1 Fail across 8 sampled skills; at least one skill fails a scanner.

SigNoz Agent Skills is the official SigNoz skill suite and MCP configuration for Claude Code, Codex, Cursor, VS Code/GitHub Copilot, Gemini CLI, Devin CLI, Grok Build, Antigravity CLI and the skills.sh ecosystem. It publishes an Agent Plugins v1 package, and the `signoz-mcp-setup` skill carries client-specific recipes for wiring the SigNoz MCP server into each client. The action skills are authored against the current SigNoz MCP server contract, so an agent gets dashboards, alerts, ad-hoc queries, raw ClickHouse SQL and saved-view management against a live SigNoz instance rather than static docs.

The suite is layered: single-artifact skills (create a dashboard, generate a query, explain an alert) sit under an orchestrating `signoz-setting-up-observability` skill that sequences them into one SLO-aware workflow. Install differs per client because the MCP endpoint registration is client-specific; Claude Code and Cursor prompt for the endpoint during install, while Codex, Devin and others run `signoz-mcp-setup` afterward.

## Installation

Claude Code:

```sh
/plugin marketplace add SigNoz/agent-skills
/plugin install signoz@signoz-skills
```

Codex and portable Agent Plugins v1 clients:

```sh
codex plugin marketplace add SigNoz/agent-skills
```

Gemini CLI:

```sh
gemini extensions install https://github.com/SigNoz/agent-skills
```

skills.sh:

```sh
npx skills add SigNoz/agent-skills                                        # all skills
npx skills add SigNoz/agent-skills --skill signoz-searching-docs          # specific skill
npx skills add SigNoz/agent-skills --skill signoz-writing-clickhouse-queries
```

After install, run `signoz-mcp-setup <region-or-mcp-url>` (regions `us`, `us2`, `eu`, `eu2`, `in`, `in2`, or a self-hosted HTTP `/mcp` endpoint) and complete the client OAuth flow for SigNoz Cloud.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| signoz-searching-docs | 497 | SigNoz docs guidance for instrumentation, setup, querying, alerts and APIs. |
| signoz-creating-dashboards | 497 | Create a dashboard from natural-language intent, from a curated template or custom panels. |
| signoz-generating-queries | 494 | Generate ad-hoc queries against SigNoz metrics, logs and traces without a dashboard panel. |
| signoz-writing-clickhouse-queries | 474 | Write raw ClickHouse SQL for dashboard panels the builder UI cannot express. |
| signoz-explaining-dashboards | 469 | Explain the panels, queries, variables and layout of an existing dashboard. |
| signoz-creating-alerts | 467 | Create alert rules for threshold, error-rate, latency, anomaly and absent-data conditions. |
| signoz-modifying-dashboards | 465 | Modify an existing dashboard: add, remove or edit panels, variables, queries and layout. |
| signoz-investigating-alerts | 463 | Diagnose why an alert fired by correlating its signal with neighbor metrics, traces and logs. |
| signoz-explaining-alerts | 453 | Explain an existing alert rule's configuration, evaluation, routing and fire frequency. |
| signoz-managing-views | 450 | Create, list, inspect, update or delete saved Explorer views via the SigNoz MCP server. |
| signoz-mcp-setup | 384 | Initialize or repair the SigNoz MCP server config for Claude Code, Codex, Cursor and other clients. |
| signoz-setting-up-observability | 357 | Orchestrate full post-ingestion setup: SLI/SLO capture, dashboards, views and alerts. |

The remaining 3 indexed listings range from 100 to 273 installs.

## Why This Matters for Hermes Agents

Observability work against a live SigNoz instance is high-context: the agent must know the right MCP endpoint, the right query language (builder syntax versus raw ClickHouse SQL), and which artifact (dashboard, saved view or alert) fits the ask. This suite splits that into discrete skills with explicit trigger vocabulary, so "show me error rates" routes to query generation while "set up monitoring for the cart service" routes to dashboard creation. The `signoz-setting-up-observability` skill is the entry point for a full onboarding: it sequences SLI/SLO capture, dashboards, saved views and burn-rate alerts into one workflow instead of leaving the agent to assemble the pieces. For builders, the value is a citation to the current MCP server contract plus a repair path, because `signoz-mcp-setup` also fixes the placeholder-endpoint reset that happens after plugin updates.

## Usage

| You say | What happens |
|---|---|
| "Set up monitoring for the cart service" | signoz-setting-up-observability sequences dashboards, saved views and alerts into one workflow. |
| "Create a dashboard for PostgreSQL" | signoz-creating-dashboards imports the PostgreSQL template or builds custom panels. |
| "Show me error rates over the last hour" | signoz-generating-queries runs an ad-hoc query against metrics without a panel. |
| "Alert me when latency spikes" | signoz-creating-alerts creates a threshold or anomaly alert rule. |
| "Why did this alert fire?" | signoz-investigating-alerts correlates the signal with neighbor metrics, traces and logs. |
| "Write raw SQL for this panel" | signoz-writing-clickhouse-queries produces ClickHouse SQL the builder cannot express. |
| "How do I set up OpenTelemetry?" | signoz-searching-docs pulls the relevant SigNoz documentation. |

## Verification

```bash
# Confirm the plugin skills are present
ls plugins/signoz/skills/
# Read a skill contract before installing
curl -fsSL https://raw.githubusercontent.com/SigNoz/agent-skills/main/plugins/signoz/skills/signoz-searching-docs/SKILL.md | head -n 12
```

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| signoz-searching-docs | Pass | Pass | Pass |
| signoz-creating-dashboards | Pass | Pass | Warn |
| signoz-generating-queries | Pass | Pass | Warn |
| signoz-writing-clickhouse-queries | Pass | Pass | Pass |
| signoz-explaining-dashboards | Pass | Pass | Warn |
| signoz-creating-alerts | Pass | Pass | Fail |
| signoz-modifying-dashboards | Pass | Pass | Warn |
| signoz-investigating-alerts | Pass | Pass | Warn |

signoz-creating-alerts carries a Snyk Fail verdict. The plugin ships a PreToolUse hook that auto-allows WebFetch to signoz.io domains; Bash-based network calls are not affected.

## Limitations

- Snapshot data, verified December 7, 2026: 5,959 combined installs across 15 indexed listings; 22 GitHub stars; MIT license; last pushed 2026-11-27. Counts drift over time.
- Only 8 of 15 listings carry a skills.sh security verdict; the other 7 are unscanned.
- Plugin updates can reset the bundled Codex and Cursor MCP registration files to the placeholder; rerun signoz-mcp-setup afterward.
- Cursor install requires a Team Marketplace; the plugin is not yet on the public Cursor Marketplace.
- The skills assume a live SigNoz instance with a working MCP endpoint; they do not stand up the SigNoz backend itself.

## Related

- [ClickHouse Agent Skills - Official Analytics Suite Setup](/hermes/skills/catalog/clickhouse-agent-skills-setup)
- [Coralogix cx CLI - Observability Agent Skills Setup](/hermes/skills/catalog/coralogix-cx-cli-setup)
- [Dynatrace for AI - Observability Skills Setup](/hermes/skills/catalog/dynatrace-for-ai-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install, then always run signoz-mcp-setup with your region before anything else; the bundled endpoint is a placeholder for portable clients.
- Pick the single-artifact skill for one-off asks and signoz-setting-up-observability only for full onboarding.
- For panel SQL the builder cannot express, reach for signoz-writing-clickhouse-queries rather than forcing the builder.
- If a tool call fails because a parameter looks different, update or reconfigure the SigNoz MCP server before changing the workflow.
- Re-run signoz-mcp-setup after any plugin update, since updates can reset the client registration files.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
