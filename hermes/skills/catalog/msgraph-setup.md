---
title: "Microsoft Graph Skill - MS Graph API Knowledge Setup"
description: "merill/msgraph: 1.5K combined installs, local Microsoft Graph API knowledge and call tooling for AI agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/msgraph-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "microsoft graph", "microsoft 365", "api"]
---

# Microsoft Graph Skill - Setup Guide

**Source:** [merill/msgraph](https://www.skills.sh/merill/msgraph) via skills.sh - 1.5K combined installs across 1 indexed listing; first seen 2026-12-03 (Dec 3, 2026 evening sweep)

**GitHub:** [merill/msgraph](https://github.com/merill/msgraph), 123 stars, MIT license, branch main, last pushed 2026-12-03, not archived. The installable skill ships at skills/msgraph/SKILL.md, backed by a Go CLI (cmd/) and bundled indexes under skills/msgraph/references/ plus platform binaries in skills/msgraph/scripts/bin/.

**Category:** Microsoft 365 - Microsoft Graph API knowledge and call tooling for AI agents

**Quality Tier:** 🟠 Orange. 1 of 1 skills sampled: 1 Pass, 1 Warn, 1 Fail verdict across the three scanners. Gen Agent Trust Hub reports a Fail and Socket a Warn on the sampled skill.

msgraph (merill/msgraph) gives AI agents up-to-date knowledge of the complete Microsoft Graph API. Because models are trained on data months old while Graph changes weekly, the skill bundles the full API surface as local indexes - 27,700+ OpenAPI endpoints, 6,200+ endpoint docs, 4,200+ resource schemas and a growing set of community samples - so an agent can search them in milliseconds with zero network calls.

Beyond search, the skill can execute Graph calls directly. A bundled Go CLI offers sample search, API-docs search, OpenAPI search and graph-call subcommands, with MSAL authentication (interactive browser flow, device-code fallback and app-only auth) and a safe-by-default posture where GET is allowed and write operations require explicit confirmation.

## Installation

Install the skill from skills.sh:

```bash
npx skills add merill/msgraph
```

Or download from GitHub Releases and extract into the agent skills directory:

```bash
curl -fsSL -o msgraph.zip https://github.com/merill/msgraph/releases/latest/download/msgraph.zip
unzip msgraph.zip -d ~/.claude/skills/
```

Search the Graph API locally with no auth needed:

```bash
msgraph sample-search --query "conditional access policies"
msgraph api-docs-search --endpoint /users --method GET
msgraph openapi-search --query "send mail"
```

Execute Graph calls after signing in:

```bash
msgraph auth signin
msgraph graph-call GET /me
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| msgraph | 1,486 | Search 27,700+ Graph APIs, endpoint docs, resource schemas and samples locally, and optionally execute Graph calls |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The core problem the skill solves is stale knowledge: Graph has 27,700 APIs that change weekly, and an agent trained on older data hallucinates endpoints, uses deprecated paths and misses required permissions. Bundling the API surface as local searchable indexes removes the network round-trip and the guesswork - the agent can verify an endpoint, its permissions and its query parameters before writing the call. The safe-by-default split (GET allowed, writes require confirmation) is a model for any skill that executes external APIs, and the MSAL auth paths (browser, device-code, app-only) cover both interactive and unattended use. For Hermes agents doing Microsoft 365 automation, this skill is the difference between an agent that knows Graph and one that guesses it.

## Usage

| You say | What happens |
|---|---|
| "How do I list all users via Microsoft Graph?" | The skill searches the local OpenAPI and API-docs indexes and returns the exact endpoint, permission and query parameters |
| "What permission does /users need for GET?" | api-docs-search returns the endpoint's permission requirements without a network call |
| "Send an email via Graph" | Routes through a write path that requires explicit confirmation before executing |
| "Get the current user profile" | After auth, runs msgraph graph-call GET /me |
| "Find a sample for listing conditional access policies" | sample-search returns a hand-verified community sample mapping the task to the exact query |

## Verification

After install, confirm the skill registered:

```bash
npx skills list
```

Review the SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/merill/msgraph/main/skills/msgraph/SKILL.md
```

Confirm the bundled indexes shipped:

```bash
ls skills/msgraph/references/
```

## Security

skills.sh verdicts for sampled skills (verified Dec 3, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| msgraph | Fail | Warn | Pass |

Across the 1 sampled skill there are 1 Pass, 1 Warn and 1 Fail cell; Gen Agent Trust Hub reports the Fail and Socket the Warn.

## Limitations

- Snapshot data, verified 2026-12-03: 1,486 combined installs across 1 indexed listing; 123 GitHub stars; MIT license; last pushed 2026-12-03. Counts drift over time.
- Gen Agent Trust Hub reports a Fail and Socket a Warn on the sampled skill; re-check the security pages on skills.sh before production use.
- Write operations require explicit confirmation, and direct API execution needs an authenticated connection (or a compatible Microsoft Graph MCP server).
- The skill searches locally, so index freshness depends on how recently the skill itself was refreshed.
- The default API version is beta; set MSGRAPH_API_VERSION to v1.0 for production.

## Related

- [Microsoft Azure AI Foundry Skills - Enterprise Agent](/hermes/skills/catalog/microsoft-azure-skills-setup)
- [Microsoft Learn Agent Skills - Azure and .NET Docs](/hermes/skills/catalog/microsoftdocs-agent-skills-setup)
- [Claude Office Skills Suite - Business Document Skills](/hermes/skills/catalog/claude-office-skills-suite-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run sample-search before writing a call - the hand-verified samples map tasks to exact queries.
- Prefer v1.0 over beta in production; set MSGRAPH_API_VERSION=v1.0.
- Use MSGRAPH_NO_TOKEN_CACHE=true for ephemeral or shared environments.
- Combine with a Microsoft Graph MCP server when you want the MCP layer to execute rather than the bundled CLI.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
