---
title: "libukai Awesome Agent Skills - Config Skills Setup"
description: "libukai/awesome-agent-skills: 2.6K combined installs across 7 indexed listings; VS Code, Obsidian and MCP configuration skills from a curated guide."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/libukai-awesome-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-10"
tags: ["hermes skill", "agent skill", "skill setup", "vscode", "obsidian", "mcp"]
---

# libukai Awesome Agent Skills - Setup Guide

**Source:** [libukai/awesome-agent-skills](https://www.skills.sh/libukai/awesome-agent-skills) via skills.sh - 2.6K combined installs across 7 indexed listings; surfaced in the December 10, 2026 sweep

**GitHub:** [libukai/awesome-agent-skills](https://github.com/libukai/awesome-agent-skills), 5,244 stars, no LICENSE file, branch main, last pushed 2026-10-25, not archived. The repo is a curated skills guide; the seven indexed skills lived under skills/ and plugins/<name>/skills/ but have no directories in the current main tree.

**Category:** VS Code, Obsidian, and MCP configuration skills from a skills guide.

**Quality Tier:** 🟠 Community. mcp-config carries Fail on Gen Agent Trust Hub and Snyk, and obsidian-to-x carries Warn on Gen Agent Trust Hub; the repo also ships no LICENSE file.

libukai/awesome-agent-skills is a curated guide (Awesome list) of agent skill resources, tutorials, and practices, written in Chinese, English, and Japanese. Alongside the guide it indexes seven configuration-oriented skills on skills.sh: three VS Code extension configs (SFTP deployment, httpYac API testing, port monitoring), an Obsidian-to-X publishing skill, an MCP server config skill, and a skill-authoring pair (skill-creator-pro, plugin-integration-checker).

The seven listings are resolved from the skills.sh index rather than the current repo tree: the skill directories (skills/ and plugins/<name>/skills/) were removed from main, and the README is a guide with no per-skill install docs for its own listings.

## Installation

The README documents the generic skills CLI; for this repo the skills.sh installer form applies:

```bash
npx skills add libukai/awesome-agent-skills
npx skills add libukai/awesome-agent-skills --skill vscode-sftp-config
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| vscode-sftp-config | 557 | Sets up SFTP deployment of static websites to production servers, including converting Docker/Express projects. |
| vscode-httpyac-config | 513 | Configures VS Code with httpYac for API testing and automation, converting API docs into executable .http files. |
| vscode-port-monitor-config | 507 | Configures the VS Code Port Monitor extension for development server monitoring. |
| obsidian-to-x | 507 | Publishes content and articles from Obsidian to X (Twitter): posts and long-form X Articles via a real Chrome browser. |
| mcp-config | 505 | Configures MCP servers for Claude Code at user or project scope, with best practices to avoid context pollution. |

The remaining 2 indexed listings range from 11 to 29 installs.

## Why This Matters for Hermes Agents

The repo is a good read for builders: it collects the skill specification, install paths, design principles, and evaluation methods in three languages. The five configuration skills worth installing are concrete, each scoped to one tool: SFTP deployment, httpYac API testing, port monitoring, Obsidian publishing, and MCP setup. The skill-creator-pro and plugin-integration-checker pair forms a self-referential loop, where the guide teaches you to author skills and those two skills help you do it. The mcp-config best practice of scoping servers to avoid context pollution is a real operational lesson. The main caveat is structural: the indexed skills no longer live in the current tree, so the skills.sh index is the source of truth for installs. For a Hermes builder, treat the guide as the durable artifact and the skills as convenience wrappers around it.

## Usage

| You say | What happens |
|---|---|
| Set up SFTP deployment for this static site | vscode-sftp-config produces the SFTP config and nginx templates for pushing the site to production. |
| Convert this API spec into runnable requests | vscode-httpyac-config turns API documentation into executable .http files for testing. |
| Watch my dev servers for me | vscode-port-monitor-config configures the Port Monitor extension with fullstack, microservices, or Next.js presets. |
| Post this note to X | obsidian-to-x converts the Obsidian note and publishes it as a post or X Article through a real Chrome browser. |
| Configure MCP for Claude Code | mcp-config manages MCP servers at user or project scope to avoid context pollution. |

## Verification

```bash
npx skills list | grep -E 'vscode-|obsidian-to-x|mcp-config'
curl -sL https://raw.githubusercontent.com/libukai/awesome-agent-skills/fef729ae/skills/obsidian-to-x/SKILL.md | head -20
```

The skills resolve from the skills.sh index; the obsidian-to-x SKILL.md is retrievable at commit fef729ae (HTTP 200) but is not present in the current main tree.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-10) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| vscode-sftp-config | Pass | Pass | Warn |
| vscode-httpyac-config | Pass | Pass | Pass |
| vscode-port-monitor-config | Pass | Pass | Pass |
| obsidian-to-x | Warn | Pass | Pass |
| mcp-config | Fail | Pass | Fail |
| skill-creator-pro | Pass | Pass | Pass |
| plugin-integration-checker | Pass | Pass | Warn |

7 of 7 indexed listings sampled carry real verdicts.

## Limitations

- Snapshot data, verified 2026-12-10: 2,629 combined installs across 7 indexed listings; 5,244 GitHub stars; no LICENSE file; last pushed 2026-10-25. Counts drift over time.
- All seven indexed listings have no directories in the current main tree; the skills/ and plugins/<name>/skills/ directories were removed from the repo (last seen around commit fef729ae).
- The repo ships no top-level LICENSE file, though the README carries an Apache-2.0 badge.
- mcp-config carries Fail on Gen Agent Trust Hub and Snyk, and obsidian-to-x carries Warn on Gen Agent Trust Hub.
- The README is a guide and documents the generic skills CLI, not this repo's own listings; install via the skills.sh installer form.
- Skill descriptions come from the skills.sh listing pages, not from in-tree SKILL.md files.

## Related

- [Skill Agent - Omni Agent Skill Library Setup](/hermes/skills/catalog/skill-agent-setup)
- [dev-agent-skills - Git, GitHub and Skill Authoring Setup](/hermes/skills/catalog/fvadicamo-dev-agent-skills-setup)
- [Production Grade Skills - Agent Engineering Setup](/hermes/skills/catalog/production-grade-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install per skill with --skill <name> to avoid pulling config skills you do not use.
- Treat the repo as a reading list first: the guide content is the primary artifact, the skills are secondary.
- Re-check the security pages before using mcp-config, which carries Fail on two auditors.
- Pin a historical commit if you need the skill files that were removed from main.
- The guide's Install Skills section covers the generic npx skills and gh skill commands that work across all repos.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
