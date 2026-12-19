---
title: "Bria AI Skill - Controllable Image Generation Setup"
description: "bria-ai/bria-skill: 1.8K combined installs across 9 indexed listings; controllable image generation, editing and background removal via Bria AI APIs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bria-ai-bria-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "image generation", "background removal", "ecommerce", "media"]
---

# Bria AI Skill - Setup Guide

**Source:** [bria-ai/bria-skill](https://www.skills.sh/bria-ai/bria-skill) via skills.sh - 1.8K combined installs across 9 indexed listings; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 78 stars, no LICENSE file in GitHub metadata (the README states MIT), `dev` branch, last pushed 2026-12-16, nine skills under `skills/` mirrored under `bria-ai-openclaw/skills/` (81 files).
**Category:** Image generation, editing and background removal for agents
**Quality Tier:** 🟠 Orange. 9 of 9 sampled skills, 3 scanners each: 20 Pass, 4 Warn, 2 Fail.

Bria-ai/bria-skill is the official Bria AI skill suite for coding agents, wrapping Bria's commercially safe image models (Fibo generation, RMBG-2.0 background removal, the Ad Delayer and Ad Resize tools) behind nine skills. It gives agents fine-grained control: edit specific objects, mask regions, change lighting or season independently, and chain operations in pipelines.

The skills cover the full path from generation to delivery: bria-ai for generation and editing, vgl for structured Visual Generation Language JSON, remove-background and video-remove-background for cutouts and transparent media, ecommerce for catalog build-out, ad-delayer and ad-resize for ad creative, image-utils for Pillow post-processing, and automotive for vehicle imagery. Most skills ship in two layout copies (`skills/` and `bria-ai-openclaw/skills/`).

## Installation

As a Claude Code plugin, add the marketplace then install the plugin:

```text
/plugin marketplace add Bria-AI/bria-skill
/plugin install bria-ai@bria-skills
```

The marketplace also bundles remove-background, ad-delayer, ad-resize, vgl and image-utils; install any of them the same way. For other agents (Cursor, Cline, Codex and more):

```bash
npx skills add bria-ai/bria-skill
```

For a direct Claude Code MCP server, run `claude mcp add bria-skills` with `npx -y bria-skills` as the server command. Then get a free API key at platform.bria.ai and set it:

```bash
export BRIA_API_KEY="your-key-here"
```

The skill also walks you through setup automatically on first use. The image-utils skill additionally needs `pip install Pillow requests`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| image-utils | 409 | Classic image manipulation with Pillow: resize, crop, composite, watermarks, format conversion, web optimization. |
| bria-ai | 406 | Generate, edit and transform images via the Bria API: text-to-image, object editing, background removal, upscaling. |
| vgl | 272 | Write structured VGL JSON to control object placement, lighting, camera, composition and style deterministically. |
| remove-background | 269 | Remove backgrounds for transparent PNGs, cutouts and masks, powered by RMBG 2.0. |
| video-remove-background | 162 | Remove backgrounds from videos for transparent clips and alpha-channel footage. |
| ecommerce | 105 | Turn raw product photos into packshots, cutouts, dimension images and marketplace-ready listings. |
| ad-delayer | 82 | Turn a flat ad image back into editable layers: background, product, logo, headline, copy and CTA. |
| ad-resize | 64 | Resize a finished ad into other placements with the layout redone per shape, not cropped. |
| automotive | 2 | Vehicle image editing: scenes, reflections, tires, segment parts and harmonize lighting. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

Image work is usually a side effect of a larger agent task, and the Bria suite turns it into a first-class capability: a landing-page build can generate its own hero image, a catalog pipeline can produce packshots and transparent cutouts in one pass, and ad campaigns can regenerate every placement size from a single creative.

The control model is the differentiator. Where a black-box generator accepts a prompt and hopes, vgl writes Visual Generation Language JSON that pins object placement, lighting direction, camera angle, focal length, composition and style, which makes output reproducible and auditable. For a builder, that is the difference between a generator and a tool a downstream pipeline can trust.

The specialized skills are deliberately narrow and documented as preferred over the general path: remove-background for cutouts, ad-delayer for delayering, ad-resize for resizing. That routing discipline is a good template for any skill suite that wants fast, predictable dispatch over a general-purpose fallback.

## Usage

| You say | What happens |
|---|---|
| "Generate a hero image for a SaaS landing page" | bria-ai generates the image with prompt, aspect ratio and style controls. |
| "Remove the background from this product photo" | remove-background returns a transparent PNG via RMBG 2.0. |
| "Make this flat ad into layers I can edit" | ad-delayer returns background, product, logo, headline, copy and CTA as separate assets. |
| "Give me this ad at every campaign size" | ad-resize re-lays-out the creative for feed, story, banner and leaderboard. |
| "Build a store catalog from this folder of photos" | ecommerce produces packshots, cutouts, dimension images and marketplace variants. |
| "Generate the image deterministically from a spec" | vgl converts a natural-language request into structured VGL JSON for Fibo. |

## Verification

Confirm the skill files exist on the `dev` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/bria-ai/bria-skill/dev/skills/bria-ai/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/bria-ai/bria-skill/dev/skills/vgl/SKILL.md | head -12
```

After installing, confirm the skills appear in your agent's skills directory, set BRIA_API_KEY in the environment, and make one small generation request before batch work to confirm quota.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| image-utils | Pass | Warn | Pass |
| bria-ai | Pass | Pass | Fail |
| vgl | Pass | Pass | Pass |
| remove-background | Pass | Warn | Pass |
| video-remove-background | Pass | Pass | Pass |
| ecommerce | Pass | Pass | Pass |
| ad-delayer | Pass | Pass | Warn |
| ad-resize | Pass | Warn | Pass |
| automotive | Pass | None | Fail |

The sample covers all 9 indexed listings. Across the three scanners it returns 20 Pass, 4 Warn and 2 Fail verdicts; automotive also carries a None on Socket. The two Fails are bria-ai and automotive on Snyk, and the Warns sit on Socket (image-utils, remove-background, ad-resize) and Snyk (ad-delayer). Review the Snyk-flagged skills before production use.

## Limitations

- Snapshot data, verified 2026-12-19: 1,771 combined installs across 9 indexed listings; 78 GitHub stars; no LICENSE file in GitHub metadata (README states MIT); last pushed 2026-12-16. Counts drift over time.
- GitHub metadata reports no license, but the README states MIT and several skills ship LICENSE.txt files plus a bria-ai-openclaw/LICENSE; verify the terms before treating it as MIT.
- The repository's default branch is `dev`, not `main`; keep `dev` in raw URLs when reviewing SKILL.md files.
- Every image call spends Bria API quota; get a free key at platform.bria.ai and confirm cost before batch work.
- image-utils needs Pillow and requests installed (`pip install Pillow requests`).
- Two skills carry a Snyk Fail (bria-ai, automotive) and automotive also shows None on Socket; review both before production use.

## Related

- [E-Commerce Video Skills - Product Video Setup](/hermes/skills/catalog/iart-ai-ecommerce-video-skills-setup)
- [PixVerse Skills - Image and Video Generation Setup](/hermes/skills/catalog/pixverseai-skills-setup)
- [Claude Code Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/claude-code-video-toolkit-setup)
- [ComfyUI Expert Skills - Video Production Setup](/hermes/skills/catalog/comfyui-expert-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use vgl when you need reproducible output; structured JSON beats natural-language prompts for exact placement and lighting.
- Prefer remove-background (RMBG 2.0) for cutouts instead of the general bria-ai path; it is dedicated and faster.
- Keep the API key in the environment (`export BRIA_API_KEY`), never in prompts or chat.
- Chain operations (generate, then remove background, then lifestyle shot) via the pipeline the skill documents.
- For e-commerce, feed the ecommerce skill a folder of raw product photos rather than calling per-image.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
