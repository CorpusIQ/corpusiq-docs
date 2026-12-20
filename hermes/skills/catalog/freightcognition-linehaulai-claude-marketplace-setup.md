---
title: "Linehaul.ai Claude Marketplace - Plugin Suite Setup"
description: "freightcognition/linehaulai-claude-marketplace: 1.0K combined installs across 48 listings; Claude Code plugins for Go backends, Slack, and Svelte UI."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/freightcognition-linehaulai-claude-marketplace-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "plugins", "go", "svelte"]
---

# Linehaul.ai Claude Marketplace - Setup Guide

**Source:** [freightcognition/linehaulai-claude-marketplace](https://www.skills.sh/freightcognition/linehaulai-claude-marketplace) via skills.sh - 1.0K combined installs across 48 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 4 stars, MIT license, `main` branch, last pushed 2026-12-10, plugins organized under `plugins/<plugin>/skills/<name>/SKILL.md` plus a `.claude-plugin/marketplace.json` registry (268 files).
**Category:** Claude Code plugins / backend and UI integration
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 50 Pass, 6 Warn, 4 Fail.

This is a Claude Code plugin marketplace from FreightCognition (linehaul.ai) shipping production-ready plugins for business system integrations and backend development. The repo hosts a central registry of plugins, each bundling skills, commands and agents.

Coverage splits into three tracks: Go backend orchestration (Echo, Goth OAuth, testcontainers-go, testify TDD), Slack integration (Web API, Block Kit, Socket Mode, auth security), and Svelte UI (Svelte Flow, Svelte 5 runes, chart libraries, Cult UI and Hairline). Integration plugins target QuickBooks Online and MyCarrierPackets.

## Installation

Add the marketplace, then install plugins by name:

```bash
/plugin marketplace add freightCognition/linehaulai-claude-marketplace
```

```bash
/plugin install golang-orchestrator
/plugin install svelte-flow
/plugin install sequential-thinking
```

The repo's README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add freightcognition/linehaulai-claude-marketplace
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| geospatial-postgis-patterns | 83 | Indexed listing with no counterpart in the current tree; PostGIS spatial-query patterns by name only. |
| slack-web-api | 79 | Slack Web API operations with the Go SDK: messages, channels, users, files and Block Kit. |
| quickbooks-online-api | 77 | QuickBooks Online API integration for ERP/CRM/TMS systems (README's quickbooks-api-integration plugin). |
| rbac-authorization-patterns | 61 | Indexed listing with no counterpart in the current tree; RBAC authorization patterns by name only. |
| slack-block-kit | 49 | Build Slack Block Kit UIs for messages, modals and Home tabs. |
| testcontainers-go | 47 | Go integration tests with Docker containers and 62+ pre-configured modules. |
| svelte-flow | 42 | Node-based editors, diagrams and flow visualizations with Svelte Flow. |
| slack-realtime-events | 29 | Socket Mode and Events API handling for interactive Slack bots. |
| testify-tdd | 28 | Go tests with stretchr/testify: mocks, table-driven tests, red-green-refactor. |
| mycarrierpackets-api | 27 | MyCarrierPackets API auth, carrier invitations, monitoring and document management. |
| slack-auth-security | 26 | OAuth flows, token management and security best practices for Slack apps. |
| goth-echo-security | 23 | Goth OAuth integration with Echo, session management and security patterns. |
| slack-client-fundamentals | 23 | Foundation for the Slack Go SDK: client init, Web API vs Socket Mode, testing. |
| goth-providers | 22 | Configure OAuth providers in Goth (Google, Microsoft, Azure AD). |
| effective-go | 22 | Go idioms and conventions from golang.org/doc/effective_go. |
| goth-fundamentals | 21 | Foundational guidance for the Goth multi-provider authentication library. |
| echo | 21 | Build scalable Go web apps and REST APIs with the Echo framework. |

The remaining 31 indexed listings range from 1 to 20 installs.

## Why This Matters for Hermes Agents

This marketplace shows what a production plugin registry looks like when it is organized around real integration work rather than generic prompts. Each plugin bundles skills, commands and agents around a concrete target: a Go framework, a Slack surface, a carrier API. That keeps an agent's context tightly scoped to the system it is actually touching.

The Go and Slack tracks are notably deep: the slack-go-sdk plugin alone spans five skills from client fundamentals to auth security, and the goth-oauth plugin covers provider configuration and session security. The pattern of separating a foundational skill from task-specific ones (slack-client-fundamentals vs slack-web-api vs slack-realtime-events) is a structure worth copying in any multi-skill suite.

## Usage

| You say | What happens |
|---|---|
| "Send a message to a Slack channel" | slack-web-api drives the Web API with the Go SDK. |
| "Add a login with Google to my Echo app" | goth-echo-security and goth-providers configure the provider and secure the session. |
| "Build a workflow editor UI" | svelte-flow scaffolds node-based editors with custom nodes and layouts. |
| "Write Go integration tests with Postgres" | testcontainers-go provisions a container and wires the test. |
| "Create a tracked GitHub issue with subtasks" | gh-issue builds the structured parent and child issues. |
| "Secure my Slack app's OAuth" | slack-auth-security covers scopes, token rotation and multi-workspace installs. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/freightcognition/linehaulai-claude-marketplace/main/plugins/slack-go-sdk/skills/slack-web-api/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/freightcognition/linehaulai-claude-marketplace/main/plugins/go-tdd/skills/testify-tdd/SKILL.md | head -12
```

After adding the marketplace, `/plugin install <name>` pulls individual plugins; list what is available from the marketplace.json registry.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| geospatial-postgis-patterns | Pass | Pass | Pass |
| slack-web-api | Pass | Pass | Pass |
| quickbooks-online-api | Pass | Pass | Warn |
| rbac-authorization-patterns | Pass | Pass | Pass |
| slack-block-kit | Pass | Pass | Pass |
| testcontainers-go | Pass | Pass | Fail |
| svelte-flow | Pass | Pass | Pass |
| slack-realtime-events | Warn | Pass | Warn |
| testify-tdd | Pass | Pass | Pass |
| mycarrierpackets-api | Pass | Pass | Warn |
| slack-auth-security | Pass | Pass | Warn |
| goth-echo-security | Pass | Pass | Pass |
| slack-client-fundamentals | Pass | Pass | Fail |
| goth-providers | Pass | Pass | Pass |
| effective-go | Pass | Pass | Pass |
| goth-fundamentals | Warn | Pass | Pass |
| echo | Fail | Pass | Pass |
| gh-issue | Pass | Pass | Pass |
| svelte5-runes | Pass | Pass | Fail |
| sequential-thinking | Pass | Pass | Pass |

Across the 20 sampled skills the scanners returned 50 Pass, 6 Warn and 4 Fail verdicts. The Fails are Snyk on testcontainers-go, slack-client-fundamentals and svelte5-runes plus a Gen Agent Trust Hub Fail on echo; the Warns sit on quickbooks-online-api, mycarrierpackets-api and slack-auth-security (Snyk), plus Gen Agent Trust Hub Warns on slack-realtime-events and goth-fundamentals.

## Limitations

- Snapshot data, verified 2026-12-20: 1,037 combined installs across 48 indexed listings; 4 GitHub stars; MIT license; last pushed 2026-12-10. Counts drift over time.
- The install index (48 listings) outruns the SKILL DESCRIPTIONS in the repository: geospatial-postgis-patterns, rbac-authorization-patterns and quickbooks-online-api have no matching skill directory in the current tree.
- The repo is framed as a Claude Code plugin marketplace; the `/plugin marketplace add` flow and plugin.json manifests are Claude Code conventions, though the SKILL.md documents are readable by other agents.
- echo carries a Gen Agent Trust Hub Fail and testcontainers-go, slack-client-fundamentals and svelte5-runes carry Snyk Fails; review them on skills.sh before production use.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)
- [Han Skills - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/han-setup)
- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Add the marketplace once, then install plugins individually so each plugin's commands and agents register cleanly.
- Pair goth-providers with goth-echo-security for any Echo plus OAuth work; the two skills are designed to be used together.
- Keep foundational skills (slack-client-fundamentals, effective-go) loaded before task-specific ones so the agent follows the base rules.
- For Svelte UI work, prefer a dedicated plugin (svelte-flow, svelte5-runes) over generic UI prompting.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
