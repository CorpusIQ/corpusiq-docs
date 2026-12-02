---
title: "Notion Plugin - Official Claude Code Integration Setup"
description: "makenotion/claude-code-notion-plugin: 2.1K combined installs. Official Notion plugin bundling Notion skills, the MCP server, and slash commands."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/notion-plugin-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "notion", "mcp", "claude code"]
---

# Notion Plugin - Setup Guide

**Source:** [makenotion/claude-code-notion-plugin](https://www.skills.sh/makenotion/claude-code-notion-plugin) via skills.sh - 2.1K combined installs across 12 indexed listings, verified 2026-12-02

**GitHub:** [makenotion/claude-code-notion-plugin](https://github.com/makenotion/claude-code-notion-plugin), 516 stars, no license file in the repo, branch main, last pushed 2026-12-01, not archived. 13 Notion skills live under skills/notion/<name>/SKILL.md alongside a .claude-plugin marketplace manifest, a .mcp.json config, and a commands/ directory of slash commands.

**Category:** Notion workspace automation - skills, MCP server, and slash commands for Claude Code

**Quality Tier:** 🟡 Yellow - 10 of 12 skills sampled: 23 Pass, 7 Warn, 0 Fail verdicts across the three scanners.

makenotion/claude-code-notion-plugin is the official Claude Code plugin from Notion. It bundles 13 skills from the Notion Cookbook, the hosted Notion MCP server, and a curated set of slash commands into a one-click install. The skills teach Claude Code how to work inside a Notion workspace: designing databases, preparing meetings, researching and writing cited docs, turning specs into tasks, capturing knowledge, and building wikis, handbooks, and project homes.

Each skill ships its references, examples, evaluation scenarios, and display metadata, so the skills are exercised against expected outcomes rather than shipped as bare instructions. The MCP server connects to Notion's hosted endpoint at https://mcp.notion.com/mcp with OAuth, giving Claude tools to search, read, create, and update pages and databases. The install index lists 12 skills; the table below shows the 8 with the most installs.

## Installation

The README documents a Claude Code plugin install. Add the plugin's marketplace, install the plugin, then restart Claude Code so the MCP server starts correctly:

```bash
/plugin marketplace add makenotion/claude-code-notion-plugin
```

```bash
/plugin install notion-workspace-plugin@notion-plugin-marketplace
```

For a skills-only install outside Claude Code, the skills.sh listing maps to the npx skills form:

```bash
npx skills add makenotion/claude-code-notion-plugin
```

The Notion MCP server supports OAuth and runs at the hosted endpoint https://mcp.notion.com/mcp.

## What It Provides

| Skill | Installs |
|---|---|
| notion-knowledge-capture | 630 |
| notion-research-documentation | 409 |
| notion-spec-to-implementation | 404 |
| notion-meeting-intelligence | 370 |
| notion-database-designer | 36 |
| notion-weekly-project-digest | 35 |
| notion-set-up-my-project | 32 |
| notion-build-my-engineering-wiki | 31 |

The remaining 4 indexed listings range from 28 to 30 installs.

## Why This Matters for Hermes Agents

This is Notion's official integration for Claude Code, which makes it a useful reference for how a vendor packages agent skills. Each skill carries references, examples, and evaluation scenarios, so the skills are exercised against expected outcomes rather than shipped as bare instructions. The plugin also demonstrates the composition pattern the catalog cares about: skills provide the judgment (what to build in Notion), an MCP server provides the mechanics (search, read, write), and slash commands cover the fast paths. Because the MCP server is hosted and OAuth-backed, agents reach Notion without managing local API tokens.

## Usage

| You say | What happens |
|---|---|
| "Turn this meeting into an action log" | The meeting skill prepares follow-ups and captures decisions to Notion |
| "Write up our competitor analysis with sources" | research-documentation searches and writes a cited report to the workspace |
| "Design a database to track customer requests" | database-designer lays out the schema in Notion |
| "Convert this spec into tasks" | spec-to-implementation parses the spec and creates tasks |
| "Create a page under our roadmap" | /Notion:create-page creates the page under the named parent |
| "Summarize what shipped this week" | weekly-project-digest compiles progress, blockers, and next steps |

## Verification

After installing, confirm the skills registered:

```bash
npx skills list
```

Review a SKILL.md before relying on it:

```bash
curl -sL https://raw.githubusercontent.com/makenotion/claude-code-notion-plugin/main/skills/notion/knowledge-capture/SKILL.md
```

The rest of the skills live under skills/notion/<name>/SKILL.md in the same tree.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| notion-knowledge-capture | Pass | Pass | Pass |
| notion-research-documentation | Pass | Pass | Warn |
| notion-spec-to-implementation | Pass | Pass | Warn |
| notion-meeting-intelligence | Pass | Pass | Warn |
| notion-database-designer | Pass | Pass | Warn |
| notion-weekly-project-digest | Pass | Pass | Warn |
| notion-set-up-my-project | Pass | Pass | Pass |
| notion-build-my-engineering-wiki | Pass | Pass | Warn |
| notion-setup | Pass | Pass | Pass |
| notion-create-my-team-handbook | Pass | Pass | Warn |

10 of 12 skills were sampled. Every sampled skill passes the Gen Agent Trust Hub and Socket scanners. Snyk warns on 7 of the 10 (research-documentation, spec-to-implementation, meeting-intelligence, database-designer, weekly-project-digest, build-my-engineering-wiki, and create-my-team-handbook) and passes the other 3. The remaining 2 skills have no published verdicts.

## Limitations

- Snapshot data, verified 2026-12-02: 2,064 combined installs across 12 indexed listings; 516 GitHub stars; no license file in the repo; last pushed 2026-12-01. Counts drift over time.
- The skills are Notion-specific and provide value only where Notion is the system of record.
- The README lists 13 skills, but the install index carries 12 listings; the indexed notion-meeting-intelligence maps to the in-tree meeting-prep skill, and plan-and-track-work is in the tree but not in the index.
- No license file is present in the repository, so reuse terms are unstated.
- Installation runs through Claude Code's plugin marketplace and the hosted MCP server, not a standalone manager, so it depends on Claude Code and on Notion's hosted endpoint.

## Related

- [MCP Ext Apps - Interactive UI Skills Setup](/hermes/skills/catalog/mcp-ext-apps-setup)
- [Production Grade Skills - Agent Engineering Setup](/hermes/skills/catalog/production-grade-skills-setup)
- [Skills Catalog](/hermes/skills/catalog)
- [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install once through the plugin marketplace so the skills and MCP server stay in sync with the repo.
- Ask for the outcome rather than a skill name; the skills load by matching what you want to do in Notion.
- Read a skill's evaluations/ directory to see the scenarios it was exercised against before trusting it.
- Use the slash commands for the common paths (search, create-page, create-task) and let the skills handle the judgment calls.
- Re-check the security verdicts on skills.sh before production use; the Snyk Warn cells are the only cautions in the sample.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
