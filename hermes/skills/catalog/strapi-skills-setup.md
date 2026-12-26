---
title: "Strapi Skills - CMS and Plugin Development Setup"
description: "strapi/skills: 1.2K combined installs across 5 listings; agent skills for Strapi docs lookup, version upgrades, MCP capabilities and product planning."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/strapi-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "strapi", "cms", "mcp", "agent skills"]
---

# Strapi Skills - Setup Guide

**Source:** [strapi/skills](https://www.skills.sh/strapi/skills) via skills.sh - 1.2K combined installs across 5 indexed listings; first seen Dec 26, 2026 (morning sweep)
**GitHub:** 12 stars, MIT license, `main` branch, last pushed 2026-12-23, skills under `skills/cms/` and `skills/in-progress/` each with a SKILL.md plus references and templates, 132 files.
**Category:** Strapi CMS development (documentation lookup, version upgrades, MCP capability registration, product planning, custom field plugin scaffolding)
**Quality Tier:** 🟡 Yellow. 5 of 5 sampled skills, 3 scanners each: 10 Pass, 5 Warn, 0 Fail.

Strapi publishes a small set of agent skills that encode Strapi 5 conventions for AI coding assistants (Cursor, Claude Code, Codex and more). Each skill is a `SKILL.md` instruction file an agent loads for a specific task, from querying the official docs to scaffolding a custom field plugin.

The five indexed listings cover the docs MCP, version upgrades, MCP capability registration, product planning and custom field scaffolding. Notably, the version-upgrade skill refuses to upgrade before reviewing breaking changes, and the docs skill keeps agents grounded in current documentation instead of training data.

## Installation

Install every skill interactively, list what is available, or add one by name:

```bash
npx skills add strapi/skills
npx skills add strapi/skills --list
npx skills add strapi/skills --skill strapi-docs-mcp
```

Project-scoped install (committed and shared with the team) is the recommended setup for a Strapi app; add `-g` for a global install and `-a cursor -y` to target a specific agent:

```bash
npx skills add strapi/skills --skill strapi-docs-mcp -a cursor -y
```

For best results, also connect the Strapi MCP servers: the read-only docs server (https://strapi-docs.mcp.kapa.ai) and the read/write instance server (enable `mcp: { enabled: true }` in `config/server.ts`, Strapi 5.47.0+).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| strapi-docs-mcp | 412 | Query official Strapi docs through the strapi-docs MCP server for API syntax, configuration, features, plugins, upgrades and CLI. |
| strapi-version-upgrade | 278 | Upgrade a Strapi app to a new version: review breaking changes first, then run the official @strapi/upgrade tool. |
| strapi-mcp-capabilities | 250 | Register custom MCP tools, prompts and resources in a Strapi 5 plugin via the strapi.ai.mcp service. |
| strapi-product-builder | 210 | Run a business-value-first planning interview that turns a fuzzy idea into a build-ready spec before any code. |
| strapi-custom-field | 40 | Scaffold a Strapi v5 custom field plugin from bundled templates with no CLI or network required. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Strapi agents that answer from model memory drift from the current API, so the docs skill routes every Strapi question through the official docs MCP server and falls back to llms.txt and per-page Markdown when the server is absent. That keeps upgrades and configuration grounded in what Strapi ships today.

The upgrade skill encodes the failure mode that matters most: a major jump run blind. It forces a breaking-changes review first and uses the official @strapi/upgrade tool rather than hand edits, then gates destructive steps on the user's confirmation. The custom-field and MCP-capabilities skills package the repetitive plugin scaffolding and registration patterns, so a Hermes agent produces Strapi-shaped code instead of a generic approximation.

## Usage

| You say | What happens |
|---|---|
| "Answer a question about Strapi config" | Loads strapi-docs-mcp and queries the official docs instead of training data. |
| "Upgrade my Strapi app to the latest" | Loads strapi-version-upgrade, reviews breaking changes first, then runs the official upgrade tool. |
| "Scaffold a custom field plugin" | Loads strapi-custom-field and generates the plugin from bundled templates. |
| "Add a custom MCP tool to my plugin" | Loads strapi-mcp-capabilities and registers the tool via strapi.ai.mcp. |
| "Help me think through what to build" | Loads strapi-product-builder and runs a planning interview into a build-ready spec. |
| "Set this up for my whole team" | Installs project-scoped and commits the skill so the team shares it. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/strapi/skills/main/skills/cms/strapi-docs-mcp/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/strapi/skills/main/skills/cms/strapi-mcp-capabilities/SKILL.md | head -8
```

After installing, run `npx skills list` to confirm the skill is present, then restart or reload the agent so it picks it up.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| strapi-docs-mcp | Pass | Pass | Warn |
| strapi-version-upgrade | Pass | Pass | Warn |
| strapi-mcp-capabilities | Pass | Pass | Warn |
| strapi-product-builder | Pass | Pass | Warn |
| strapi-custom-field | Pass | Pass | Warn |

The sample covers all 5 indexed listings with 10 Pass, 5 Warn and 0 Fail across the three scanners. Gen Agent Trust Hub and Socket pass every skill, while Snyk warns on all five.

## Limitations

- Snapshot data, verified 2026-12-26: 1,190 combined installs across 5 indexed listings; 12 GitHub stars; MIT; last pushed 2026-12-23. Counts drift over time.
- strapi-product-builder is indexed from the skills/in-progress/ folder and is flagged as work in progress in the repo.
- The read/write instance MCP server needs Strapi 5.47.0+; the docs MCP is read-only.
- Snyk marks every sampled skill Warn, so re-check the Snyk page before production use.
- The version-upgrade skill stops and waits for confirmation before a major upgrade or any manual code edit.

## Related

- [Directus Agent Skills - Official CMS Agent Setup](/hermes/skills/catalog/directus-agent-skills-setup)
- [Payload CMS Skills - Schema and Migration Setup](/hermes/skills/catalog/payloadcms-skills-setup)
- [Contentstack Agent Skills - Headless CMS Setup](/hermes/skills/catalog/contentstack-contentstack-agent-skills-setup)
- [Sanity Agent Toolkit - Headless CMS Operations](/hermes/skills/catalog/sanity-agent-toolkit-setup)
[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install strapi-docs-mcp for every Strapi project so answers come from current docs, not model memory.
- Pair the skills with a Strapi MCP server so the agent can act on a live instance, not just answer questions.
- Prefer project-scoped install and commit it, so the whole team shares the same Strapi guidance.
- Never skip the breaking-changes review on a version upgrade, even for patch jumps.
- Use npx skills add strapi/skills --list to preview what is available before installing.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
