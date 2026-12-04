---
title: "Pipefy AI Toolkit - Process Automation Skills Setup"
description: "pipefy/ai-toolkit: 14,642 combined installs across 20 indexed listings, a vendor toolkit led by process observability skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pipefy-ai-toolkit-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "pipefy", "process observability", "mcp"]
---

# Pipefy AI Toolkit - Setup Guide

**Source:** [pipefy/ai-toolkit](https://www.skills.sh/pipefy/ai-toolkit) via skills.sh - 14,642 combined installs across 20 indexed listings; first seen 2026-12-04 (Dec 4, 2026 morning sweep)

**GitHub:** [pipefy/ai-toolkit](https://github.com/pipefy/ai-toolkit), 54 stars, Apache-2.0 license, branch main, last pushed 2026-12-04, not archived. 20 SKILL.md files in the tree, 19 under `plugins/pipefy/skills/<name>/` and one under `.github/skill-template/`.

**Category:** Business Automation - Pipefy's official vendor toolkit for its pipes, cards, and automations.

**Quality Tier:** 🟠 Orange. 10 of 20 skills sampled: 25 Pass, 4 Warn, 1 Fail verdicts across the three scanners. Snyk returned the single Fail on pipefy-process-intelligence and Warns on pipefy-pipes-and-cards, pipefy-automations, pipefy-api-fallback, and pipefy-process-design.

This is Pipefy's official AI toolkit, an MCP server, a CLI, and a GraphQL SDK plus a set of Anthropic-format skill playbooks that connect Claude Code, Cursor, and other agents to Pipefy. The three runtime surfaces all call Pipefy's API with the signed-in account's permissions, while the skills cover common workflows such as observability, pipes and cards, automations, reports, and portal setup. Because it is vendor-maintained, the skills encode Pipefy's own operations model rather than a third-party guess at how the platform works.

The leading skill is pipefy-observability, which reads AI agent logs, automation execution logs, org-level usage stats, and AI credit consumption. It is closely followed by pipefy-pipes-and-cards, which creates, reads, updates, and deletes pipes, phases, phase fields, labels, cards, comments, and field conditions.

## Installation

```bash
# Skills only (any Markdown-aware agent)
npx skills add pipefy/ai-toolkit

# Claude Code fastest start (hosted MCP)
claude mcp add --transport http --scope user --client-id pipefy-mcp pipefy https://mcp.pipefy.com/mcp

# CLI only (terminal, scripts, or CI)
uv tool install pipefy-cli
pipefy auth login
```

Register exactly one Pipefy MCP server at a time. The hosted server uses your client's OAuth prompt; local paths use `pipefy auth login`, a service account, or a `PIPEFY_TOKEN`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pipefy-observability | 849 | AI agent logs, automation execution logs, org usage stats, AI credit consumption, export history. |
| pipefy-pipes-and-cards | 847 | Read, create, update, or delete pipes, phases, labels, cards, comments, and field conditions. |
| pipefy-automations | 847 | Create, read, update, or delete traditional if/then and prompt-driven AI automations. |
| pipefy-portal-setup | 844 | List, create, or configure Pipefy portals, pages, page elements, and sub-portals. |
| pipefy-introspection | 844 | Discover GraphQL type shapes, mutation signatures, and enum values as a fallback. |
| pipefy-api-fallback | 844 | Call the Pipefy GraphQL API directly via curl or httpx as a last resort. |
| pipefy-reports | 843 | Create, read, update, delete, or export pipe and org reports. |
| pipefy-relations | 843 | Link pipes, tables, or cards across workflows. |
| pipefy-process-design | 843 | Design a process with the user before building, with steps, owners, and decision rules. |
| pipefy-process-intelligence | 841 | Analyze an existing pipe for automation gaps, bottlenecks, and improvement opportunities. |

This table lists the 10 skills skills.sh sampled for security. The remaining 10 cover attachments, members and email webhooks, AI agents, database tables, toolkit setup, iPaas, building, process impact, a skill template, and HTML interfaces.

## Why This Matters for Hermes Agents

A Hermes agent that manages Pipefy workflows gains a vendor-authored playbook set instead of a hand-rolled GraphQL wrapper. The pipefy-observability skill removes the guess of where AI agent logs and automation run history live, returning org-level usage and credit consumption in one call. pipefy-pipes-and-cards removes repeated reads of the Pipefy schema, giving the agent a documented path for pipes, phases, labels, cards, comments, and field conditions. The introspection and api-fallback skills provide a three-tier resolution path, so when a dedicated operation is missing the agent can discover the GraphQL shape or call the API directly rather than stalling. The MCP server and CLI share one SDK, which means a Hermes agent can read the same data through whichever surface the host exposes. Skills are plain Markdown playbooks, so the agent can read prerequisites, tool tables, and success criteria before acting, keeping answers grounded.

## Usage

| You say | What happens |
|---|---|
| "Show me the AI agent logs for this org" | pipefy-observability pulls agent and automation execution logs plus usage stats. |
| "Create a card in the QA phase" | pipefy-pipes-and-cards creates the card in the named phase. |
| "Design a new approval process" | pipefy-process-design walks through steps, owners, and decision rules before building. |
| "Why is this pipe slow?" | pipefy-process-intelligence analyzes the pipe for bottlenecks and automation gaps. |
| "Export a report of open cards" | pipefy-reports triggers the async export, polls, and downloads the file. |

## Verification

```bash
# Confirm the skill playbook landed
ls ~/.claude/skills/pipefy-observability/SKILL.md

# Confirm the CLI is installed and signed in
pipefy --version
pipefy auth login

# Fetch the raw SKILL.md at the pinned branch
curl -s https://raw.githubusercontent.com/pipefy/ai-toolkit/main/plugins/pipefy/skills/pipefy-observability/SKILL.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pipefy-observability | Pass | Pass | Pass |
| pipefy-pipes-and-cards | Pass | Pass | Warn |
| pipefy-automations | Pass | Pass | Warn |
| pipefy-portal-setup | Pass | Pass | Pass |
| pipefy-introspection | Pass | Pass | Pass |
| pipefy-api-fallback | Pass | Pass | Warn |
| pipefy-reports | Pass | Pass | Pass |
| pipefy-relations | Pass | Pass | Pass |
| pipefy-process-design | Pass | Pass | Warn |
| pipefy-process-intelligence | Pass | Pass | Fail |

Of the 30 sampled cells, 25 are Pass, 4 are Warn, and 1 is Fail (Snyk on pipefy-process-intelligence), so review that skill before production use.

## Limitations

- Snapshot data, verified 2026-12-04: 14,642 combined installs across 20 indexed listings; 54 GitHub stars; Apache-2.0 license; last pushed 2026-12-04. Counts drift over time.
- The toolkit requires a Pipefy account; the Apache-2.0 license grants no rights to the Pipefy service itself.
- The hosted MCP server omits tools that read a file on your machine, so local-file tools need a local server or the CLI.
- The skills tool sends its own telemetry unless `DISABLE_TELEMETRY` or `DO_NOT_TRACK` is set in the environment.
- Pre-1.0 releases are beta and may change or be discontinued, per the README.

## Related

- [Honeycomb Agent Skill - Observability Setup](/hermes/skills/catalog/honeycomb-agent-skill-setup) - another observability-first skill, here for the agent side rather than a process platform.
- [n8n Skills - Workflow Automation for Business](/hermes/skills/catalog/n8n-skills-setup) - a comparable business-workflow automation vendor with its own skill set.
- [MCP Integration - MCP Server Integration Setup](/hermes/skills/catalog/mcp-integration-setup) - the MCP surface this toolkit's server plugs into.
- [Skills Catalog](/hermes/skills/catalog)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start skills-only with `npx skills add pipefy/ai-toolkit`, then add the MCP server only if the host can talk MCP.
- Cheapest verification is `ls` of the skill directory plus a `pipefy --version` check.
- Register exactly one MCP server; use the hosted URL for a quick start and the local server only when you need local-file tools.
- Set `DISABLE_TELEMETRY` (or `DO_NOT_TRACK`) before running the skills tool if you want to keep telemetry off.
- Run `pipefy auth login` once and reuse the session; destructive CLI commands prompt unless you pass `--yes`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
