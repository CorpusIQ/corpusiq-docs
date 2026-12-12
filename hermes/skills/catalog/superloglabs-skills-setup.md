---
title: "Superlog Skills - OpenTelemetry Instrumentation Setup"
description: "Setup guide for superloglabs/skills: 4.4K combined installs across 12 listings; per-framework OpenTelemetry styles to onboard projects to Superlog."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/superloglabs-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "opentelemetry", "observability", "instrumentation"]
---

# Superlog Skills - Setup Guide

**Source:** [superloglabs/skills](https://www.skills.sh/superloglabs/skills) via skills.sh - 4.4K combined installs across 12 indexed listings; first seen Dec 11, 2026 (Dec 11, 2026 evening sweep)

**GitHub:** 13 stars, Apache-2.0 license, `main` branch, last pushed 2026-06-04. Twelve SKILL.md files at the repository root (otel-*-style, otel-instrument-feature, superlog-onboard, superlog-debug), one per skill, with a CNAME and a GitHub Pages workflow.

**Category:** OpenTelemetry instrumentation and Superlog onboarding

**Quality Tier:** 🟢 Production - 0 Fail cells and 0 Warn cells across 10 sampled verdicts.

superloglabs/skills ships agent skills for onboarding projects to Superlog with native OpenTelemetry traces, logs, and metrics. The main skill, superlog-onboard, installs observability across every runnable app and service in a repository, while otel-instrument-feature instruments a single new feature as it is written and superlog-debug pulls production telemetry through the Superlog MCP for incident and regression debugging.

The rest are per-framework style guides: dedicated OpenTelemetry styles for FastAPI, Flask, Next.js/Vercel, Expo/React Native, LiveKit Agents, Python, and Supabase Edge Functions, plus a generic fallback for languages without a dedicated skill. All ten sampled security verdicts are Pass, and the repository carries an Apache-2.0 license.

## Installation

```sh
npx skills add superloglabs/skills --all
```

Then ask the agent: "install Superlog in this project".

Install just the main onboarding skill (the companion otel-*-style skills will not be available):

```sh
npx skills add superloglabs/skills --skill superlog-onboard
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| otel-livekit-style | 385 | LiveKit Agents OpenTelemetry style: session lifecycle spans, shutdown callbacks, metrics, and LLM turn tokens. |
| otel-fastapi-style | 383 | FastAPI OpenTelemetry style: native FastAPIInstrumentor, centralized init, decorators, OTLP logs, and LLM cost metrics. |
| superlog-onboard | 382 | Onboard a project to Superlog by installing traces, logs, and metrics across every app and service. |
| otel-supabase-edge-style | 382 | Supabase Edge Function observability: a small OTel-shaped shim, OTLP export, and LLM cost metrics. |
| otel-python-style | 382 | Python OpenTelemetry style: module-scope tracers and meters, decorators, error spans, and logs. |
| otel-nextjs-style | 379 | Next.js/Vercel OpenTelemetry style: instrumentation.ts, @vercel/otel bootstrap, and native API call sites. |
| otel-onboarding-style | 378 | General OpenTelemetry onboarding style for managed agents: native APIs, signal quality, and smoke checks. |
| otel-expo-style | 378 | Expo/React Native OpenTelemetry style: bootstrap guards, init ordering, and mobile exporters. |
| otel-generic-style | 375 | Generic OpenTelemetry fallback for languages without a dedicated skill (Go, Java, Ruby, Rust, .NET, PHP, and more). |
| otel-instrument-feature | 344 | Instrument a new feature, endpoint, handler, or job with spans, metrics, and logs before it lands. |
| otel-flask-style | 325 | Flask OpenTelemetry instrumentation guidance. |
| superlog-debug | 274 | Pull production telemetry through the Superlog MCP to debug incidents and regressions. |

No indexed listings fall below the threshold.

## Why This Matters for Hermes Agents

Instrumentation is the part of building that agents skip, because it is invisible until an incident happens. This collection makes it a first-class step: superlog-onboard installs traces, logs, and metrics across every app and service in a repo, and otel-instrument-feature wires spans, metrics, and logs into each new feature as it is written, so observability lands with the code instead of after it.

The per-framework styles are what keep the output idiomatic. otel-fastapi-style uses the native FastAPIInstrumentor and decorators, otel-nextjs-style uses instrumentation.ts and the @vercel/otel bootstrap, and otel-livekit-style covers session lifecycle spans and LLM turn tokens. A Hermes agent that follows the right style produces instrumented code that matches the framework's conventions rather than approximating them, and superlog-debug then reads that telemetry back to answer production questions with evidence.

## Usage

| You say | What happens |
|---|---|
| "Install Superlog in this project" | superlog-onboard installs OpenTelemetry traces, logs, and metrics across every app and service. |
| "Add a new endpoint with tracing" | otel-instrument-feature instruments the feature with spans, metrics, and logs as it is written. |
| "Why is this behaving this way in prod?" | superlog-debug pulls production telemetry through the Superlog MCP to debug. |
| "Instrument my FastAPI service" | otel-fastapi-style applies the FastAPI instrumentation style with decorators and OTLP logs. |
| "Set up tracing in my Next.js app" | otel-nextjs-style applies instrumentation.ts and the @vercel/otel bootstrap. |
| "I use Go, which style applies?" | otel-generic-style provides the fallback style for languages without a dedicated skill. |

## Verification

Confirm the skills landed in the agent skills directory after install, and probe one SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/superloglabs/skills/main/superlog-onboard/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 11, 2026) - re-check the security pages on skills.sh before production use:

All 10 sampled skills are Pass across the Gen Agent Trust Hub, Socket, and Snyk.

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| otel-livekit-style | Pass | Pass | Pass |
| otel-fastapi-style | Pass | Pass | Pass |
| superlog-onboard | Pass | Pass | Pass |
| otel-supabase-edge-style | Pass | Pass | Pass |
| otel-python-style | Pass | Pass | Pass |
| otel-nextjs-style | Pass | Pass | Pass |
| otel-onboarding-style | Pass | Pass | Pass |
| otel-expo-style | Pass | Pass | Pass |
| otel-generic-style | Pass | Pass | Pass |
| otel-instrument-feature | Pass | Pass | Pass |

The sample covers 10 of the 12 indexed listings.

## Limitations

- Snapshot data, verified Dec 11, 2026: 4,367 combined installs across 12 indexed listings; 13 GitHub stars; Apache-2.0; last pushed 2026-06-04. Counts drift over time.
- The style skills are guidance, not runnable libraries; they assume the OpenTelemetry SDK is already installed.
- superlog-debug depends on the Superlog MCP to pull production telemetry, so it is useful only after onboarding and connecting the MCP.
- Ten of 12 listings were sampled for security verdicts; otel-flask-style and superlog-debug were not part of the sampled 10.

## Related

- [Opik Skills - LLM Observability and Evaluation Setup](/hermes/skills/catalog/opik-skills-setup)
- [VictoriaMetrics Skills - Observability and Query Setup](/hermes/skills/catalog/victoriametrics-skills-setup)
- [Dash0 OpenTelemetry Skills - Setup Guide](/hermes/skills/catalog/dash0-otel-skills-setup)
- [OpenTelemetry Agent Skills - Instrumentation and SDK Setup](/hermes/skills/catalog/ollygarden-opentelemetry-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with `--all` so the companion otel-*-style skills are available; `--skill superlog-onboard` alone leaves them out.
- Ask "install Superlog in this project" after install; the skill onboards the repo end to end.
- Pick the per-framework style first (FastAPI, Next.js, Expo, Flask, LiveKit, Python, Supabase Edge); otel-generic-style is the fallback.
- Keep otel-instrument-feature wired into new-feature work so spans, metrics, and logs land before the code ships.
- Check the Superlog MCP connection before relying on superlog-debug for production questions.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
