---
title: "Miro AI - Official Miro Board Skills Setup"
description: "miroapp/miro-ai: 2.2K combined installs across 14 listings; official Miro AI tools to create diagrams, review code and extract specs from boards."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/miroapp-miro-ai-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "miro", "whiteboarding", "diagrams"]
---

# Miro AI - Setup Guide

**Source:** [miroapp/miro-ai](https://www.skills.sh/miroapp/miro-ai) via skills.sh - 2.2K combined installs across 14 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 180 stars, MIT license, `main` branch, last pushed 2026-12-15, three SKILL.md files under `skills/` plus per-tool plugins for Claude Code, Codex, Cursor, Grok and Gemini CLI, 169 files.
**Category:** Whiteboarding and visual collaboration (Miro boards, diagrams, visual code review, spec extraction)
**Quality Tier:** 🟡 Yellow. 14 of 14 sampled skills, 3 scanners each: 35 Pass, 7 Warn, 0 Fail.

Miro's official miro-ai repository connects AI coding assistants to Miro boards through an MCP server, plugin bundles and portable agent skills. The indexed listings include three standalone skills (miro-code-review, miro-code-spec, miro-code-explain-on-board) plus board content capabilities (diagram, doc, table, format, browse) that the Miro MCP server backs directly.

The README is explicit that board content creation (diagrams, documents, tables, stickies, standalone formats) needs no skill file: ask for it directly and the MCP server's own tools cover it. Several indexed listings carry install counts but have no standalone SKILL.md in the current tree, which is expected given that design.

## Installation

Install portable agent skills with the skills CLI:

```bash
npx skills add miroapp/miro-ai
npx skills add miroapp/miro-ai --list
npx skills add miroapp/miro-ai --skill=miro-code-review
```

For Claude Code the plugin bundles all skills and the MCP server:

```text
/plugin marketplace add miroapp/miro-ai
/plugin install miro@miro-ai
```

Gemini CLI installs the repository as an extension from the GitHub URL. Other MCP clients add `https://mcp.miro.com/` to their MCP config. Avoid running a plugin and a manual MCP entry at once: each creates its own OAuth session and duplicate tools.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| miro-code-review | 284 | Visual code review on a Miro board from a PR/MR, local uncommitted changes or a branch comparison, with a file-changes table, summary/architecture/security docs and architecture diagrams. |
| miro-diagram | 248 | Create flowcharts, sequence diagrams, ERDs and other diagrams on a board from code or descriptions (backed by the Miro MCP server). |
| documentation-structure | 245 | Documentation architecture for the repository: separation of concerns, vendor documentation standards, cross-references and validation for README, CONTRIBUTING and docs files. |
| miro-mcp | 236 | The Miro MCP server connection that gives AI agents OAuth access to Miro boards (config, not a standalone skill file). |
| miro-code-spec | 219 | Extract a Miro board's specs (documents, diagrams, prototypes, tables, frames, images) to local .miro/specs/ files for AI-assisted planning and implementation. |
| miro-browse | 209 | Read board content to inform AI workflows, backed by the Miro MCP server's browse tools. |
| miro-code-explain-on-board | 179 | Explain or visualize a codebase on a Miro board as a minimal, notation-correct set of architecture, structure and behavior diagrams plus a companion document. |
| miro-doc | 157 | Create documents on a board (backed by the Miro MCP server). |
| miro-table | 148 | Create tables and sync tasks between AI conversations and Miro boards (backed by the Miro MCP server). |
| skills-development | 143 | Authoring and revising plugin SKILL.md files, keeping skills as compact shortcuts to MCP tool groups. |
| miro-platform | 82 | Platform overview listing; no standalone SKILL.md in the current tree. |
| miro-spec-guide | 49 | Spec extraction guidance listing; no standalone SKILL.md in the current tree. |
| miro-format | 8 | Standalone board formats such as stickies (backed by the Miro MCP server). |
| code-review | 2 | Low-install code-review listing; no standalone SKILL.md in the current tree. |

No indexed listings fall below the threshold; all 14 appear above.

## Why This Matters for Hermes Agents

Miro boards are where teams hold architecture, product specs and visual context, but most coding agents are blind to them. This repository is the bridge: an agent can read a board, turn a PR into a visual review, or explain a codebase as diagrams without a human redrawing anything.

For Hermes agents the practical wins are two-sided. Reading direction: pull a board's specs to local .miro/specs/ files so planning and implementation start from real artifacts. Writing direction: push a code review or architecture summary back onto the board so the team sees it in the tool they already use.

The MCP-first design means board content (diagrams, documents, tables, stickies) does not need a skill file at all: the MCP server's tools load authoring guidance on demand. Keep that in mind when browsing the listing, since several entries are capabilities rather than standalone skills.

## Usage

| You say | What happens |
|---|---|
| "What's on my Miro board ..." | Loads the Miro MCP connection and reads the board for the agent. |
| "Review PR 123 on a board" | Loads miro-code-review and produces a file-changes table, docs and diagrams linked back to the PR. |
| "Explain this codebase visually" | Loads miro-code-explain-on-board and renders architecture, structure and behavior diagrams. |
| "Pull the design docs from this board" | Loads miro-code-spec and extracts specs to .miro/specs/ files. |
| "Create a flowchart of the login flow" | Draws the diagram directly through the MCP server's tools, no skill needed. |
| "Track tasks in a Miro table" | Creates a table and syncs tasks between the conversation and the board. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/miroapp/miro-ai/main/skills/miro-code-review/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/miroapp/miro-ai/main/skills/miro-code-spec/SKILL.md | head -8
```

After connecting, authenticate via the Miro OAuth browser window and confirm the board loads. If you added a manual MCP entry, remove it once a plugin is active to avoid duplicate servers.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| miro-code-review | Warn | Pass | Warn |
| miro-diagram | Pass | Pass | Pass |
| documentation-structure | Pass | Pass | Pass |
| miro-mcp | Pass | Pass | Warn |
| miro-code-spec | Pass | Pass | Warn |
| miro-browse | Pass | Pass | Warn |
| miro-code-explain-on-board | Pass | Pass | Pass |
| miro-doc | Pass | Pass | Pass |
| miro-table | Pass | Pass | Pass |
| skills-development | Pass | Pass | Pass |
| miro-platform | Pass | Pass | Warn |
| miro-spec-guide | Pass | Pass | Warn |
| miro-format | Pass | Pass | Pass |
| code-review | Pass | Pass | Pass |

The sample covers 14 of 14 indexed listings, with 35 Pass, 7 Warn and 0 Fail. The seven Warn cells land on miro-code-review (Gen Agent Trust Hub and Snyk) and on Snyk for miro-mcp, miro-code-spec, miro-browse, miro-platform and miro-spec-guide. No Fail cells; the MCP server uses OAuth 2.1 and permission-based access via your Miro account.

## Limitations

- Snapshot data, verified 2027-01-01: 2,209 combined installs across 14 indexed listings; 180 GitHub stars; MIT; last pushed 2026-12-15. Counts drift over time.
- Only three listings have a standalone SKILL.md in the tree (miro-code-review, miro-code-spec, miro-code-explain-on-board); diagram, doc, table, format and browse are MCP-server-backed, and miro-platform, miro-spec-guide and code-review carry install counts with no tree counterpart.
- Requires a Miro account and OAuth; Enterprise plans need an admin to enable the MCP server.
- Each install method (plugin, extension, manual MCP) creates its own OAuth session; running more than one causes duplicate tools and auth confusion.

## Related

- [Build MCP Server - Anthropic Official Setup Guide](/hermes/skills/catalog/build-mcp-server-setup)
- [tldraw Skills - Infinite Canvas SDK Setup](/hermes/skills/catalog/tldraw-skills-setup)
- [Interface Design Skill - Non-Templated Product UI Setup](/hermes/skills/catalog/interface-design-skill-setup)
- [UX UI Agent Skills - Design Gates for Coding Agents](/hermes/skills/catalog/ux-ui-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install a single plugin (or extension) and remove any manual MCP entry to avoid duplicate servers.
- Board content (diagrams, docs, tables, stickies) needs no skill: ask directly and the MCP server covers it.
- Ask for the result, not the skill name; the three real skills auto-activate when you include a board or PR reference.
- Pull specs to .miro/specs/ before planning so implementation starts from real board artifacts.
- Re-check the skills.sh security pages before production use; the Warn cells are concentrated on Snyk.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
