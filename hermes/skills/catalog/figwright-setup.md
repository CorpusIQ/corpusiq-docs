---
title: "Figwright - Two-Way Figma MCP Server Setup"
description: "awdr74100/figwright: 3.9K combined installs across 4 indexed listings. Two-way Figma MCP server with design-to-code and code-to-design skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/figwright-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "figma", "mcp", "design to code"]
---

# Figwright - Setup Guide

**Source:** [awdr74100/figwright](https://skills.sh/awdr74100/figwright) via skills.sh - 3.9K combined installs across 4 indexed listings

**GitHub:** [awdr74100/figwright](https://github.com/awdr74100/figwright), 1,621 stars, MIT license, branch main, last pushed 2026-12-02, not archived. Two workflow skills live in skills/, and two upgrade-audit skills live in .claude/skills/.

**Category:** Design to code - a free, two-way Figma MCP server with framework-aware codegen and canvas write-back

**Quality Tier:** 🟡 Yellow - two of the four sampled skills (figma-codegen, mcp-sdk-audit) carry a Snyk Warn; figma-build and figma-typings-audit pass all three scanners. MIT license, 1,621 GitHub stars.

awdr74100/figwright is a free, two-way Figma MCP server. It turns a Figma design into framework-aware code, and it pushes code back onto the canvas, so an agent both implements designs and builds them. It works with Claude Code, Cursor, Codex, and any MCP client, and it runs entirely on your machine: the server relays each tool call to a Figma plugin over a local WebSocket, and your designs are never sent anywhere.

The suite ships four skills across two homes. figma-codegen and figma-build are the user-facing workflows, and mcp-sdk-audit and figma-typings-audit guard the two dependency upgrade paths. The two workflow skills live in skills/, and the two audit skills live in .claude/skills/. All four are model-invoked: an agent loads one automatically when the task matches its description.

## Installation

```bash
npx skills add awdr74100/figwright/skills
```

Install a single skill instead:

```bash
npx skills add https://github.com/awdr74100/figwright/tree/main/skills/figma-codegen
```

The skills need the @figwright/mcp server connected. On their own they have no tools to drive. The server runs via npx as its own process (Node.js 20.19+ or 22.12+), and the Figma plugin pairs with the free tier rather than a paid Dev Mode seat.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| figma-codegen | 1,953 | Turning a Figma selection into framework-aware code on your stack |
| figma-build | 1,897 | Building a Figma design from code or a description |
| mcp-sdk-audit | 19 | Upgrading the MCP TypeScript SDK and proving the wire contract survived |
| figma-typings-audit | 19 | Upgrading @figma/plugin-typings and absorbing what the new version exposes |

All 4 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

This is a rare bidirectional bridge rather than a read-only inspector. figma-codegen is provider-first: it reads the project's real stack and reuses existing components and design tokens instead of emitting generic markup, while figma-build authors directly onto the canvas and reuses the connected file's components, variables, and styles. The two audit skills are the interesting engineering pattern here: each turns a dependency bump into a diff the agent can verify against the live wire or the shipped type surface, which is a template for keeping an MCP server honest as its SDK and typings move. Because the server exposes 147 MCP tools that the skills orchestrate, the skill surface stays small while the tool surface stays rich, and the cost of loading a skill is just its name and description until it matches.

## Usage

| You say | What happens |
|---|---|
| "Code this Figma selection as a React component" | figma-codegen reads the selection and emits code matching the project's framework and styling |
| "Build a pricing section in Figma from this spec" | figma-build authors the design, reusing the file's existing components and styles |
| "What does a new MCP SDK version change for the server?" | mcp-sdk-audit diffs what a real client observes before and after the bump |
| "Upgrade @figma/plugin-typings" | figma-typings-audit diffs the .d.ts and maps changes onto handlers, schemas, and the registry |

## Verification

After install, confirm the skills registered:

```bash
npx skills list
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/awdr74100/figwright/main/skills/figma-codegen/SKILL.md
```

## Security

skills.sh verdicts for all 4 indexed skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| figma-codegen | Pass | Pass | Warn |
| figma-build | Pass | Pass | Pass |
| mcp-sdk-audit | Pass | Pass | Warn |
| figma-typings-audit | Pass | Pass | Pass |

All 4 skills return Pass from Gen Agent Trust Hub and Socket. figma-codegen and mcp-sdk-audit carry a Snyk Warn; the other two pass all three scanners. Figwright runs locally: the client launches the server over stdio, the server relays to the plugin over a WebSocket on 127.0.0.1:3055, and nothing is sent elsewhere. Its write tools still change your Figma file, so treat agent actions as needing review.

## Limitations

- Snapshot data, verified 2026-12-02: 3,888 combined installs across 4 indexed listings; 1,621 GitHub stars; MIT license; last pushed 2026-12-02. Counts drift over time.
- Single-suite scope: four skills total, and the two audit skills (mcp-sdk-audit, figma-typings-audit) sit at 19 installs each, far below the two workflow skills.
- The skills assume the @figwright/mcp server and the Figma plugin are already connected; on their own they have no tools to call.
- The plugin is not on the Figma Community marketplace yet and installs from the latest GitHub release.
- Install counts are skills.sh metrics and drift over time.

## Related

- [Platform Design Skills - HIG & Material Setup](/hermes/skills/catalog/platform-design-skills-setup)
- [Skybridge - MCP Apps Framework Setup](/hermes/skills/catalog/alpic-skybridge-setup)
- [Skills Catalog](/hermes/skills/catalog)
- [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Skills load by description match, so phrase the problem and the right skill loads without naming it.
- To invoke a skill deliberately, name it: "use the figma-codegen skill."
- Run ping through your agent to confirm the server-to-plugin link is live before authoring.
- Your MCP client lists all 147 tools at connect time; that is the authoritative, up-to-date catalog.
- Keep the server and plugin in sync: the plugin Debug tab shows both versions side by side.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
