---
title: "OpenTelemetry Skill - AI Observability Setup"
description: "o11y-dev/opentelemetry-skill: 0.1K combined installs across 1 listing; a cognitive architecture skill for AI-assisted OpenTelemetry observability."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/o11y-dev-opentelemetry-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "opentelemetry", "observability"]
---

# OpenTelemetry Skill - Setup Guide

**Source:** [o11y-dev/opentelemetry-skill](https://www.skills.sh/o11y-dev/opentelemetry-skill) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 59 stars, NOASSERTION in GitHub metadata (the README and LICENSE state Apache License 2.0), `main` branch, last pushed 2026-12-16, root `SKILL.md` with `references/` and `evals/`, 132 files.
**Category:** Observability engineering (OpenTelemetry configuration, deployment patterns, sampling and security)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

o11y-dev/opentelemetry-skill is a cognitive architecture for AI-assisted observability engineering, released as a Tessl tile. It teaches the agent how to reason about OpenTelemetry before generating any output, using progressive disclosure to load only the reference material a specific topic triggers, instead of dumping the whole OpenTelemetry documentation into context.

`SKILL.md` is the cognitive router; `references/` holds deep-dive documents on collector design, instrumentation, sampling, security and AI agent observability, and `evals/` carries 20+ validation scenarios. Platform-specific setup guides cover Kubernetes, ECS, Docker and standalone VMs.

## Installation

Install the skill with the skills CLI (Node.js 22.20 or newer and npm required):

```bash
npx skills add o11y-dev/opentelemetry-skill --skill opentelemetry-skill
```

Add `--agent claude-code`, `--agent codex` or `--agent cursor` to choose an agent explicitly, or `--global` to install across projects. To check discovery without installing, run `npx skills add o11y-dev/opentelemetry-skill --list`. As a Tessl tile, install with `tessl tile install o11y-dev/opentelemetry-skill`. Claude, Cursor, Codex and Copilot can also attach the root `SKILL.md` directly or use the plugin manifests in `.claude-plugin/`, `.codex-plugin/` and `.cursor-plugin/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| opentelemetry-skill | 149 | Apply a cognitive router to OpenTelemetry work: reason about throughput, cardinality and resiliency before writing collector configuration, then load the matching reference on demand. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Loading the entire OpenTelemetry documentation into an agent's context produces hallucinations and information overload. This skill replaces that with a router that forces the agent to analyze the critical signals (throughput, cardinality, resiliency) before generating code, then pulls in the one reference document the task actually needs.

For builders running observability pipelines, the value is concrete: it enforces semantic conventions and processor ordering, blocks unbounded dimensions that cause cardinality-driven cost overruns, and ships copy-paste-ready deployment patterns for Kubernetes, ECS, Docker and VMs. The TDD-style eval framework checks that the skill actually changes agent behavior instead of allowing common anti-patterns.

## Usage

| You say | What happens |
|---|---|
| "Deploy a gateway for tail sampling in Kubernetes" | Loads setup-kubernetes and sampling, then generates a Deployment with load balancing and sticky routing. |
| "Make sure we don't lose telemetry if the backend is down" | Loads collector and configures file storage with persistent queues on exporters. |
| "Add user_id as a metric dimension" | Blocks the request: the attribute is unbounded and will cause metric explosion. |
| "Review this collector Helm values file" | Audits cross-field contradictions, memory limits, sampling routing and queue durability. |
| "Set up OpenTelemetry in Docker" | Loads setup-docker with standalone and Compose deployment patterns. |
| "Monitor our AI coding agents" | Loads ai-agents for per-agent telemetry setup and operational caveats. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/o11y-dev/opentelemetry-skill/main/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read `references/setup-index.md` to confirm the platform decision tree is available for the target deployment.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| opentelemetry-skill | Pass | Pass | Warn |

The single sampled listing scores Pass from Gen Agent Trust Hub and Socket, with a Warn from Snyk. This is the only indexed listing, so the verdict covers the whole suite.

## Limitations

- Snapshot data, verified 2026-12-29: 149 combined installs across 1 indexed listing; 59 GitHub stars; NOASSERTION in GitHub metadata (README and LICENSE state Apache License 2.0); last pushed 2026-12-16. Counts drift over time.
- GitHub reports NOASSERTION while the README and LICENSE state Apache License 2.0; treat it as Apache 2.0 per the shipped LICENSE file.
- The gen_ai.* semantic convention namespace is experimental and attribute names may change in future OpenTelemetry releases.
- AI agent trace coverage varies by host (Claude Code emits native logs and metrics plus beta traces); validate the installed release before relying on it.

## Related

- [Traceway - OpenTelemetry Observability Setup](/hermes/skills/catalog/tracewayapp-traceway-setup)
- [Superlog Skills - OpenTelemetry Instrumentation Setup](/hermes/skills/catalog/superloglabs-skills-setup)
- [OpenTelemetry Agent Skills - Instrumentation and SDK Setup](/hermes/skills/catalog/ollygarden-opentelemetry-agent-skills-setup)
- [Dash0 OpenTelemetry Skills - Setup Guide](/hermes/skills/catalog/dash0-otel-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pin collector components to released tags (v0.100.0+) instead of main for production stability.
- Ask about throughput before sizing replicas; the router blocks unbounded dimensions that cause cardinality explosion.
- Read references/compatibility.md for the current version floors and per-agent support notes.
- Run the validation commands in each setup guide to confirm a deployment works before relying on it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
