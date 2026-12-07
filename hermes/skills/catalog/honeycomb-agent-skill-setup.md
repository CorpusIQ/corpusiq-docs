---
title: "Honeycomb Agent Skill - Observability Setup"
description: "honeycombio/agent-skills: 4.3K combined installs across 11 listings, Honeycomb skills for OpenTelemetry, SLOs, queries and production investigation."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/honeycomb-agent-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "honeycomb", "observability", "opentelemetry"]
---

# Honeycomb Agent Skill - Setup Guide

**Source:** [honeycombio/agent-skills](https://www.skills.sh/honeycombio/agent-skills) via skills.sh - 4.3K combined installs across 11 indexed listings; first seen Nov 14, 2026 (Nov 14 evening sweep)
**GitHub:** [honeycombio/agent-skills](https://github.com/honeycombio/agent-skills), 28 stars, MIT license, `main` branch, last pushed 2026-12-04, 11 `SKILL.md` files under `honeycomb/skills/` plus agents and a setup command
**Category:** Observability and OpenTelemetry instrumentation
**Quality Tier:** 🟠 Orange. 24 Pass, 5 Warn, 2 Fail across 8 sampled skills; at least one skill fails a scanner.

Honeycomb's agent skill is built to complement its MCP server rather than replace it: the skills carry the judgement about instrumenting a system, and the MCP server carries the live queries against Honeycomb. The repository ships nine documented skills, two agent personas (a production investigator and an instrumentation advisor) and a `/honeycomb-setup` command that walks through wiring the MCP server.

The bulk of the install base sits in one place. `otel-instrumentation` accounts for 3,643 of the 4,271 combined installs, which says what people actually want from this collection: an agent that instruments code correctly with OpenTelemetry rather than a broad observability assistant.

## Installation

Install the plugin through Claude Code's marketplace:

```bash
claude plugin marketplace add honeycombio/agent-skills
claude plugin install honeycomb
```

The same repository works as a plugin marketplace for OpenAI Codex (`codex plugin marketplace add honeycombio/agent-skills`), Auggie (`auggie plugin marketplace add honeycombio/agent-skills` followed by `auggie plugin install honeycomb`) and GitHub Copilot CLI (`copilot plugin install honeycombio/agent-skills:honeycomb`). Cursor imports it from the plugin directory.

After installing, run `/honeycomb-setup` inside Claude Code or Cursor to configure the Honeycomb MCP server interactively. Without the MCP server, the skills still work for instrumentation code but cannot query your data.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| otel-instrumentation | 3,643 | Instrumenting applications with OpenTelemetry for Honeycomb: spans, attributes, semantic conventions and exporter setup. |
| query-patterns | 126 | Writing Honeycomb queries against the MCP server. |
| create-honeycomb-board | 112 | Creating boards that group the queries a team needs. |
| production-investigation | 70 | The multi-step investigation workflow for a production incident. |
| observability-fundamentals | 60 | First principles: wide events, high cardinality, events versus metrics versus logs, and the core analysis loop. |
| otel-migration | 53 | Retrofitting OpenTelemetry into an existing uninstrumented application, including context propagation. |
| metrics-queries | 49 | Metrics queries alongside the trace-based ones. |
| slos-and-triggers | 47 | Defining SLOs and the triggers that watch them. |
| otel-genai-instrumentation | 44 | Instrumenting LLM and agent calls with the GenAI semantic conventions. |
| verify-recent-trace | 37 | Confirming that a trace actually arrived after an instrumentation change. |
| beeline-migration | 30 | Moving an application from Honeycomb Beeline instrumentation to OpenTelemetry. |

No indexed listings fall below the threshold; all 11 appear above.

## Why This Matters for Hermes Agents

Instrumentation is a task where the failure is silent. Code that runs, logs nothing useful and exports no spans looks fine in review, and the problem only surfaces during an incident when the data you need was never captured. The instrumentation skill encodes the conventions that make traces useful: attribute naming, span boundaries, and the semantic conventions that Honeycomb's UI relies on for grouping and comparison.

The investigation skill is the other half. It turns an incident question into a sequence, which is what an agent needs to avoid the usual loop of broad queries and vague answers. Pairing it with the MCP server means the agent can move from code to telemetry without leaving the conversation.

The GenAI instrumentation skill is timely for agent builders. Tracing LLM calls needs different attributes than tracing HTTP handlers, and the conventions for prompts, token counts and model names are still settling. Having them written down is worth more than a generic observability primer.

## Usage

| You say | What happens |
|---|---|
| "Instrument this service with OpenTelemetry" | Uses the instrumentation skill to add spans, attributes and the exporter configuration. |
| "Why is checkout slow for one customer segment?" | Uses the investigation workflow with queries against the MCP server. |
| "Add tracing to our agent's LLM calls" | Uses the GenAI instrumentation skill for the model-specific attribute conventions. |
| "Build a board for the payments team" | Creates the board with the queries the team needs for its service. |
| "Set an SLO on p99 latency" | Uses the SLO and trigger skill to define the objective and the alert. |
| "Did my last deploy actually emit traces?" | Uses `verify-recent-trace` to confirm data arrived before the change is called done. |

## Verification

Check the skill files and the MCP configuration path before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/honeycombio/agent-skills/main/honeycomb/skills/otel-instrumentation/SKILL.md | head -20
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/honeycombio/agent-skills/main/honeycomb/skills/production-investigation/SKILL.md
```

Skill paths sit under `honeycomb/skills/<name>/SKILL.md`. The MCP server is configured separately, either by the setup command or by hand in the host's MCP configuration.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-07) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| otel-instrumentation | Pass | Pass | Fail |
| query-patterns | Pass | Pass | Fail |
| create-honeycomb-board | Pass | Pass | Warn |
| production-investigation | Pass | Pass | Warn |
| observability-fundamentals | Pass | Pass | Pass |
| otel-migration | Pass | Pass | Warn |
| metrics-queries | Pass | Pass | Warn |
| slos-and-triggers | Pass | Pass | Warn |

Two of the eight sampled skills carry a Snyk Fail, and both are among the highest-install skills in the set: `otel-instrumentation` and `query-patterns`. The MCP server it pairs with holds an API key that can read your telemetry, so scope that key to the environments you intend an agent to inspect.

## Limitations

- Snapshot data, verified 2026-12-07: 4,271 combined installs across 11 indexed listings; 28 GitHub stars; MIT; last pushed 2026-12-04. Counts drift over time.
- The source repository was renamed from `honeycombio/agent-skill` to `honeycombio/agent-skills`; GitHub redirects the old path and the skills.sh page moved, so older links resolve to the new name.
- The README documents 9 skills while the tree carries 11 `SKILL.md` files and the install index lists 11; `observability-fundamentals` and `beeline-migration` are the two the README summary does not enumerate.
- The install base is concentrated: 3,643 of 4,271 installs belong to `otel-instrumentation`, so the query and SLO skills are comparatively untested by the community.
- Live querying needs the Honeycomb MCP server and an API key. The skills alone cannot read your telemetry.
- Snyk fails on `otel-instrumentation` and `query-patterns`, the two skills an install would exercise first. Review both before enabling unattended use.

## Related

- [Datadog Agent Skills - Observability & Monitoring Setup](/hermes/skills/catalog/datadog-agent-skills-setup)
- [Sentry AI Monitoring - Agent Error Tracking Setup](/hermes/skills/catalog/sentry-ai-monitoring-setup)
- [Monitoring Expert - Observability & Monitoring Setup](/hermes/skills/catalog/monitoring-expert-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `/honeycomb-setup` rather than hand-writing the MCP configuration; it handles the environment and key prompts.
- Ask the agent to verify a recent trace after any instrumentation change, so a silent no-op is caught in the same session.
- Scope the Honeycomb API key per environment, since an agent with production access can read every span.
- Use the GenAI skill for LLM calls: the generic instrumentation skill will not produce the model-level attributes.
- Start from an existing board before creating a new one; the query patterns skill keeps naming consistent.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
