---
title: "Marso Skills - Blender and Unreal 3D Workflow Setup"
description: "mxr-software/marso-skills: 4.3K combined installs across 34 listings; image-to-3D, kit and scene workflows for Blender and Unreal."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mxr-software-marso-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "3d", "blender", "unreal", "asset generation"]
---

# Marso Skills - Setup Guide

**Source:** [mxr-software/marso-skills](https://www.skills.sh/mxr-software/marso-skills) via skills.sh - 4.3K combined installs across 34 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 82 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-16, 34 skills under `skills/blender/`, `skills/core/`, `skills/unreal/` and `skills/workflows/` with per-skill references and scripts (241 files).
**Category:** 3D asset, kit and scene generation for Blender and Unreal
**Quality Tier:** 🟠 Orange. 20 of 34 sampled skills, 3 scanners each: 45 Pass, 13 Warn, 2 Fail.

Marso Skills is a 34-skill collection of workflow instructions that teach a coding agent to use the Marso image and 3D generation platform, and to model, kit and assemble editable scenes in Blender (with Unreal Engine level work in beta). The publisher frames the loop as make an asset, give it realistic PBR materials, then keep it in a library the agent can reuse. It targets 3D artists, game and environment creators, and people learning Blender with an agent.

The collection splits into named workflows (make-asset, make-kit, make-set-piece, dress-level), core skills (marso, image, generate, library, scene), Blender skills (setup, asset, uv, texture, kit, camera, render), scene skills and Unreal skills. Most skills use Apache-2.0; the four scene skills ship their own proprietary LICENSE.txt files permitting installation and use with Marso.

## Installation

The README installs the full collection with the `skills` CLI, or the plugin through Claude Code:

```bash
npx skills add mxr-software/marso-skills --skill '*'
```

Requires Node.js and Git; choose your agent when prompted, and add `--global` for use across projects. The Claude Code plugin alternative (v2.1.275+) is:

```text
/plugin install marso --marketplace mxr-software/marso-skills
```

Blender work then needs two more pieces: the Marso for Blender add-on and the official Blender Lab MCP, installed by asking the agent to run the marso-blender-setup skill. You create an API key at marso.app/dashboard/api-keys and paste it when asked.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| marso-blender-kit | 128 | Building modular kits of reusable Blender parts (walls, shelving, pipes, crates) with finish variants. |
| marso-blender-compose | 128 | Assembling an existing modular Blender kit into furniture, rooms or larger structures. |
| marso-blender-asset | 128 | Modelling or refining an editable Blender asset (props, furniture, hard-surface) from a brief, photo or scene. |
| marso | 127 | Coordinating Marso image, asset and scene workflows; start here for broad or multi-stage requests. |
| marso-blender-texture | 127 | Texturing a Blender asset with Marso (New or Edit Texture, Restyle, PBR) or making tileable PBR materials. |
| marso-blender-setup | 127 | Setting up Blender for Marso (install, Blender MCP, add-on, API key), updating it or fixing a broken connection. |
| marso-blender-camera | 127 | Composing stills, camera moves (dolly, orbit, path) or walkthroughs, and setting focus or motion blur. |
| marso-scene-graph | 126 | Planning assets from photographs or a scene design, choosing reuse, modelling, generation, instances or kits. |
| marso-scene-decompose | 126 | Decomposing room or environment photos into an object scene graph and interactive viewer. |
| marso-blender-scene-assets | 126 | Generating planned scene assets with the Marso add-on, from library check to PBR and mint. |
| marso-blender-render | 126 | Lighting, rendering and compositing realistic Blender scenes, or optimizing render time and memory. |
| marso-blender-place-scene | 126 | Placing modelled or imported assets in Blender from plans, preserving groups and checking scale. |
| marso-blender-blockout | 126 | Blocking out a Blender room or scene from photos, a floor plan or a brief before detailed assets. |
| marso-unreal-stage | 125 | Lighting, framing or rendering stills of an Unreal level with the Marso Unreal plugin. |
| marso-scene | 125 | Building or finishing a complete scene from photos, a prompt or a layout, concepts to placement. |
| marso-library | 125 | Finding, reusing and importing existing Marso library assets by name, image or asset id. |
| marso-image | 125 | Generating or editing images with Marso, including appearance references and style variants. |
| marso-generate | 125 | Generating a 3D mesh with Marso from an image or description, choosing mesh, polygon and texture options. |
| marso-blender-uv | 125 | Unwrapping, repairing or checking UVs on a Blender model (seams, stretch, texel density, atlases). |
| marso-blender-reference | 125 | Finding reference images before modelling, or checking a model's proportions against a reference. |

The remaining 14 indexed listings range from 122 to 124 installs.

## Why This Matters for Hermes Agents

3D work is a long chain of small decisions: what to model versus generate, how to unwrap and texture, how to keep scale and pivots consistent, what to reuse from the library. Marso Skills turns that chain into a set of named workflows an agent can follow end to end, each backed by per-skill references and local scripts rather than prose alone.

The kit and set-piece skills are the standout for builders: they encode the reuse discipline that makes assets cheaper on the next project, and the modular connection rules that stop a kit from becoming a pile of mismatched parts. The scene skills formalize the photo-to-scene route, turning a room photograph into a support graph, an asset plan and a placed Blender scene.

There is also a real handoff contract here: PBR outputs, USD minting and Unreal placement all carry their own verification checks, so the agent is told to verify what arrived rather than trust it. For anyone wiring a 3D pipeline into an agent, this is a readable reference design.

## Usage

| You say | What happens |
|---|---|
| "Model a cabinet with independently movable doors, then texture it" | Routes through marso-blender-asset, then marso-blender-texture for Retexture and PBR, saving the result for reuse. |
| "Generate a weathered ceramic pot in a Garden Props project" | Uses marso-image for the reference, marso-generate for the 3D mesh, then PBR and saves it to the library. |
| "Rebuild this room from these photos" | Runs marso-scene-decompose, marso-scene-graph, marso-blender-scene-assets and marso-blender-place-scene in order. |
| "Build a modular ventilation kit and assemble two layouts" | Uses marso-blender-kit to build the masters, then marso-blender-compose to assemble layouts. |
| "Set up Marso in my Unreal project at D:\Work\Harbour" | Runs marso-unreal-setup to install the plugin, connect the agent and check without spending credits. |
| "Take this chair from clean to worn to scorched" | Uses marso-blender-texture to generate PBR per state and add a Blender slider to blend them. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mxr-software/marso-skills/main/skills/core/marso/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/mxr-software/marso-skills/main/skills/blender/marso-blender-setup/SKILL.md | head -12
```

After installing, ask the agent to run the marso-blender-setup skill; it installs Blender 5.2.x if missing, the Marso add-on and the Blender MCP, then runs its own checks before any generation.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| marso-blender-kit | Pass | Pass | Pass |
| marso-blender-compose | Pass | Pass | Warn |
| marso-blender-asset | Pass | Pass | Warn |
| marso | Pass | Pass | Warn |
| marso-blender-texture | Warn | Pass | Warn |
| marso-blender-setup | Pass | Pass | Fail |
| marso-blender-camera | Pass | Pass | Pass |
| marso-scene-graph | Pass | Pass | Warn |
| marso-scene-decompose | Pass | Pass | Pass |
| marso-blender-scene-assets | Pass | Pass | Warn |
| marso-blender-render | Pass | Pass | Pass |
| marso-blender-place-scene | Pass | Pass | Warn |
| marso-blender-blockout | Pass | Pass | Pass |
| marso-unreal-stage | Pass | Pass | Pass |
| marso-scene | Pass | Pass | Warn |
| marso-library | Pass | Pass | Warn |
| marso-image | Pass | Pass | Warn |
| marso-generate | Pass | Pass | Warn |
| marso-blender-uv | Pass | Pass | Fail |
| marso-blender-reference | Pass | Pass | Warn |

The sample covers 20 of 34 indexed listings. Every scanner returns Pass across the board, with 13 Snyk Warnings and 2 Snyk Fails (marso-blender-setup and marso-blender-uv). The setup skill installs a Blender add-on and an MCP server and writes an API key, so read its references before first run.

## Limitations

- Snapshot data, verified 2026-12-22: 4,257 combined installs across 34 indexed listings; 82 GitHub stars; Apache-2.0 license; last pushed 2026-12-16. Counts drift over time.
- Most skills use Apache-2.0, but the four scene skills (scene-decompose, scene-graph, scene-assets, place-scene) ship their own proprietary LICENSE.txt files that permit installation and use with Marso.
- Blender is the primary supported application; Unreal Engine support is beta, Windows-only and needs Unreal 5.7 already installed.
- Generation, texturing and the library need a Marso account and API key; without one the agent can only walk the catalog.
- The skills drive external tools (the Marso add-on, Blender MCP, the Unreal plugin), so they need an assistant that can run local commands.

## Related

- [Agent Sprite Forge - 2D Game Art Generation Setup](/hermes/skills/catalog/agent-sprite-forge-setup)
- [Antdv Next Skills - Vue 3 Component Library Setup](/hermes/skills/catalog/antdv-next-skills-setup)
- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [Auth0 Agent Skills - Identity and OAuth Setup](/hermes/skills/catalog/auth0-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start from a named workflow (make-asset, make-kit, make-set-piece, dress-level) for a finished result; use marso to coordinate a multi-stage task.
- Read the skill's own SKILL.md and references before running; the add-on's API key setup lives in marso-blender-setup.
- Prefer library reuse over generation: marso-library finds an existing asset before you spend credits making a replacement.
- Keep an independent .blend save of editable scenes; the Marso library holds finished assets, not the working file.
- For Unreal, prefer marso-blender-to-unreal when there is no plugin: it moves one Blender model with PBR maps into any Unreal project using only Blender and Unreal's Python.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
