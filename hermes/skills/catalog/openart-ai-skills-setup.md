---
title: "OpenArt AI Skills - Video and Image Generation Setup"
description: "openart-ai/skills: 3.2K combined installs across 11 listings; AI image and video ads, presenter videos and brand commercials via OpenArt MCP."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/openart-ai-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "video generation", "image generation", "advertising", "mcp"]
---

# OpenArt AI Skills - Setup Guide

**Source:** [openart-ai/skills](https://www.skills.sh/openart-ai/skills) via skills.sh - 3.2K combined installs across 11 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 16 stars, MIT license, `main` branch, last pushed 2026-12-09, skills at `skills/<name>/SKILL.md` with per-skill references and guides (197 files).
**Category:** AI video and image generation
**Quality Tier:** 🟠 Orange. 11 of 11 sampled skills, 3 scanners each: 22 Pass, 2 Warn, 9 Fail.

OpenArt's plugin and skills connect the OpenArt MCP server so an agent can create, edit and animate images and videos, compare model costs and find earlier work. The bundled skills plan and produce specific creative formats, currently focused on video ads and presenter videos, with one image-generation option.

The eleven indexed listings map to distinct formats: UGC and PGC ads, talking-head and brand commercial (tvc) videos, performance ads, hook variants, ad variations and remakes, product listing videos, non-advertising shot plans, and aspect-ratio resizing. Each skill plans the script and shots with you, quotes the credits, and generates with Seedance through OpenArt after you approve.

## Installation

The skills generate through the OpenArt MCP server, so every path below includes connecting it. For Claude Code, add the plugin marketplace and install:

```text
/plugin marketplace add OpenArt-AI/skills
/plugin install openart@openart
```

Then run `/mcp` and sign in to OpenArt. For other agents, add the remote MCP server `https://mcp.openart.ai/mcp` to your MCP settings, then install the skills:

```bash
npx skills add OpenArt-AI/skills
```

Add `--skill ugc` to install a single skill. On ChatGPT or Codex, use the OpenArt ChatGPT Plugin instead, which bundles these skills with a ready connection. On the Claude Free plan, add `https://mcp.openart.ai/mcp` as a custom connector to generate without the skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| tvc | 314 | Create and adapt brand commercials and launch films via OpenArt MCP. |
| talking-head | 314 | Build talking-head videos where one person addresses the camera. |
| hook-variants | 313 | Generate performance ads with several alternative opening hooks. |
| performance-ads | 311 | Create paid social feed ads with hooks and controlled variants. |
| ad-variation | 311 | Remake, edit and vary presenter-led ads (openings, B-roll, captions, sound). |
| product-listing-video | 310 | Produce Amazon-style product-detail gallery videos. |
| pgc | 310 | Generate professional presenter-led PGC footage with Seedance. |
| ugc | 308 | Create phone-native UGC ads in a peer recommendation style. |
| ad-remake | 308 | Remake an existing ad with the ad-variation workflow. |
| shot-plan | 189 | Plan and generate non-advertising video like short films and explainers. |
| video-resize | 184 | Change an existing video's aspect ratio for TikTok or YouTube. |

No indexed listings fall below the threshold; all 11 appear above.

## Why This Matters for Hermes Agents

Creative video work is usually a hand-off to external tools, which breaks the agent loop. OpenArt keeps script, shot planning, generation and review in one conversation, with the agent quoting credits before spending them and generating only after approval. The format-specific skills are a clean design: one skill per creative format, so routing is explicit instead of one monolithic "make me a video" prompt. For a builder, the repository is also a useful reference for packaging a multi-skill plugin with a marketplace manifest and a MCP server config in one repo. The privacy posture matters too: generation goes through OpenArt's hosted MCP server, so terms and data handling sit with OpenArt.

## Usage

| You say | What happens |
|---|---|
| "/ugc A young commuter shows how this travel mug keeps her coffee hot. Vertical, for TikTok." | Plans a UGC script and shots, then generates through OpenArt after approval. |
| "Make a brand commercial for our product launch" | Uses tvc to plan and generate a brand film. |
| "Turn this landscape ad into 9:16 for Reels" | Uses video-resize to change the aspect ratio. |
| "Remake this ad with a different opening" | Uses hook-variants or ad-variation to swap the opening hook. |
| "Make an Amazon listing video for this SKU" | Uses product-listing-video for a product-detail gallery video. |
| "Create a short film from this idea" | Uses shot-plan to develop the story, script and shot plan. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/OpenArt-AI/skills/main/skills/ugc/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/OpenArt-AI/skills/main/skills/tvc/SKILL.md | head -12
```

After installing, confirm the OpenArt connector is signed in and run a small generation request to verify the MCP server is reachable.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| tvc | Pass | Pass | Fail |
| talking-head | Pass | Pass | Fail |
| hook-variants | Pass | Pass | Fail |
| performance-ads | Pass | Pass | Fail |
| ad-variation | Pass | Pass | Fail |
| product-listing-video | Pass | Pass | Fail |
| pgc | Pass | Pass | Fail |
| ugc | Pass | Pass | Fail |
| ad-remake | Pass | Pass | Warn |
| shot-plan | Pass | Pass | Fail |
| video-resize | Pass | Pass | Warn |

The sample covers 11 of 11 indexed listings. All eleven carry Pass on the Gen Agent Trust Hub and Socket; nine carry a Snyk Fail (tvc, talking-head, hook-variants, performance-ads, ad-variation, product-listing-video, pgc, ugc, shot-plan) and two carry a Snyk Warn (ad-remake, video-resize).

## Limitations

- Snapshot data, verified 2026-12-20: 3,172 combined installs across 11 indexed listings; 16 GitHub stars; MIT license; last pushed 2026-12-09. Counts drift over time.
- The skills need the OpenArt MCP server connection, and the Claude plugin needs a paid Claude plan; the Free plan only allows the custom connector without the skills.
- Video skills generate through Seedance; there is no local post-production pipeline.
- The `skills/` directory is a copy synced from OpenArt's internal source repository; skills are changed there, not here, or CI fails the sync check.
- Generation goes through OpenArt's hosted services, so data handling is governed by OpenArt's terms and privacy policy.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [ChatCut Agent Plugin - AI Video Editor for Agents Setup](/hermes/skills/catalog/chatcut-inc-agent-plugin-setup)
- [Clueso Skills - Product Video Workflows Setup](/hermes/skills/catalog/clueso-ai-skills-setup)
- [Notion Plugin - Official Claude Code Integration Setup](/hermes/skills/catalog/notion-plugin-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the plugin that matches your stack; you do not need all of them.
- Add `--skill ugc` to `npx skills add` to install a single skill.
- On ChatGPT or Codex, use the OpenArt ChatGPT Plugin instead, which bundles the skills and connection.
- Each skill plans the script and shots and quotes credits before generating, so approve before spending.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
