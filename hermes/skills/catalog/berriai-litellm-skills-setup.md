---
title: "litellm-skills - LiteLLM Proxy Management Setup"
description: "Setup guide for berriai/litellm-skills: 2.8K combined installs across 22 listings; skills for users, keys, models and teams on a live LiteLLM proxy."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/berriai-litellm-skills/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "litellm", "llm proxy", "gateway"]
---

# litellm-skills - Setup Guide

**Source:** [berriai/litellm-skills](https://www.skills.sh/berriai/litellm-skills) via skills.sh - 2.8K combined installs across 22 indexed listings; first seen December 2026 (Dec 12, 2026 evening sweep)

**GitHub:** 115 stars, MIT license, `main` branch, last pushed 2026-12-08. Twenty-two skill directories at the repo root (one `<name>/SKILL.md` each), plus an `install.sh` installer and a README.

**Category:** LiteLLM proxy operations (users, teams, keys, organizations, models, MCP servers, agents)

**Quality Tier:** 🟠 Orange. 20 of 22 sampled skills, 3 scanners each: 51 Pass, 0 Warn, 9 Fail.

litellm-skills ships Agent Skills for managing live LiteLLM proxy deployments. Each skill drives one REST call against the proxy - POST /model/new for add-model, POST /key/generate for add-key, and so on - collecting the fields it needs and asking for confirmation before it changes anything. The only hard requirements are curl, a running LiteLLM proxy, and a proxy admin key (not a virtual key scoped to `llm_api_routes`).

The 22 skills are a create/update/delete triad per object type. Models, API keys, users, teams, organizations, MCP servers and agents each have add, update and delete skills; view-usage reports daily spend and token activity, and upgrade-risk checks release notes and migrations against your config, database settings and traffic (upgrade-risk additionally needs git and python3).

## Installation

```sh
curl -fsSL https://raw.githubusercontent.com/BerriAI/litellm-skills/main/install.sh | sh
```

Before running it, confirm the README prerequisites: curl installed, a running LiteLLM proxy, and a proxy admin key (not a virtual key scoped to `llm_api_routes`).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| add-model | 180 | Add a new model to a live LiteLLM proxy: pick a provider, enter the deployment name and credentials, then test-call the model to confirm routing. |
| add-key | 159 | Generate a new API key on a live LiteLLM proxy with alias, scope, budget, models and expiry. |
| delete-model | 150 | Remove a model from a live LiteLLM proxy after confirming the model name or id. |
| add-mcp | 141 | Register a new MCP server on a live LiteLLM proxy with name, transport type, URL and optional auth. |
| delete-key | 139 | Delete one or more API keys from a live LiteLLM proxy after confirmation. |
| add-user | 139 | Create a new user on a live LiteLLM proxy with email, role and optional budget and model limits. |
| add-agent | 138 | Create a new AI agent on a live LiteLLM proxy with name, underlying model and optional MCP server access. |
| delete-mcp | 137 | Delete an MCP server from a live LiteLLM proxy after confirming the server id. |
| add-team | 136 | Create a new team on a live LiteLLM proxy with name, budget and allowed models. |
| delete-agent | 135 | Delete an AI agent from a live LiteLLM proxy after confirming the agent id. |
| delete-user | 133 | Delete one or more users from a live LiteLLM proxy after confirmation. |
| view-usage | 132 | Query daily spend and token activity on a live LiteLLM proxy, broken down by user, team, org, tag, job or model. |
| add-org | 132 | Create a new organization on a live LiteLLM proxy with name, budget and allowed models. |
| delete-team | 131 | Delete one or more teams from a live LiteLLM proxy after confirmation. |
| delete-org | 131 | Delete one or more organizations from a live LiteLLM proxy after confirmation. |

The remaining 7 indexed listings range from 3 to 118 installs.

## Why This Matters for Hermes Agents

An agent managing a LiteLLM proxy cannot guess endpoint shapes; a wrong POST /key/generate payload either fails or, worse, creates the wrong scope. These skills encode the exact REST contract per operation and force a confirmation before any delete, so a Hermes agent provisions and removes users, keys and models the way a careful operator would. The create/update/delete coverage means every object type on the proxy - models, keys, users, teams, orgs, MCP servers, agents - has a matching skill, and view-usage closes the loop by showing the spend and token impact of whatever was just changed. upgrade-risk is the one skill that thinks about time: it reviews release notes and migrations before a proxy upgrade and hands back manual steps plus approved edits to a separate config copy.

## Usage

| You say | What happens |
|---|---|
| "Add a model to my LiteLLM proxy" | add-model walks through provider, deployment name and credentials, calls POST /model/new, then test-calls the model to confirm it routes. |
| "Create an API key for a team" | add-key asks for alias, scope, budget, models and expiry, then calls POST /key/generate. |
| "Register an MCP server" | add-mcp asks for name, transport, URL and optional auth, then calls POST /v1/mcp/server. |
| "What did we spend last week?" | view-usage queries daily spend and token activity, broken down by user, team, org, tag, job or model. |
| "Remove a model from the proxy" | delete-model asks for the model name or id, confirms, then calls POST /model/delete. |
| "Check the risk before I upgrade the proxy" | upgrade-risk checks release notes and migrations against config, database settings and traffic, then gives manual steps and approved edits to a separate config copy. |

## Verification

After the install script runs, confirm the skill directories are present, then probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL https://raw.githubusercontent.com/BerriAI/litellm-skills/main/install.sh | sh
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/BerriAI/litellm-skills/main/add-model/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 12, 2026) - re-check the security pages on skills.sh before production use:

