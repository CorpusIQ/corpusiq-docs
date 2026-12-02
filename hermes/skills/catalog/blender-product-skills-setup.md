---
title: "Blender Product Skills - 3D and Camera Workflow Setup"
description: "kevinbadi/blender-skills: 5.0K combined installs across 16 indexed listings. Blender skills for 3D product generation and camera animation via MCP."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/blender-product-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-01"
tags: ["hermes skill", "agent skill", "skill setup", "blender", "3d", "claude code"]
---

# Blender Product Skills - Setup Guide

**Source:** [kevinbadi/blender-skills](https://www.skills.sh/kevinbadi/blender-skills) via skills.sh - 5.0K combined installs across 16 indexed listings; first seen 2026-12-01 (Dec 1 evening sweep)

**GitHub:** [kevinbadi/blender-skills](https://github.com/kevinbadi/blender-skills), 428 stars, no LICENSE file, branch main, last pushed 2026-04-04, not archived. Each skill is a `<name>/SKILL.md` at the repo root, with several PolyHaven skills carrying an accompanying scripts file.

**Category:** 3D Production - Blender product generation and camera animation via MCP

**Quality Tier:** 🟠 Orange. 12 of 16 sampled: 25 Pass, 8 Warn, 3 Fail verdicts. Fail skills: blender-product-polish, polyhaven-texture-apply, and polyhaven-scene-builder. The repo carries no LICENSE file.

kevinbadi/blender-skills is a collection of Claude Code skills for automating 3D product workflows in Blender through the blender-mcp addon. It covers three areas: 3D model generation from photos via the Meshy API, a set of cinematic camera animations for product showcases, and Blender automation through a WebSocket-based toolkit.

The skills run inside Blender 5.x with the blender-mcp addon connected, and Claude Code configured with the `uvx blender-mcp` MCP server. Two indexed names differ from their directories: blender-threejs-export lives in the threejs-export directory and blender-product-polish lives in product-polish.

## Installation

Prerequisites: Blender 5.x with the blender-mcp addon installed, Claude Code with the `uvx blender-mcp` MCP server configured, a Meshy API key for the generation skills, and ffmpeg for video encoding.

```bash
git clone https://github.com/kevinbadi/blender-skills.git
```

Then follow the README setup steps:

1. Install the skills into your project's `.claude/skills/` directory.
2. Connect the Blender MCP addon (N-panel > BlenderMCP > Connect to Claude).
3. Trigger skills in natural language, for example "make a turntable of this product".

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| image-to-3d | 340 | Convert a photo into a 3D model using Meshy API and import it into Blender |
| blender-threejs-export | 325 | Export the Blender scene as GLB with a ready-to-use Three.js HTML viewer |
| turntable | 323 | 360-degree turntable camera orbit around a product |
| blender-product-polish | 319 | Import a model and apply a glossy product-shot finish with studio lighting |
| blender-toolkit | 319 | Automate Blender tasks like 3D shapes, materials, and Mixamo retargeting |
| polyhaven-texture-apply | 316 | Apply realistic PBR textures from PolyHaven to any Blender object |
| multi-image-to-3d | 316 | Convert 1-4 photos of an object into a high-accuracy 3D model via Meshy |
| slow-zoom | 311 | Cinematic slow push-in zoom toward a hero detail |
| polyhaven-scene-builder | 308 | Build product scenes with PolyHaven HDRIs, ground, and props |
| perfect-loop | 308 | Seamless looping 360-degree turntable for infinite playback |
| polyhaven-hdri-showcase | 307 | Render a product across multiple HDRI environments as a comparison grid |
| dolly-rotate | 307 | Camera moves forward while rotating around the product |
| crane-shot | 305 | Low to high reveal for a dramatic product unveiling |
| polyhaven-studio-setup | 302 | Set up a product photography studio with PolyHaven HDRIs and PBR ground |

The remaining 2 indexed listings range from 299 to 299 installs.

## Why This Matters for Hermes Agents

This suite is a focused example of delegating a single craft to an agent: every skill turns one Blender task into a small, invokable instruction set, from photo-to-3D generation to a named camera move. It shows how to split "make product content" into composable stages, generation, texturing, lighting, camera, and export, each with clear triggers and outputs. The PolyHaven skills in particular demonstrate a strong pattern of pairing a SKILL.md with a companion script so the agent does not have to re-derive the API calls each time. For a Hermes builder, the transferable idea is the camera-move vocabulary: short, well-named skills (turntable, slow-zoom, dolly-rotate, crane-shot) that a higher-level agent can sequence. The tradeoff is that everything runs through the blender-mcp addon and a live Blender instance, so the setup is heavier than a pure text skill, and several skills carry security Fail verdicts.

## Usage

| You say | What happens |
|---|---|
| "Make a turntable of this product" | turntable renders a 360-degree orbit showcase |
| "Turn this photo into a 3D model" | image-to-3d calls the Meshy API and imports the result |
| "Give this model a glossy product finish" | blender-product-polish applies studio lighting and polish |
| "Export this scene for the web" | blender-threejs-export writes a GLB and a Three.js HTML viewer |
| "Show this product in several lighting setups" | polyhaven-hdri-showcase renders an HDRI comparison grid |
| "Zoom in slowly on the logo" | slow-zoom produces a cinematic push-in reveal |

## Verification

Confirm the skills landed in the project skills directory:

```bash
ls .claude/skills/
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/kevinbadi/blender-skills/main/turntable/SKILL.md
```

Videos render as ProRes 4444 with alpha to `~/Desktop/Blender Videos/` at 1920x1080, 24fps by default.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| image-to-3d | Pass | Pass | Pass |
| blender-threejs-export | Warn | Warn | Pass |
| turntable | Pass | Pass | Pass |
| blender-product-polish | Fail | Warn | Pass |
| blender-toolkit | Pass | Pass | Warn |
| polyhaven-texture-apply | Fail | Warn | Warn |
| multi-image-to-3d | Pass | Pass | Pass |
| slow-zoom | Pass | Pass | Pass |
| polyhaven-scene-builder | Fail | Pass | Warn |
| perfect-loop | Pass | Pass | Pass |
| polyhaven-hdri-showcase | Warn | Warn | Pass |
| dolly-rotate | Pass | Pass | Pass |

Three skills fail one scanner (blender-product-polish, polyhaven-texture-apply, polyhaven-scene-builder) and five carry Warns. The repo carries no LICENSE file, so confirm licensing before production use or redistribution.

## Limitations

- Snapshot data, verified 2026-12-01: 5,004 combined installs across 16 indexed listings; 428 GitHub stars; no license; last pushed 2026-04-04. Counts drift over time.
- No LICENSE file: treat as source-available and confirm before redistribution or embedding.
- Requires Blender 5.x with the blender-mcp addon and a configured MCP server, so it is not a drop-in text skill.
- 3D generation skills need a Meshy API key, and video output needs ffmpeg, so real setup and cost apply.
- Indexed names blender-threejs-export and blender-product-polish map to the threejs-export and product-polish directories respectively.

## Related

- [vladmdgolam Agent Skills - Blender and Cinema 4D Setup](/hermes/skills/catalog/vladmdgolam-agent-skills-setup)
- [Blender Agent Skills - 3D Production Workflows](/hermes/skills/catalog/blender-agent-skills-setup)
- [CC Blender Skill - 3D Production for Agents](/hermes/skills/catalog/cc-blender-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Connect the Blender MCP addon before invoking any skill, since every workflow depends on that link.
- Start with turntable or slow-zoom to validate the MCP connection before trying the Meshy generation skills.
- The PolyHaven skills pair a SKILL.md with a script; reuse the skill plus script pattern rather than re-deriving API calls.
- Review the security pages before depending on blender-product-polish, polyhaven-texture-apply, or polyhaven-scene-builder, since those carry Fail verdicts.
- The repo has no LICENSE file; confirm licensing before redistributing or embedding it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
