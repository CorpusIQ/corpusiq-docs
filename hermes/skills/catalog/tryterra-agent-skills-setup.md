---
title: "Terra API Skills - Health Data Integration Setup"
description: "tryterra/agent-skills: 0.7K combined installs across 12 listings; maintained skills for building accurate Terra API health and fitness integrations."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tryterra-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "health api", "wearables", "integrations"]
---

# Terra API Skills - Setup Guide

**Source:** [tryterra/agent-skills](https://www.skills.sh/tryterra/agent-skills) via skills.sh - 0.7K combined installs across 12 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-12-07, one skill per directory under `skills/` with per-skill `references/` and rule files, 104 files.
**Category:** health and fitness API integration (unified API, mobile SDK, streaming, diagnostics, account tooling)
**Quality Tier:** 🟠 Orange. 12 of 12 sampled skills, 3 scanners each: 28 Pass, 4 Warn, 4 Fail.

tryterra/agent-skills is Terra's maintained set of skills for building health and fitness integrations on the Terra API, the unified data API for 500+ wearables. The skills cover the unified API, mobile SDK, streaming, planned workouts, routes, lab reports and Vantage diagnostic-test ordering, plus the terra-cli and terra-mcp account tools.

The same set ships as a plugin for Claude Code, Codex and Cursor that connects the agent directly to your Terra API account. The plugin works through the Terra CLI and bundles the admin MCP server for when the CLI cannot be installed; chat assistants use the MCP server instead, and the terra-mcp skill tells them how.

## Installation

For Claude Code, install the plugin: `/plugin marketplace add tryterra/agent-skills` then `/plugin install terra@terra`. Codex uses `codex plugin marketplace add tryterra/agent-skills`, and Cursor and other Agent Plugin hosts use `npx plugins add tryterra/agent-skills`. For skills only (the recommended path), install the Terra CLI and let it configure every agent it finds:

```bash
curl -fsSL https://cli.tryterra.co/install.sh | sh
terra agent setup
```

Or install every skill with skills.sh: `npx skills add tryterra/agent-skills`, or a single skill with `npx skills add tryterra/agent-skills --skill terra-unified-api`. Manually installed skills do not update themselves; run `npx skills update -y` to refresh.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| terra-lab-reports | 99 | Parse lab-report PDFs and images into standardized biomarkers with LOINC and UCUM codes (pre-release). |
| terra-mobile-sdk | 89 | Integrate the 2.x mobile SDK for Apple Health, Health Connect and Samsung Health. |
| terra-planned-workouts | 85 | Push structured interval workouts to wearables (pre-release). |
| terra-streaming | 83 | Stream live per-second biometric data over websockets. |
| terra-routes | 81 | Push GPS routes and waypoints to fitness devices (pre-release). |
| terra-vantage | 79 | Order at-home and go-to-lab diagnostic tests and deliver FHIR results. |
| terra-unified-api | 66 | Integration best practices for the unified health and fitness API (500+ wearables). |
| terra-models | 57 | No counterpart in the current skills/ tree; the terra-mcp skill covers account models. |
| terra-api | 31 | No counterpart in the current skills/ tree; terra-unified-api covers API integration. |
| skill-name-here | 30 | Placeholder listing name with no counterpart in the current tree. |
| terra-cli | 25 | Read and change Terra API account state from a coding agent instead of the dashboard. |
| terra-mcp | 6 | Manage the account over the admin MCP server from chat assistants, with dashboard approval. |

No indexed listings fall below the threshold; all 12 appear above.

## Why This Matters for Hermes Agents

The value is accuracy, not breadth: Terra maintains these skills so an agent building against the health API gets the newest product and API guidance instead of a stale recollection. The unified-api and webhook rules (signature verification, idempotency, connection lifecycle, multi-device merging) are the exact places real integrations go wrong.

The plugin's account connection is the standout feature for builders: the agent can set up, manage and debug a Terra integration without the user clicking through the dashboard. It works through the Terra CLI, and when the CLI is missing or logged out, the agent offers to install and log in, never doing either without asking.

The three pre-release skills (planned-workouts, routes, lab-reports) cover newer surfaces, so their guidance is forward-looking and flagged as such, which is more honest than treating a pre-release API as stable.

## Usage

| You say | What happens |
|---|---|
| "Set up a Terra integration for my app" | Runs terra agent setup and detects your coding agents. |
| "Handle Terra webhooks correctly" | Loads terra-unified-api and applies signature verification and idempotency rules. |
| "Connect Apple Health on iOS" | Loads terra-mobile-sdk and writes the HealthKit entitlement and token mint. |
| "Stream live heart rate" | Loads terra-streaming and sets up the websocket handshake and consumer. |
| "Parse these lab report PDFs" | Loads terra-lab-reports and maps biomarkers to LOINC and UCUM. |
| "Push a structured workout to Garmin" | Loads terra-planned-workouts and builds the interval plan with targets. |
| "Order an at-home blood test" | Loads terra-vantage and drives the product-to-order-to-results flow. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/tryterra/agent-skills/main/skills/terra-unified-api/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/tryterra/agent-skills/main/skills/terra-cli/SKILL.md | head -12
```

After installing, run `terra agent setup --help` to see the flags that pick an agent or a subset of skills, and read `skills/index.json` for the authoritative list of what each skill ships.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| terra-lab-reports | Pass | Pass | Warn |
| terra-mobile-sdk | Fail | Pass | Fail |
| terra-planned-workouts | Pass | Pass | Pass |
| terra-streaming | Pass | Pass | Pass |
| terra-routes | Pass | Pass | Pass |
| terra-vantage | Pass | Pass | Warn |
| terra-unified-api | Fail | Pass | Fail |
| terra-models | Pass | Pass | Pass |
| terra-api | Pass | Pass | Pass |
| skill-name-here | Pass | Pass | Pass |
| terra-cli | Pass | Pass | Warn |
| terra-mcp | Pass | Pass | Warn |

The sample covers all 12 indexed listings. Two listings carry both a Gen Agent Trust Hub Fail and a Snyk Fail (terra-mobile-sdk and terra-unified-api), and four carry a Snyk Warn (terra-lab-reports, terra-vantage, terra-cli and terra-mcp). These are documentation skills with no installable dependencies, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 731 combined installs across 12 indexed listings; 0 GitHub stars; MIT license; last pushed 2026-12-07. Counts drift over time.
- Three listings (terra-models, terra-api, skill-name-here) have no counterpart directory in the current skills/ tree; terra-models and terra-api are not described in the README's included-skills table, and skill-name-here is a placeholder name.
- The repository is published automatically from a private source and is read-only; pull requests here cannot be merged, so report corrections and bugs as issues.
- Three skills are pre-release (planned-workouts, routes, lab-reports); their APIs and guidance may change before general availability.
- The plugin's account connection needs the Terra CLI or the admin MCP server; a chat assistant without either falls back to the MCP server sign-in with dashboard approval.

## Related

- [SDK Generation Skills - Speakeasy Agent Suite Setup](/hermes/skills/catalog/sdk-generation-skills-setup)
- [AI Agent Skills - Skill Package Manager and Library](/hermes/skills/catalog/ai-agent-skills-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use `terra agent setup` for the recommended path; it installs the latest skills and configures every coding agent it finds.
- Read skills/index.json for the authoritative list of skills and the files each ships.
- For a chat assistant (claude.ai, Claude Desktop, ChatGPT), add the admin MCP server and use terra-mcp instead of terra-cli.
- The Terra API docs are LLM-friendly: append `.md` to any docs.tryterra.co URL for markdown.
- Run `npx skills update -y` periodically; manually installed skills do not update themselves.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
