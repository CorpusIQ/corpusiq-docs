---
title: "Prismic Skills - Headless CMS Agent Skill Setup"
description: "prismicio/skills: 1.7K combined installs; official agent skills that connect Claude Code, Codex and Cursor to the Prismic CLI and MCP server."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/prismicio-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "prismic", "headless cms", "content modeling"]
---

# Prismic Skills - Setup Guide

**Source:** [prismicio/skills](https://www.skills.sh/prismicio/skills) via skills.sh - 1.7K combined installs across 1 indexed listing; first seen December 7, 2026 (Dec 7 evening sweep)

**GitHub:** [prismicio/skills](https://github.com/prismicio/skills), 2 stars, no LICENSE file (the README states Apache-2.0), branch main, last pushed 2026-12-02, not archived. The skill lives under skills/prismic/SKILL.md, with a .mcp.json manifest that points the Prismic MCP server at https://mcp.prismic.io/mcp.

**Category:** Headless CMS (Prismic) - content modeling, slices, content and settings via the Prismic CLI and MCP server.

**Quality Tier:** 🟠 Orange. 2 Pass, 0 Warn, 1 Fail across 1 sampled skill; the single skill fails one scanner (Snyk).

prismicio/skills is Prismic's official agent skill, compatible with Claude Code, Codex, Cursor and other agents. It loads whenever Prismic is relevant, whether the agent is answering questions, doing lookups, configuring repository settings, modeling content types and slices, working with content, localization, previews, API tokens or webhooks, syncing local models, or reading Prismic documentation.

The skill connects the agent to two Prismic tools: the Prismic CLI (npx prismic), used to manage models and settings, and the Prismic MCP server (https://mcp.prismic.io/mcp), used to read and write content. The SKILL.md instructs the agent to prefer npx prismic for everything it can do, to create, update and publish content through the MCP server, and to avoid the Migration API and write tokens unless the user asks. The CLI sends usage data to Segment and errors to Sentry unless PRISMIC_TELEMETRY_ENABLED=false is set.

## Installation

```bash
npx skills add --global prismicio/skills
```

The MCP server is defined in the repo's .mcp.json (type http, url https://mcp.prismic.io/mcp). Sign in with your Prismic account the first time your agent uses it; sign in to the CLI with npx prismic login.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| prismic | 1,698 | Loading Prismic guidance for questions, lookups, configuration, repository settings, content modeling, content types, slices, content, localization, previews, API tokens, webhooks and syncing local models. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

This is a small but authoritative vendor skill: rather than a broad suite, Prismic ships one skill that loads on any mention of Prismic and routes the agent to the correct tool for each job. The split is the useful part, the CLI (npx prismic) owns models and settings while the MCP server owns content reads and writes, which keeps destructive operations like the Migration API and write tokens behind an explicit user opt-in. The .mcp.json manifest shows the clean pattern for shipping an MCP server alongside a skill so an agent can connect it without hand-holding. For builders on a headless CMS, this is a model for turning "go read the docs" into a one-line install with the tool routing encoded. The telemetry opt-out (PRISMIC_TELEMETRY_ENABLED=false) is a concrete example of documenting what an agent-side tool phones home and how to silence it.

## Usage

| You say | What happens |
|---|---|
| "How do I model a new content type?" | The skill loads and walks through Prismic content modeling and content type setup. |
| "Create and publish a page" | It uses the Prismic MCP server to create, update and publish the content. |
| "Sync my local models" | It runs npx prismic to sync local models with the repository. |
| "Add a new slice to my project" | It guides slice creation through the Prismic CLI. |
| "Set up previews" | It configures previews through the Prismic CLI and repository settings. |
| "Configure an API token" | It explains token setup and connects the MCP server where needed. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/prismicio/skills/main/skills/prismic/SKILL.md | head -n 20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/prismicio/skills
```

Both URLs return 200.

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| prismic | Pass | Pass | Fail |

prismic carries a Snyk Fail verdict; Gen Agent Trust Hub and Socket pass. The repository has no LICENSE file although the README embeds Apache-2.0 terms.

## Limitations

- Snapshot data, verified December 7, 2026: 1,698 combined installs across 1 indexed listing; 2 GitHub stars; no LICENSE file (README states Apache-2.0); last pushed 2026-12-02. Counts drift over time.
- No LICENSE file is present in the repository although the README embeds Apache-2.0 terms; treat the license as claimed but not filed and confirm before redistribution.
- The Snyk scanner returns a Fail on the single skill; re-check the skills.sh security page before production use.
- The Prismic CLI sends usage data to Segment and errors to Sentry; set PRISMIC_TELEMETRY_ENABLED=false to turn both off.
- A single skill that loads on any Prismic reference; it is not a suite of per-task skills.
- The repository is small (2 stars) and the install index counts a single listing.

## Related

- [Contentful Skills - Headless CMS Agent Setup](/hermes/skills/catalog/contentful-skills-setup)
- [Drupal Canvas Skills - Code Components Setup](/hermes/skills/catalog/drupal-canvas-skills-setup)
- [Content Operating System - Research and Cardiology Setup](/hermes/skills/catalog/integrated-content-os-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Sign in to the CLI with npx prismic login before your first command; the CLI download happens on first run.
- Prefer the MCP server for content and the CLI for models and settings, matching the SKILL.md split.
- Set PRISMIC_TELEMETRY_ENABLED=false in your agent's environment to disable Segment and Sentry reporting.
- Read npx prismic --help before the first command; the SKILL.md requires it.
- Don't use the Migration API or a write token unless the user explicitly asks.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
