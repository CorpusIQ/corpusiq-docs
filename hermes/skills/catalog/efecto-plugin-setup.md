---
title: "Efecto Plugin - AI Design Skills and MCP Tools"
description: "pablostanley/efecto-plugin: 2.3K combined installs across 3 indexed listings; AI design skills plus 68 MCP tools for the Efecto visual design canvas."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/efecto-plugin-setup/"
robots: "index,follow"
last_updated: "2026-12-09"
tags: ["hermes skill", "agent skill", "skill setup", "design", "mcp", "web design"]
---

# Efecto Plugin - Setup Guide

**Source:** [pablostanley/efecto-plugin](https://www.skills.sh/pablostanley/efecto-plugin) via skills.sh - 2.3K combined installs across 3 indexed listings; surfaced in the December 9, 2026 sweep

**GitHub:** [pablostanley/efecto-plugin](https://github.com/pablostanley/efecto-plugin), 25 stars, no LICENSE file, branch main, last pushed 2026-08-08, not archived. The repo ships plugin manifests for Claude Code and Cursor plus an MCP config; three skills live under efecto/skills/ and are mirrored at the repo root skills/, each a single SKILL.md.

**Category:** AI design skills and MCP tools for the Efecto visual design canvas, for Claude Code, Cursor, Windsurf, Copilot, Codex, and Gemini CLI.

**Quality Tier:** 🟡 Yellow. 9 Pass, 0 Warn, 0 Fail across 3 sampled skills.

Efecto is a real-time visual design tool where humans and AI agents design together. The plugin installs 3 design skills (knowledge) plus 68 MCP tools (actions), so an agent gains both design taste and programmatic control of the canvas. It works with Claude Code, Cursor, Windsurf, GitHub Copilot, Codex, Gemini CLI, and any MCP-compatible agent.

The 68 MCP tools create sessions, build artboards, add layouts with JSX plus Tailwind CSS, modify nodes, animate layers, export images, and manage themes. The three skills teach the agent how to design well, not just how to call tools: typography scales, platform-specific sizing, layout patterns, and visual hierarchy.

## Installation

One command installs the skills and MCP tools:

```bash
npx skills add pablostanley/efecto-plugin
```

Claude Code plugin:

```bash
claude plugin add efecto
```

MCP server for any client (Cursor, Windsurf, Copilot, Gemini, Codex):

```json
{
  "mcpServers": {
    "efecto": {
      "command": "npx",
      "args": ["-y", "@efectoapp/mcp"]
    }
  }
}
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| efecto-graphic-design | 891 | Teach the agent graphic design: pitch decks, posters, business cards, resumes, menus, infographics. |
| efecto-web-design | 751 | Teach the agent web design: landing pages, dashboards, marketing and pricing pages, app UIs. |
| efecto-social-media | 707 | Teach the agent social media design: Instagram carousels, YouTube thumbnails, TikTok covers, LinkedIn slides. |

All 3 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

The plugin separates taste from action. The MCP tools let an agent create artboards, add JSX plus Tailwind layouts, animate layers, and export images, while the three skills teach it typography scales, platform sizing, layout patterns, and hierarchy. The README states the point directly: without skills an agent can create artboards but does not know why a design works. The reattach pattern (open the design URL, watch every change live, iterate in natural language) is a clean human-in-the-loop design workflow. It is a good template for pairing a capabilities layer with a judgment layer.

## Usage

| You say | What happens |
|---|---|
| Design a landing page for my startup | efecto-web-design guides layout patterns and responsive design while the MCP tools push artboards. |
| Create an Instagram carousel | efecto-social-media applies platform sizing and scroll-stopping design. |
| Make a pitch deck for our Series A | efecto-graphic-design covers decks, posters, and document formats. |
| Animate this artboard | The MCP tools animate layers with a staggered entrance. |
| Export the final image | The MCP tools export the artboard to an image. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/pablostanley/efecto-plugin/main/skills/web-design/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/pablostanley/efecto-plugin/main/efecto/skills/graphic-design/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/pablostanley/efecto-plugin
```

Both SKILL.md paths and the skills.sh source page resolve (all three return 200).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-09) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| efecto-graphic-design | Pass | Pass | Pass |
| efecto-web-design | Pass | Pass | Pass |
| efecto-social-media | Pass | Pass | Pass |

All 3 sampled listings pass all three auditors. 3 of 3 listings sampled.

## Limitations

- Snapshot data, verified 2026-12-09: 2,349 combined installs across 3 indexed listings; 25 GitHub stars; no LICENSE file; last pushed 2026-08-08. Counts drift over time.
- The repository has no LICENSE file, so confirm usage terms before adopting.
- The skills.sh listing description says 46 MCP tools while the README says 68; the README is the current source, but the count has changed over time.
- Skills are duplicated at both the repo root skills/ and efecto/skills/, which can confuse which copy an agent is reading.

## Related

- [Resend Design Skills - Brand Identity Assets Setup](/hermes/skills/catalog/resend-design-skills-setup)
- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [Qiaomu Mondo Poster Design - Poster Generation Setup](/hermes/skills/catalog/joeseesun-qiaomu-mondo-poster-design-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with npx skills add pablostanley/efecto-plugin to get both the 3 skills and the MCP tools at once.
- Add the MCP server config to each client (Claude Code, Cursor, Windsurf, Copilot) that should drive the canvas.
- Reattach to an existing session URL instead of starting fresh when continuing a design.
- Let the skills guide typography and layout while the MCP tools push the actual artboard changes.
- Point the agent at the Efecto docs tools page for the full tool list before building a custom workflow.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
