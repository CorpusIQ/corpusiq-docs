---
title: "Codixel - Pixel Art Skill Setup"
description: "mankidev/codixel: 0.1K combined installs across 1 listing; a pixel art skill for game sprites, characters and effects."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mankidev-codixel-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "pixel art", "game assets", "sprites", "animation"]
---

# Codixel - Setup Guide

**Source:** [mankidev/codixel](https://www.skills.sh/mankidev/codixel) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 589 stars, MIT license, `main` branch, last pushed 2026-11-02, a single root SKILL.md with a core/pixel.js helper and image assets, 37 files.
**Category:** Pixel art and game asset creation (sprites, characters, animations, effects)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Codixel is a Claude Code skill for making pixel art with AI: game sprites, characters, animations and effects like fire, smoke and beams. It encodes a step-by-step workflow from a reference image to a finished animated sprite, and it is explicit that Claude Code is not a painter, it only writes code. The skill covers dither, hue shifting, outlines, animal spines and sound sourcing.

## Installation

Clone the skill into Claude Code's skills directory:

```bash
git clone https://github.com/mankidev/codixel ~/.claude/skills/codixel
```

Claude Code loads it on the next start and runs it when you ask for pixel art.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| codixel | 147 | Guides pixel art from a reference image through bones, pixels and animation, with rules for dither, hue shift and outlines. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Pixel art is a visual craft that code-writing agents get wrong when left to guess: they draw blobs instead of sprites and add details nobody asked for. Codixel encodes the workflow an experienced pixel artist follows, from finding a real reference image to checking each animation frame. For builders, the rules are concrete: use dither only where two colors meet, shift hue along with lightness, and never tell the agent to copy something and walk away. It also names the limits, so an agent knows to start from a reference rather than drawing from scratch.

## Usage

| You say | What happens |
|---|---|
| "Make a pixel art character" | Loads codixel and works from a reference image to bones, pixels and animation. |
| "Animate this sprite" | Builds a spine and moves the body along it, then renders frames. |
| "Add fire and smoke effects" | Applies the effect pipeline with dither and hue shifting. |
| "Turn this dragon into pixels" | Converts a reference image to pixels, then adds bones for movement. |
| "Make a walking leopard" | Uses the spine to build body, legs and tail that move the way a real animal walks. |
| "Fix the outline on this sprite" | Applies outline and rim light so edges that face the light are one step lighter. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mankidev/codixel/main/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| codixel | Pass | Pass | Warn |

The sample covers the single indexed listing, with 2 Pass, 0 Fail and 1 Warn. The Warn cell sits on codixel under Snyk.

## Limitations

- Snapshot data, verified 2026-12-28: 147 combined installs across 1 indexed listing; 589 GitHub stars; MIT; last pushed 2026-11-02. Counts drift over time.
- The README installs by git clone, not through the skills.sh CLI, so it only targets Claude Code's skills directory out of the box.
- Claude Code cannot draw from scratch; every result depends on a good reference image.
- The workflow guidance is visual and short, relying on GIF and PNG examples rather than long reference docs.

## Related

- [Pixelcore - Pixel Art Game and Animation Skill Setup](/hermes/skills/catalog/xikhar-pixelcore-setup)
- [SpriteCook Skills - Pixel Art and Game Assets](/hermes/skills/catalog/spritecook-skills-setup)
- [Effekseer VFX Skill - Game VFX Agent Skills Setup](/hermes/skills/catalog/kanaworksai-hue-effekseer-vfx-skill-setup)
- [Unity Claude Skills - Game Development Setup](/hermes/skills/catalog/nice-wolf-studio-unity-claude-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always start from a real reference image; the gap between from-scratch and reference-based output is large.
- Check every frame after each step; do not accept a step you have not looked at.
- Find sounds on the internet rather than letting the AI generate them.
- Use dither only where two colors meet; dither everywhere looks grainy.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
