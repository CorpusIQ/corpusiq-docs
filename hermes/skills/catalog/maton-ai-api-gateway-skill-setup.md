---
title: "Maton API Gateway Skill - Managed Auth Setup"
description: "Setup guide for maton-ai/api-gateway-skill: 1.4K combined installs across 1 listing; call Slack, HubSpot, Salesforce and more with one API key."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/maton-ai-api-gateway-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "api gateway", "integrations", "connectors"]
---

# Maton API Gateway - Setup Guide

**Source:** [maton-ai/api-gateway-skill](https://www.skills.sh/maton-ai/api-gateway-skill) via skills.sh - 1.4K combined installs across 1 indexed listing; first seen Dec 12, 2026 (Dec 12, 2026 morning sweep)

**GitHub:** 36 stars, MIT license, `main` branch, last pushed 2026-12-07. A canonical SKILL.md at the repository root with a references/ directory documenting each provider, plus per-harness plugin copies under providers/claude, providers/codex, and providers/cursor (skills/api-gateway/SKILL.md) and a Kiro Power under providers/kiro.

**Category:** API gateway with managed auth

**Quality Tier:** 🟡 Beta - 0 Fail cells and 2 Warn cells across 1 sampled verdict.

maton-ai/api-gateway-skill is a single skill that routes an agent's third-party API calls through the Maton gateway, which injects the credential for an app the user has already connected. One API key reaches Slack, HubSpot, Salesforce, Google Workspace, Shopify, and more than a hundred other providers, each with its own access-policy and scopes documentation in the references/ directory. Every call goes to an app the user connected; it is not a general-purpose browser or network client, and it cannot reach a service with no Maton connection.

The skill also manages event triggers, webhook destinations, and local `--exec` handlers, which are separate, higher-risk capabilities beyond a normal API call. Default to read and list calls; every write, connection, trigger, destination, or handler needs explicit user confirmation. The repository carries an MIT license, and the single sampled verdict is Pass on the Gen Agent Trust Hub with Warns on Socket and Snyk.

## Installation

Set the API key first: sign in at maton.ai, open maton.ai/settings, and copy your API key.

```bash
export MATON_API_KEY="***"
```

Install the skill directly into any supported agent:

```bash
npx skills add maton-ai/api-gateway-skill
```

Or install a plugin for a specific harness. Claude Code:

```bash
claude plugin marketplace add maton-ai/api-gateway-skill
claude plugin install api-gateway@maton-plugins
```

Codex:

```bash
codex plugin marketplace add maton-ai/api-gateway-skill
codex plugin add api-gateway@maton-plugins
```

Cursor:

```bash
/add-plugin maton-ai/api-gateway-skill
```

The skill requires outbound network access to maton.ai; on Claude Code Team and Enterprise plans an organization owner must allowlist the domain.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| api-gateway | 1,390 | Calling third-party APIs through the Maton gateway, which injects the credential for an app the user has already connected. |

No indexed listings fall below the threshold.

## Why This Matters for Hermes Agents

Connector sprawl is the most tedious part of building an agent that acts on real business data. This skill replaces per-service SDKs and OAuth plumbing with one gateway call: the agent names a connected app and a concrete action, and the Maton gateway injects the right credential. A single API key covers Slack, HubSpot, Salesforce, Google Workspace, Shopify, and over a hundred more providers.

The design is deliberately read-first: default to read and list calls, and require explicit user confirmation for every write, connection, trigger, webhook destination, or local `--exec` handler. That separation is what makes the skill safe to hand to an autonomous agent; the dangerous surface is opt-in. For a Hermes agent that must reach a customer's tools without hardcoding a credential per service, this is a compact, maintained integration layer.

## Usage

| You say | What happens |
|---|---|
| "Send a message to our Slack channel" | The gateway calls the Slack API with the connected workspace credential and posts the message. |
| "Pull the latest deals from HubSpot" | The gateway queries the CRM and returns the connected account's deals. |
| "Update row 12 in this Google Sheet" | The gateway writes to the connected Google Workspace account after you confirm. |
| "File an issue in GitHub" | The gateway creates the issue in the connected repo, pending your confirmation. |
| "Run a search through my connected scraping provider" | The gateway forwards the query to the connected provider and returns results. |
| "Trigger this webhook on new Stripe events" | The gateway manages the event trigger and its webhook destination, a write that needs confirmation. |

## Verification

Confirm the skill landed in the agent skills directory after install, and probe the canonical SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/maton-ai/api-gateway-skill/main/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 12, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| api-gateway | Pass | Warn | Warn |

The sample covers 1 of the 1 indexed listings. The single sampled skill is Pass on the Gen Agent Trust Hub with Warns on Socket and Snyk.

## Limitations

- Snapshot data, verified Dec 12, 2026: 1,390 combined installs across 1 indexed listing; 36 GitHub stars; MIT; last pushed 2026-12-07. Counts drift over time.
- The gateway reaches only apps the user has already connected; it cannot call a service with no Maton connection.
- It is not a general-purpose browser or network client; it cannot fetch arbitrary URLs.
- Triggers, webhook destinations, and local `--exec` handlers are high-risk capabilities beyond a normal API call; confirm each one.
- The skill requires outbound network access to maton.ai, which may need an organization owner to allowlist the domain on Claude Code Team and Enterprise plans.

## Related

- [Apideck API Skills - 146 Connector Unified API Setup](/hermes/skills/catalog/api-skills-setup)
- [Scavio Skills - E-Commerce Data API Skills Setup](/hermes/skills/catalog/scavio-skills-setup)
- [GitLab MCP Skill - GitLab API Access for Agents](/hermes/skills/catalog/zereight-gitlab-mcp-setup)
- [Microsoft Graph Skill - MS Graph API Knowledge Setup](/hermes/skills/catalog/msgraph-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Default to read and list calls; the gateway is read-first by design, and every write or connection needs your confirmation.
- Set MATON_API_KEY once in the environment rather than pasting it into prompts.
- Review each app's access-policy and scopes files in references/ before the first call to a new provider.
- Use the plugin route for Claude Code, Codex, or Cursor so the skill updates with the marketplace.
- On Claude Desktop or Claude Cowork with restricted network access, prefer the Maton MCP server, which does not need allowlisting.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
