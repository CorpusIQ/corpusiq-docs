---
title: "bitdrift Skills - Mobile Observability Agent Skills Setup"
description: "bitdriftlabs/bd-skills: 2.2K combined installs across 5 listings; agent skills and plugins for bitdrift mobile observability."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bitdriftlabs-bd-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "observability", "mobile", "sdk"]
---

# bitdrift Skills - Setup Guide

**Source:** [bitdriftlabs/bd-skills](https://www.skills.sh/bitdriftlabs/bd-skills) via skills.sh - 2.2K combined installs across 5 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 12 stars, NOASSERTION license, `main` branch, last pushed 2026-10-21, plugin plus top-level `skills/<name>/SKILL.md` layout across three plugins, 65 files.
**Category:** Mobile observability / agent skills (CLI operation, SDK instrumentation, docs, critical user journeys)
**Quality Tier:** 🟡 Yellow. 5 of 5 sampled skills, 3 scanners each: 10 Pass, 5 Warn, 0 Fail.

bitdriftlabs/bd-skills publishes agent skills and plugins for bitdrift, a mobile observability platform that stores telemetry on-device and uploads only what you need. The five skills split across three plugins: bitdrift-cli bundles bd-cli and bd-cuj for operating bitdrift with the `bd` CLI, bitdrift-sdk bundles bd-instrumentation and bd-docs for adding the Capture SDK to an app, and bitdrift-mcp exposes the hosted MCP server.

The skills themselves are markdown files with no installable dependencies, but using the platform from an agent also requires the separate `bd` CLI. The top listing bd-cli operates live account data (workflows, dashboards, alerts, sessions, crashes), while bd-instrumentation walks iOS, Android and React Native SDK setup.

## Installation

Install the skills through the skills CLI:

```bash
npx skills add bitdriftlabs/bd-skills
```

Update later with:

```bash
npx skills update --all
```

Or add the marketplace and install the plugins you need. For Claude Code:

```text
/plugin marketplace add bitdriftlabs/bd-skills
/plugin install bitdrift-cli@bitdrift
/plugin install bitdrift-sdk@bitdrift
/plugin install bitdrift-mcp@bitdrift
```

For Codex, the same shape with `codex plugin marketplace add` and `codex plugin add`. To use the platform, also install the `bd` CLI (see its README) and sign up at bitdrift.io.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bd-cli | 660 | Operate the bitdrift bd CLI against live account data: workflows, dashboards, alerts, sessions, crashes. |
| bd-docs | 632 | Search and interpret bitdrift documentation for product behavior, SDK setup and API details. |
| bd-instrumentation | 537 | Instrument iOS, Android and React Native apps with the Capture SDK, including screen tracking and logs. |
| bd-cuj | 336 | Set up Critical User Journey monitoring: funnels, step-duration alerts, path discovery and dashboards. |
| bd-issue-match | 5 | Indexed listing with no matching directory in the current tree and no description in the repository README; treat as unverified. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Mobile observability is hard to drive from an agent because the useful operations live inside a vendor CLI and SDK. These skills encode exactly that knowledge: how to run the `bd` CLI against a live account to triage crashes and inspect sessions, and how to wire the Capture SDK into iOS, Android and React Native apps with screen tracking, network monitoring, logs and spans.

The bd-cuj skill is the most valuable for product work: it deploys a complete Critical User Journey stack (path discovery, conversion funnel, completion-rate SLO, step-duration alerts, session capture and a two-tab dashboard) for flows like checkout, onboarding and login. For a Hermes agent supporting a mobile team, that turns a vague "set up monitoring" into a concrete, verifiable checklist.

## Usage

| You say | What happens |
|---|---|
| "Show me today's crash list" | Runs bd-cli to read charts and triage crashes from live account data. |
| "How do I add the SDK to my Android app?" | Runs bd-docs to fetch and interpret the setup docs. |
| "Instrument this React Native screen" | Runs bd-instrumentation to add screen tracking and logs. |
| "Monitor our checkout funnel end to end" | Runs bd-cuj to deploy funnel, SLO and step-duration alerting. |
| "Inspect this user session" | Runs bd-cli to open and investigate the session. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/bitdriftlabs/bd-skills/main/skills/bd-cli/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/bitdriftlabs/bd-skills/main/skills/bd-instrumentation/SKILL.md | head -12
```

After installing, confirm the plugin directories exist at the repository root and read each `skills/<name>/SKILL.md` frontmatter `description` to confirm the trigger scenario.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bd-cli | Pass | Warn | Warn |
| bd-docs | Pass | Pass | Pass |
| bd-instrumentation | Pass | Pass | Warn |
| bd-cuj | Pass | Pass | Warn |
| bd-issue-match | Pass | Pass | Warn |

The sample covers all 5 indexed listings. Every Gen Agent Trust Hub verdict is Pass; five listings carry a Socket or Snyk Warn and there are no Fails. The skills are markdown only, but the bd-cli workflow operates live account data, so review the CLI's scope before granting an agent access.

## Limitations

- Snapshot data, verified 2026-12-23: 2,170 combined installs across 5 indexed listings; 12 GitHub stars; NOASSERTION license; last pushed 2026-10-21. Counts drift over time.
- GitHub reports NOASSERTION even though the repo ships a LICENSE file; review its terms before redistribution.
- The skills are markdown only, but operating the platform requires the separate `bd` CLI and a bitdrift account.
- bd-issue-match carries 5 installs but has no matching directory in the current tree and no description in the repository README; verify before relying on it.
- The bitdrift-mcp plugin exposes a hosted MCP server (mcp.bitdrift.ai) that requires sign-in, which is outside the skills CLI install.

## Related

- [Purrfold Scaffold - Frontend App Generation Skills](/hermes/skills/catalog/c3sc0-scaffold-setup)
- [Fandhe Agent CLI Skills - Commit and PR Workflows](/hermes/skills/catalog/fandhe-agent-cli-skills-setup)
- [GenOffice Skills - Open-Source AI Office Suite Setup](/hermes/skills/catalog/genspark-genoffice-setup)
- [Linear CLI - Issue Tracking from the Terminal](/hermes/skills/catalog/linear-cli-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the plugin that matches your need (CLI operation vs SDK instrumentation) instead of the whole marketplace.
- Install the `bd` CLI and sign in before asking an agent to read live account data.
- Use bd-cuj for checkout, onboarding, login and search, the journeys where drop-off hurts most.
- If `npx skills update` reports multiple current paths, reinstall once with `npx skills add bitdriftlabs/bd-skills` using the same scope.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
