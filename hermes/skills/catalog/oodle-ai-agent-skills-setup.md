---
title: "Oodle Agent Skills - Observability for Agents Setup"
description: "oodle-ai/agent-skills: 3.0K combined installs across 16 listings; skills that teach agents to set up and use Oodle observability."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/oodle-ai-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "observability", "monitoring", "promql"]
---

# Oodle Agent Skills - Setup Guide

**Source:** [oodle-ai/agent-skills](https://www.skills.sh/oodle-ai/agent-skills) via skills.sh - 3.0K combined installs across 16 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-12-15, one `skills/<name>/SKILL.md` per skill plus marketplace manifests for Claude Code, Cursor and Factory (35 files).
**Category:** Observability / monitoring for agents
**Quality Tier:** 🟠 Orange. 16 of 16 sampled skills, 3 scanners each: 32 Pass, 11 Warn, 5 Fail.

Oodle is observability built for agents, and this repo holds the structured SKILL.md documents that teach coding assistants (Claude Code, Cursor, Codex, Copilot, Factory, Gemini CLI, Windsurf and the Oodle CLI itself) to drive the `oodle` CLI correctly. Each skill is prescriptive, with executable examples and failure-handling guidance.

The suite covers the full observability loop: monitors, dashboards, notifiers, traces, metrics, synthetic monitors, drop rules, log metrics and integrations, plus an onboarding skill that discovers the environment and walks the setup. A companion oodle-o11y-review and oodle-triage pair handles left-side telemetry review and right-side production triage.

## Installation

The install script sets up the `oodle` CLI and the skills at user level (needs Node.js 22.20 or later and git):

```bash
curl -fsSL https://www.oodle.ai/install.sh | bash
```

On Windows, use `npx skills add oodle-ai/agent-skills -g -y -a claude-code -a cursor -a codex`. Then run `/oodle-onboarding` in the agent chat.

Every agent can use the `npx skills` installer with an `-a` slug (claude-code, cursor, codex, copilot, factory, gemini-cli, windsurf, or `*` for all):

```bash
npx skills add oodle-ai/agent-skills -a claude-code -y -g
```

The Oodle CLI ships its own installer, and the repo also supports a manual clone-and-copy:

```bash
oodle skills install
```

```bash
git clone https://github.com/oodle-ai/agent-skills.git
cp -r agent-skills/skills/* ~/.<agent>/skills/
```

The README also documents a native plugin route for Claude Code: `/plugin marketplace add oodle-ai/agent-skills` then `/plugin install oodle-agent-skills@oodle-ai`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| oodle-onboarding | 205 | Discover the environment, recommend integrations, apply setup changes and verify data flows into Oodle. |
| oodle-synthetic | 203 | Create HTTP and TCP synthetic monitors with expected status and latency. |
| oodle-log-metrics | 203 | Build log-based metric rules to count or alert on values in log lines. |
| oodle-alerting | 203 | Manage notifiers, notification policies and muting rules for routing alerts. |
| oodle-traces | 202 | Search and analyze traces by service, operation, duration and error; run TraceQL. |
| oodle-metrics-query | 202 | Run PromQL instant and range queries against the Prometheus-compatible API. |
| oodle-logs | 202 | Search, query and aggregate log data with OpenSearch Query DSL. |
| oodle-drop-rules | 202 | Create metric drop rules to cut ingestion cost. |
| oodle-dashboards | 202 | Create and manage dashboards and folders with safe-update and safe-delete. |
| oodle-monitors | 201 | Create and manage monitors with alerting thresholds and query scoping. |
| oodle-metrics | 201 | Query metrics, discover labels, and build PromQL expressions. |
| oodle-cli | 201 | Core CLI usage: auth, output formats, time flags and file input. |
| oodle-triage | 189 | Triages production alerts using observability signal, with fingerprint dedup. |
| oodle-o11y-review | 189 | Reviews telemetry during authoring or code review against RED/USE coverage. |
| oodle-o11y-context | 189 | Defines the O11y Change Context manifest carried in PR descriptions. |
| oodle | 7 | Umbrella listing with no SKILL.md in the current tree; the 15 named skills carry the instructions. |

No indexed listings fall below the threshold; all 16 appear above.

## Why This Matters for Hermes Agents

Observability work is where agents burn time guessing at query syntax and flag shapes. These skills replace the guesswork with one predictable workflow: discover, query, act, verify. Every skill is written prescriptively (Run X, not You can run X), so an agent treats the rules as hard constraints rather than suggestions.

The failure-handling tables encode the mistakes an unsupervised agent will otherwise make: alert fatigue, accidental dashboard overwrites, untested notifiers and runaway metric ingestion costs. The o11y-context manifest gives a change's observability intent a fixed home in the PR description, so authoring, review and triage share one source of truth. For builders wiring agents into production systems, that authoring-to-triage loop is the reusable pattern.

## Usage

| You say | What happens |
|---|---|
| "Set up Oodle for this Kubernetes cluster" | oodle-onboarding discovers the environment, recommends integrations and applies setup changes. |
| "Create an alert when error rate exceeds 5%" | oodle-monitors creates the monitor with the threshold and query scoping. |
| "Find the slow traces in the api service" | oodle-traces searches by service and duration, or runs TraceQL. |
| "Why are my metrics costing so much?" | oodle-drop-rules proposes drop rules for high-volume, low-value metrics. |
| "What are all my monitors right now?" | oodle-cli runs `oodle monitors list -o json`. |
| "Review this PR's telemetry" | oodle-o11y-review checks RED/USE coverage and writes findings into the manifest. |
| "Triage the alerts that fired overnight" | oodle-triage fans out over the window, dedupes by fingerprint and files issues idempotently. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/oodle-ai/agent-skills/main/skills/oodle-onboarding/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/oodle-ai/agent-skills/main/skills/oodle-cli/SKILL.md | head -12
```

After installing, run `oodle integrations list -o json` to confirm the CLI is authenticated and reachable before onboarding.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| oodle-onboarding | Fail | Pass | Fail |
| oodle-synthetic | Pass | Pass | Warn |
| oodle-log-metrics | Pass | Pass | Warn |
| oodle-alerting | Pass | Pass | Fail |
| oodle-traces | Pass | Pass | Fail |
| oodle-metrics-query | Pass | Pass | Pass |
| oodle-logs | Pass | Pass | Fail |
| oodle-drop-rules | Pass | Pass | Warn |
| oodle-dashboards | Pass | Pass | Warn |
| oodle-monitors | Pass | Pass | Warn |
| oodle-metrics | Pass | Pass | Warn |
| oodle-cli | Pass | Pass | Warn |
| oodle-triage | Pass | Pass | Warn |
| oodle-o11y-review | Pass | Pass | Warn |
| oodle-o11y-context | Pass | Pass | Warn |
| oodle | Pass | Pass | Warn |

Across the 16 sampled skills the scanners returned 32 Pass, 11 Warn and 5 Fail verdicts. The Fails fall on oodle-onboarding (Gen Agent Trust Hub and Snyk) and oodle-alerting, oodle-traces and oodle-logs (Snyk); the remaining skills are Pass on the Gen Agent Trust Hub.

## Limitations

- Snapshot data, verified 2026-12-20: 3,001 combined installs across 16 indexed listings; 0 GitHub stars; MIT license; last pushed 2026-12-15. Counts drift over time.
- The install script requires Node.js 22.20 or later and git; older toolchains must fall back to manual clone-and-copy.
- The skills drive the `oodle` CLI, so they need Oodle credentials before querying; onboarding is the first required step.
- The `oodle` listing (7 installs) is an umbrella entry with no SKILL.md directory in the tree; the other 15 map to `skills/<name>/SKILL.md`.
- oodle-onboarding, oodle-alerting, oodle-traces and oodle-logs carry Snyk Fails; review them on skills.sh before production use.

## Related

- [Agent Context - Shared Skills for Repository Work](/hermes/skills/catalog/agent-context-setup)
- [AWS Well-Architected Skills - Review and Steering Setup](/hermes/skills/catalog/aws-well-architected-skills-setup)
- [Fandhe Agent CLI Skills - Commit and PR Workflows](/hermes/skills/catalog/fandhe-agent-cli-skills-setup)
- [Groundcover CLI - Observability API Setup Guide](/hermes/skills/catalog/groundcover-cli-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start every session with `/oodle-onboarding` so the agent discovers the environment before touching config.
- Pass `-o json` on every query so scripts and CI can consume the output.
- Use `--force` and `--retries N` for safe CI automation of delete and update operations.
- Prefer the native plugin marketplace (`/plugin marketplace add oodle-ai/agent-skills`) for auto-updating installs.
- When metric ingestion cost is high, check oodle-drop-rules before scaling infrastructure.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