Gen Agent Trust Hub and Socket pass on all 20 sampled skills; nine carry a Snyk Fail cell (add-model, add-mcp, delete-key, add-agent, view-usage, add-org, update-model, update-key, update-mcp).

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| add-model | Pass | Pass | Fail |
| add-key | Pass | Pass | Pass |
| delete-model | Pass | Pass | Pass |
| add-mcp | Pass | Pass | Fail |
| delete-key | Pass | Pass | Fail |
| add-user | Pass | Pass | Pass |
| add-agent | Pass | Pass | Fail |
| delete-mcp | Pass | Pass | Pass |
| add-team | Pass | Pass | Pass |
| delete-agent | Pass | Pass | Pass |
| delete-user | Pass | Pass | Pass |
| view-usage | Pass | Pass | Fail |
| add-org | Pass | Pass | Fail |
| delete-team | Pass | Pass | Pass |
| delete-org | Pass | Pass | Pass |
| update-model | Pass | Pass | Fail |
| update-key | Pass | Pass | Fail |
| update-mcp | Pass | Pass | Fail |
| update-user | Pass | Pass | Pass |
| update-team | Pass | Pass | Pass |

The sample covers 20 of the 22 indexed listings.

## Limitations

- Snapshot data, verified December 12, 2026: 2,783 combined installs across 22 indexed listings; 115 GitHub stars; MIT; last pushed 2026-12-08. Counts drift over time.
- The security sample covers 20 of the 22 indexed listings; update-agent and upgrade-risk have no published verdicts here.
- upgrade-risk needs git and python3 in addition to curl, and writes approved edits to a separate config copy rather than the live one.
- The skills assume a proxy admin key; a virtual key scoped to `llm_api_routes` does not have the access these skills need.

## Related

- [Langfuse Agent Skills - LLM Observability Setup](/hermes/skills/catalog/langfuse-agent-skills-setup)
- [Langfuse Skills - Repository Maintenance Setup](/hermes/skills/catalog/langfuse-langfuse-setup)
- [AI Skills - Hosted Services and Database Setup](/hermes/skills/catalog/sanjay-ai-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run add-model first and confirm the test call routes before wiring keys and teams to it.
- Keep a proxy admin key handy; a virtual key scoped to `llm_api_routes` cannot drive these skills.
- Use view-usage after any change to confirm spend and token attribution by team or model.
- Answer the confirmation prompt on delete skills; they all ask before removing users, keys, models, teams or orgs.
- For upgrade-risk, have git and python3 available so the migration check can run.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
