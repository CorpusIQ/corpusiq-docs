---
title: "Teable Agent Skills - AI Spreadsheet Operations Setup"
description: "teableio/agent-skills: 0.7K combined installs. Two Teable skills plus the plugin to operate bases and build apps through the teable CLI."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/teable-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "database", "spreadsheet", "mcp"]
---

# Teable Agent Skills - Setup Guide

**Source:** [teableio/agent-skills](https://www.skills.sh/teableio/agent-skills) via skills.sh - 0.7K combined installs across 2 indexed listings; first seen 2026-11-29 (Nov 29 evening sweep)

**GitHub:** [teableio/agent-skills](https://github.com/teableio/agent-skills) - 18 stars, MIT license, branch main, last pushed 2026-11-26; the two skills live under plugins/teable/skills/ alongside .claude-plugin/ and .agents/ manifests, build scripts and a workbuddy/ connector.

**Category:** Productivity - operate Teable bases and build Teable apps through the teable CLI and a hosted MCP server

**Quality Tier:** 🟠 Orange - both sampled listings fail Snyk while Gen Agent Trust Hub and Socket pass.

Teable Agent Skills bundles two skills and a plugin for Teable, an AI spreadsheet for business. teable-assistant-ops operates projects (tables, fields, views, records, SQL queries, automations and apps) through the teable CLI, while teable-app-builder builds, changes and publishes Teable apps. The plugin points at Teable's hosted MCP server, https://mcp.teable.ai/mcp, so nothing runs locally. The skills.sh index lists two listings at 644 and 72 installs.

## Installation

The README ships a Quick Start plus per-client plugin steps. Install the skills for any Agent Skills-compatible agent:

```bash
npx skills add https://github.com/teableio/agent-skills
```

Then install and authenticate the Teable CLI (Node.js 18 or later):

```bash
npm install -g @teable/cli
teable auth status || teable auth login
```

Both skills call the @teable/cli npm package, which signs in through the browser. The plugin points at Teable's hosted MCP server (https://mcp.teable.ai/mcp, Streamable HTTP, OAuth 2.1): nothing runs locally and no API key is pasted. For Claude Code, run `claude plugin marketplace add teableio/agent-skills` then `claude plugin install teable@teable`; for Codex, `codex plugin marketplace add teableio/agent-skills` then `codex plugin add teable@teable`. Cursor, VS Code and other MCP clients can add the server URL directly in their mcpServers config.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| teable-assistant-ops | 644 | Operate Teable projects: tables, fields, views, records, SQL queries, automations, headless routines, apps, image generation and web scraping through the teable CLI. |

The remaining 1 indexed listing is teable-app-builder (72 installs).

## Why This Matters for Hermes Agents

Teable Agent Skills is a clean reference for wiring an agent to a structured data product through a CLI and a hosted MCP server. The skills enforce a read-before-write process, and the MCP server annotates every tool that changes data, so a client asks for confirmation before any write and a read-only grant hides every writing tool. That is a transferable safety pattern for any Hermes integration over a REST or SQL backend. The repo also demonstrates one source serving every installer: the skills alone via npx skills add, a Claude Code and Codex plugin, and an OpenAI variant with a stricter tool surface. For Hermes, the takeaway is the structure itself: a SKILL.md entry point with api-reference/ and guides/ directories that agents load on demand, keeping the base prompt small and the details lazy.

## Usage

| You say | What happens |
|---|---|
| "Create records in a Teable table" | Runs create-records via the MCP tools or the teable CLI, following the read-before-write process. |
| "Query a project's tables with SQL" | Runs a read-only SQL SELECT across the base. |
| "Build and publish a Teable app" | Uses teable-app-builder: teable app init, the local dev loop, then teable app push and publish. |
| "Generate an image or a chart" | Calls the image generation and chart tools available to the assistant. |
| "Scrape a LinkedIn or Amazon page" | Uses the web scraping tools exposed through the teable CLI. |

## Verification

The two SKILL.md files live under plugins/teable/skills/. Fetch each to review the frontmatter and instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/teableio/agent-skills/main/plugins/teable/skills/teable-assistant-ops/SKILL.md
```

```bash
curl -sL https://raw.githubusercontent.com/teableio/agent-skills/main/plugins/teable/skills/teable-app-builder/SKILL.md
```

To review the MCP server definition the plugin ships, fetch the manifest:

```bash
curl -sL https://raw.githubusercontent.com/teableio/agent-skills/main/plugins/teable/.mcp.json
```

To confirm the full 84-file layout, list the tree:

```bash
curl -sL "https://api.github.com/repos/teableio/agent-skills/git/trees/main?recursive=1"
```

The tree holds the two skills under plugins/teable/skills/, with teable-assistant-ops carrying a sizable api-reference/ directory and a guides/ directory, plus .claude-plugin/ and .agents/ marketplace manifests and build scripts.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| teable-assistant-ops | Pass | Pass | Fail |
| teable-app-builder | Pass | Pass | Fail |

Both sampled listings fail Snyk while Gen Agent Trust Hub and Socket pass on both, which is why the tier above is Orange. That is two Fail cells and no Warn cells: teable-assistant-ops fails Snyk and teable-app-builder fails Snyk. Snyk flags commonly relate to dependency vulnerability scans, so re-check the skills.sh security pages before production use. The plugin connects to Teable's hosted MCP server over OAuth 2.1 and the teable CLI signs in through the browser, so no API key is pasted into the repository.

## Limitations

- Snapshot data, verified 2026-11-29: 716 combined installs across 2 indexed listings; 18 GitHub stars; MIT license; last pushed 2026-11-26. Counts drift over time.
- teable-app-builder sits at 72 installs, far below teable-assistant-ops at 644, so it is covered in the tail note rather than the table above.
- The plugin requires Node.js 18 or later and a browser sign-in for the teable CLI.
- The MCP server itself lives in the Teable codebase; this repository only describes how clients reach it, so the tool definitions cannot be audited from this repo alone.
- The OpenAI plugin variant connects to a stricter endpoint and drops search-api, call-api-read and call-api-write.
- Self-hosted instances must point clients at the deployment's own /mcp URL instead of mcp.teable.ai.

## Related

- [PlanetScale Database Skills - MySQL & Postgres](/hermes/skills/catalog/planetscale-database-skills-setup)
- [DuckDB Skills - Local Analytics for Agents](/hermes/skills/catalog/duckdb-skills-setup)
- [Supabase Server Skill - Edge Function Auth Setup](/hermes/skills/catalog/supabase-server-skills-setup)
- [CockroachDB Agent Skills - Operational Database Setup](/hermes/skills/catalog/cockroachdb-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read both SKILL.md files before installing; the curl paths above return them.
- Use npx skills add https://github.com/teableio/agent-skills for a reproducible install.
- Grant read-only permissions if you only need query access; it hides every writing tool.
- For self-hosted Teable, point the client at the deployment's own /mcp URL and add --endpoint to teable auth login.
- Create a personal access token for clients without a browser (CI, scripts) and pass it as Authorization: Bearer.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
