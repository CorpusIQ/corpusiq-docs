---
title: "DesignTaste Skill - Real Inspiration for Agents Setup"
description: "ethanplusai/designtaste: 0.1K combined installs across 1 listing; a design skill with an inspiration gallery and zero-auth MCP server for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ethanplusai-designtaste-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "design", "ui", "mcp", "inspiration"]
---

# DesignTaste - Setup Guide

**Source:** [ethanplusai/designtaste](https://www.skills.sh/ethanplusai/designtaste) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 402 stars, MIT license, `main` branch, last pushed 2026-12-17, a design-taste skill under skills/ plus a gallery app, MCP server and evaluation suite, 1,204 files.
**Category:** Design inspiration and UI craft (reference galleries, moodboards, brand standards and an MCP server)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

ethanplusai/designtaste is two things: a design-taste agent skill that makes Claude Code, Codex, Cursor and other agents design from real websites rather than their own defaults, and the inspiration library it draws from, a curated gallery of 274+ hand-picked sites with a members-only MCP server. The skill starts from reference sites, measures type, spacing and color, then recreates the strongest techniques with the product's own content.

The MCP also works without the skill, exposing tools to search sites, fonts and palettes and to share moodboards by short ID. The gallery itself is free to browse with no account at designtaste.wtf.

## Installation

Install the skill and server together with the skills CLI:

```bash
npx skills add ethanplusai/designtaste
```

In Claude Code:

```bash
/plugin marketplace add ethanplusai/designtaste
/plugin install design-taste@designtaste
```

For Codex and other agents, connect the MCP as well:

```bash
codex mcp add designtaste --url https://designtaste.wtf/api/mcp/ --bearer-token-env-var DESIGNTASTE_MCP_TOKEN
```

Set your MCP token (DESIGNTASTE_MCP_TOKEN) before launching the client. The style extraction script needs Node and Playwright.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| design-taste | 144 | Drive UI and CSS edits with visual polish, studying real sites through the DesignTaste MCP and writing a BRAND.md brand standard. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Agents design from memory, which is an average of every site they have seen, so AI-made pages all converge on the same font, gradient and centered hero. design-taste breaks that by making the agent start from real, hand-picked references and extract measurable techniques before building with the product's own content. For builders shipping interfaces, it closes the loop between "make it modern" and an actual visual direction, and the BRAND.md output keeps future sessions consistent. The MCP is read-only and needs no account for browsing, so it is cheap to adopt as a reference layer even before the full skill is wired in.

## Usage

| You say | What happens |
|---|---|
| "Redesign my homepage, find the inspiration yourself" | Loads design-taste and builds from real reference sites it chooses. |
| "Make it look like linear.app" | Studies the referenced site and recreates its techniques with your content. |
| "Show me three ways to improve this checkout" | Runs the redesign reference and compares three working previews with the original. |
| "Use my DesignTaste list dt_k8x4m2p9" | Pulls the shared moodboard and uses its sites as visual direction. |
| "Find a teal palette and give me the CSS" | Calls search_palettes then get_palette for swatches, contrast and CSS variables. |
| "Write my brand standard" | Records the brand system and product imagery in BRAND.md and a /brand page. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ethanplusai/designtaste/main/skills/design-taste/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| design-taste | Pass | Pass | Warn |

The single sampled listing carries 2 Pass and 1 Warn across the three scanners, with no Fail cells. The Warn sits on the Snyk scanner.

## Limitations

- Snapshot data, verified 2026-12-28: 144 combined installs across 1 indexed listing; 402 GitHub stars; MIT; last pushed 2026-12-17. Counts drift over time.
- The MCP needs a free DesignTaste token (DESIGNTASTE_MCP_TOKEN) and a GitHub sign-in; tokens expire after 90 days.
- Rate limits apply: 60 messages per UTC minute and 1,000 per UTC day, including each batch member.
- The skill borrows design systems, not content, and never copies a site's logo, copy, photos or unlicensed fonts.
- The MCP is read-only for catalogs and shared lists, and clients that only support interactive OAuth cannot connect yet.

## Related

- [Ibelick Skills - UI Design and Taste Setup Guide](/hermes/skills/catalog/ibelick-skills-setup)
- [Design Taste Skill - Anti-Slop Frontend Design](/hermes/skills/catalog/h3nryprod01-design-taste-setup)
- [UXKIN Skills - Real UI References for AI Agents](/hermes/skills/catalog/uxkin-agent-setup)
- [Claude Code UI UX Skill - AI Design Intelligence Setup](/hermes/skills/catalog/nicohodt-claude-code-ui-ux-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Set DESIGNTASTE_MCP_TOKEN before launching the client, and keep it out of chat, URLs and source control.
- Approve a direction in chat before the agent changes the project, and keep the original when you prefer it.
- Browse the gallery at designtaste.wtf yourself so you and the agent look at the same references.
- Share a moodboard by short ID (dt_...) so a team or a later session starts from the same references.
- Ask for the first-screen check; the skill hides the marketing copy and inspects desktop and phone renders.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
