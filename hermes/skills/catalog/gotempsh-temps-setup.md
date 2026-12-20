---
title: "Temps Skills - Self-Hosted Platform Suite Setup"
description: "gotempsh/temps: 0.9K combined installs across 20 listings; drop-in skills for the Temps self-hosted deployment, analytics and observability platform."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gotempsh-temps-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "self-hosting", "deployment", "observability", "analytics"]
---

# Temps Skills - Setup Guide

**Source:** [gotempsh/temps](https://www.skills.sh/gotempsh/temps) via skills.sh - 0.9K combined installs across 20 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 1,171 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-20, skills at `skills/<name>/SKILL.md` plus internal contributor skills under `.agents/skills/` (10,749 files).
**Category:** Self-hosted deployment and observability platform
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 45 Pass, 9 Warn, 6 Fail.

Temps is one self-hosted Rust binary that deploys your apps and runs everything around them: databases, analytics, error tracking, traces, logs, uptime, email, AI sandboxes and an AI gateway. It is positioned as an open-source alternative to Vercel, Sentry, PostHog, Pingdom, Resend and E2B combined.

The repo ships drop-in skills for Claude Code, Codex and OpenCode that teach an agent to install Temps on a server, connect to it and run every console operation through the CLI. The twenty indexed listings span deployment, analytics, session replay, error tracking, OpenTelemetry, email, sandboxes and the AI gateway, plus a set of internal contributor skills under `.agents/skills/` for developing the platform itself.

## Installation

The README installs skills through bunx and the Temps CLI, and installs the platform itself with a deploy script. Add the core skills:

```bash
bunx skills add gotempsh/temps --skill temps temps-platform-setup
```

Install the platform on a fresh Ubuntu 22.04 or 24.04 server:

```bash
curl -fsSL https://temps.sh/deploy.sh | bash
```

Then connect the CLI and sign in through your browser:

```bash
bunx @temps-sdk/cli@beta login https://console.your-server.example
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| temps | 142 | Install, deploy, operate and instrument applications with Temps. |
| add-react-analytics | 85 | Deprecated and retired; load only to redirect to the temps skill. |
| temps-cli | 84 | Operate Temps through the @temps-sdk/cli package. |
| temps-platform-setup | 68 | Provision and connect a self-hosted Temps platform instance. |
| deploy-to-temps | 68 | Deploy apps to Temps with framework detection and Dockerfiles. |
| add-session-recording | 62 | Add privacy-aware session recording to React apps. |
| add-node-sdk | 59 | Integrate Temps Node.js SDKs for platform, KV and Blob access. |
| add-custom-domain | 56 | Add a custom domain and automatic SSL via Let's Encrypt. |
| add-error-tracking | 48 | Add Sentry-compatible error tracking to applications. |
| temps-plugin | 44 | Build and distribute external Temps plugins in TS/Bun or Rust. |
| temps-mcp-setup | 41 | Configure Temps as an MCP server for AI assistants. |
| temps-best-practices | 37 | Reference for the .temps.yaml runtime contract and observability. |
| estimate-temps-savings | 33 | Audit SaaS spend and estimate savings from consolidating on Temps. |
| start-temps | 27 | Start a local Temps control plane from this checkout. |
| start-temps-cluster | 25 | Start a multi-node Docker-in-Docker Temps cluster. |
| temps-design-system | 21 | Classify and build console screens on the Temps design system. |

The remaining 4 indexed listings range from 5 to 5 installs.

## Why This Matters for Hermes Agents

Deployment and observability are the natural end-state of an agent loop: an agent that can deploy, then watch errors, traces and analytics for the result, closes the build-measure-fix cycle without leaving the conversation. Temps skills are written for exactly that, with explicit target-context, secret-handling, confirmation and verification rules for every agentic CLI operation. The estimate-temps-savings skill is a standout: it audits a project's dependencies, config files and environment variables and produces a cost report against the current stack. For a builder, the skill set is also a working example of a single platform exposing itself to agents through three surfaces at once: skills, a CLI, and a MCP server.

## Usage

| You say | What happens |
|---|---|
| "Deploy this repo to Temps and tell me the URL" | Uses deploy-to-temps or the temps skill to detect the framework and deploy. |
| "Install Temps on this server in quick mode" | Uses temps-platform-setup to run the installer and connect the CLI. |
| "Add error tracking to this app" | Uses add-error-tracking with the Sentry-compatible SDK. |
| "Add session replay to my React app" | Uses add-session-recording with input masking and consent. |
| "How much would I save switching to Temps?" | Uses estimate-temps-savings to audit the stack and produce a cost report. |
| "Set up Temps as an MCP server" | Uses temps-mcp-setup to connect Claude, Codex, Cursor or VS Code. |

## Verification

Confirm two representative skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/gotempsh/temps/main/skills/temps/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/gotempsh/temps/main/skills/add-custom-domain/SKILL.md | head -12
```

After installing, run `bunx @temps-sdk/cli@beta whoami` (or `login`) to confirm the CLI is connected to your instance.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| temps | Pass | Pass | Fail |
| add-react-analytics | Pass | Pass | Warn |
| temps-cli | Pass | Pass | Warn |
| temps-platform-setup | Pass | Pass | Fail |
| deploy-to-temps | Pass | Pass | Warn |
| add-session-recording | Pass | Pass | Warn |
| add-node-sdk | Pass | Pass | Fail |
| add-custom-domain | Pass | Pass | Warn |
| add-error-tracking | Pass | Pass | Warn |
| temps-plugin | Pass | Pass | Warn |
| temps-mcp-setup | Pass | Pass | Fail |
| temps-best-practices | Pass | Pass | Fail |
| estimate-temps-savings | Pass | Pass | Fail |
| start-temps | Pass | Pass | Pass |
| start-temps-cluster | Pass | Pass | Pass |
| temps-design-system | Pass | Pass | Warn |
| temps-split-module | Pass | Pass | Pass |
| temps-add-plugin | Pass | Pass | Pass |
| temps-add-migration-and-entity | Pass | Pass | Pass |
| temps-add-handler | Pass | Pass | Warn |

The sample covers 20 of 20 indexed listings. All twenty carry Pass on the Gen Agent Trust Hub and Socket; six carry a Snyk Fail (temps, temps-platform-setup, add-node-sdk, temps-mcp-setup, temps-best-practices, estimate-temps-savings) and nine a Snyk Warn.

## Limitations

- Snapshot data, verified 2026-12-20: 920 combined installs across 20 indexed listings; 1,171 GitHub stars; Apache-2.0 license; last pushed 2026-12-20. Counts drift over time.
- The README describes the repo as dual-licensed under MIT or Apache-2.0, while the skills.sh metadata reports Apache-2.0.
- Six Snyk Fail verdicts across the sampled skills; review the scripts before production use.
- Several indexed listings are internal contributor skills under `.agents/skills/` rather than the user-facing `skills/` directory.
- add-react-analytics is deprecated and retired; it redirects to the temps skill.

## Related

- [StyleSeed Skills - Design Method Engine Setup](/hermes/skills/catalog/bitjaru-styleseed-setup)
- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)
- [Allen Eubank Claude Code - Best-Practices Skills Setup](/hermes/skills/catalog/alleneubank-claude-code-setup)
- [Base44 Skills - AI App Builder Platform Suite Setup](/hermes/skills/catalog/base44-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install just the two core skills: temps and temps-platform-setup.
- Paste "Fetch https://temps.sh/agent/guide with curl..." into an agent to install unattended.
- Use the CLI with explicit target contexts and human confirmation for write operations.
- add-react-analytics is deprecated; use the temps skill instead.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
