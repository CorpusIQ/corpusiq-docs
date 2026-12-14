---
title: "Krea AI Skills - Image and Video Generation Setup"
description: "Setup guide for krea-ai/skills: 1.9K combined installs across 10 indexed listings; Krea image, video and motion generation for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/krea-ai-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "image generation", "video generation", "krea"]
---

# Krea AI Skills - Image and Video Generation Setup

**Source:** [krea-ai/skills](https://www.skills.sh/krea-ai/skills) via skills.sh - 1.9K combined installs across 10 indexed listings; first seen December 2026 (Dec 13, 2026 evening sweep)

**GitHub:** 30 stars, MIT license, `main` branch, last pushed 2026-10-21. Four skills ship their own SKILL.md under `krea-generate/`, `krea-marketing/`, `krea-motion/` and `faceless-video/`, with provider plugin packages for Claude, Codex and Cursor plus an `evals/` harness.

**Category:** Generative media (Krea image, video and motion generation)

**Quality Tier:** 🟡 Yellow. 10 of 10 sampled skills, 3 scanners each: 26 Pass, 4 Warn, 0 Fail.

krea-ai/skills packages the Krea.ai generation suite as agent skills: one install adds the generic generation router, the marketing creative workflow, product and brand motion, and faceless video production. The 10 indexed listings span the four shipped skills plus six additional names, and the two workhorse skills, krea-generate and krea-marketing, carry the bulk of the 1,871 combined installs.

The skills route through Krea's live MCP catalog, so the agent picks the right model for each request instead of hard-coding one. A separate Claude connector plugin handles balance, files, uploads and Claude Motion imports without loading the generation skills.

## Installation

Install the generation skills with the skills CLI:

```bash
npx skills add krea-ai/skills
```

The generation skills work with Cursor, Codex, Windsurf, OpenCode, Gemini, OpenClaw and other agents that read `~/.<agent>/skills/<name>/SKILL.md`. For Claude, the restricted connector plugin installs separately:

```text
/plugin marketplace add krea-ai/skills
/plugin install krea@krea
```

Before using the generation skills, connect or authenticate the Krea MCP server from the agent's tool list; no API key or client secret is stored in the repository.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| krea-generate | 421 | Canonical generation router: image, video, edit and enhancement requests with model guidance and prompting help. |
| krea-marketing | 395 | Marketing and paid-social creative: packaging, photoshoots, marketplace cards, ad templates and Meta Ads. |
| krea-ai | 332 | Krea AI image, video and motion generation through the connected Krea MCP tools. |
| krea-animation | 202 | Animation and motion generation via Krea models. |
| krea-motion | 191 | Product and brand motion: cinematic shots, reveal films, logo stings and product loops. |
| krea-build | 183 | Build and packaging tooling for the Krea plugin distribution. |
| faceless-video | 136 | Narrator-led faceless explainers, documentaries, educational stories and narrated picture stories. |
| krea-core | 6 | Core Krea skill entry point. |
| krea-archviz | 4 | Architectural visualization renders from Sketchup, Revit and structural references. |
| product-photography | 1 | Product photography and hero product shots for marketing creative. |

All 10 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

These skills turn Krea's image and video models into a single routing layer an agent can call without learning each model's API. krea-generate is the entry point: it routes a request to the right model and returns prompting guidance, so a Hermes agent producing media spends its context on the brief rather than on model selection. krea-marketing gives the agent a full paid-social workflow, from packaging mockups and product photoshoots to static, UGC and video ads, which keeps campaign work consistent across requests. krea-motion covers product and brand motion such as cinematic shots and reveal films, while faceless-video produces multi-scene narrator-led explainers for content teams. Because the skills ship as plain SKILL.md files under the agent's skills directory, any agent that reads that convention picks them up with no per-tool integration.

## Usage

| You say | What happens |
|---|---|
| "Generate an image of a cyberpunk cat in neon rain" | krea-generate routes the request to the right model through the live MCP catalog. |
| "Make a 5-second video of waves at sunset" | krea-generate picks a video model and returns the generation. |
| "Make a hero product shot of my perfume bottle" | krea-marketing runs the product-photography workflow from the product reference. |
| "Turn this product photo into on-brand static ad formats" | krea-marketing builds a library of ad formats from one product image. |
| "Render this Sketchup screenshot in golden hour" | krea-generate runs the archviz-3d-to-render workflow for structural-reference renders. |
| "Animate my product still into a reveal film" | krea-motion assembles the cinematic reveal sequence. |
| "Make a narrated documentary explainer" | faceless-video produces the multi-scene narrator-led video. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/krea-ai/skills/main/faceless-video/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| krea-generate | Pass | Pass | Pass |
| krea-marketing | Pass | Pass | Warn |
| krea-ai | Pass | Pass | Pass |
| krea-animation | Pass | Pass | Pass |
| krea-motion | Pass | Pass | Pass |
| krea-build | Pass | Pass | Warn |
| faceless-video | Pass | Pass | Pass |
| krea-core | Pass | Pass | Pass |
| krea-archviz | Pass | Pass | Warn |
| product-photography | Pass | Pass | Warn |

The sample covers 10 of the 10 indexed listings.

## Limitations

- Snapshot data, verified Dec 13, 2026: 1,871 combined installs across 10 indexed listings; 30 GitHub stars; MIT; last pushed 2026-10-21. Counts drift over time.
- The install index outruns the tree: krea-ai, krea-animation, krea-build, krea-core, krea-archviz and product-photography carry install counts but have no matching SKILL.md in the current main-branch tree (only krea-generate, krea-marketing, krea-motion and faceless-video ship one).
- Generation skills require a connected, authenticated Krea MCP server; missing or expired auth blocks image and video work.
- The Claude plugin is a restricted connector for balance, files, uploads and Claude Motion imports and does not load the generation skills; generation uses the unrestricted MCP endpoint.
- Installs concentrate in two skills (krea-generate 421 and krea-marketing 395); the tail sits at 6 installs or fewer.

## Related

- [ai-video-generation - AI Video Production (196K installs)](/hermes/skills/catalog/ai-video-generation-setup)
- [Bergside Design Skills - Design Systems Setup](/hermes/skills/catalog/bergside-awesome-design-skills-setup)
- [Brag - Launch Video Skill for Agents](/hermes/skills/catalog/brag-launch-video-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install krea-generate first: it is the routing entry point and the most-installed skill, so the agent gets model guidance before any generation request.
- Connect or authenticate the Krea MCP server before running generation skills; a missing or expired auth is the most common failure.
- For Claude, use the marketplace plugin and its restricted endpoint; do not fall back to the unrestricted endpoint when a connector tool is unavailable.
- Route paid-social and campaign work to krea-marketing rather than krea-generate, so campaigns go through the creative intake and ad-template flow.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
