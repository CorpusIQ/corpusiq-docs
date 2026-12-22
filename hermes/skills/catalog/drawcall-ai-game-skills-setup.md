---
title: "Drawcall Skills - Three.js Game Development Setup"
description: "drawcall-ai/game-skills: 2.0K combined installs across 28 listings; installable skills for building 3D web games with the drawcall.ai stack."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/drawcall-ai-game-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "three.js", "game development", "3d", "viverse"]
---

# Drawcall Skills - Setup Guide

**Source:** [drawcall-ai/game-skills](https://www.skills.sh/drawcall-ai/game-skills) via skills.sh - 2.0K combined installs across 28 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-09-08, 15 skill directories under `skills/<name>/SKILL.md` plus a README (17 files).
**Category:** Game development / Three.js web games
**Quality Tier:** 🟡 Yellow. 20 of 28 sampled skills, 3 scanners each: 56 Pass, 4 Warn, 0 Fail.

Drawcall Skills is a set of installable agent skills for building 3D web games with the drawcall.ai stack, built on Three.js and the @pmndrs/viverse library. The README is a single line; the skill files carry the real content. The current tree holds 15 skill directories: math, physics, lights, vfx, audio, postprocessing, materials, camera, navigation, pointer-events, ecs, actions, world, user-interface and performance.

skills.sh indexes 28 listings: the 15 core skills plus one third-person and twelve gaia-prefixed listings that have no counterpart directory in the current tree. Each core skill is a focused guide with a clear "use when" trigger, so an agent can load just the one it needs for a given scene or system.

## Installation

The README carries no install command; the skills.sh listing command is:

```bash
npx skills add drawcall-ai/game-skills
```

The repo layout also drops each skill into an agent skills directory (`skills/<name>/SKILL.md`), so you can point a SKILL.md-capable agent at the raw file directly.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| math | 187 | Use Three.js math classes (Vector3, Euler, Quaternion, Matrix4) correctly instead of hand-rolled trigonometry. |
| physics | 160 | Add BVH-based physics for static and kinematic geometry with @pmndrs/viverse. |
| lights | 137 | Set up Three.js scene lighting, shadows and look. |
| vfx | 128 | Add impact and feedback effects with pooled particle bursts (muzzle flashes, explosions, pickups). |
| audio | 127 | Add sound to a Three.js game with positional world sounds and UI sounds. |
| postprocessing | 125 | Finish a scene with the postprocessing library: ambient occlusion, bloom, tone mapping, color grading. |
| materials | 125 | Give surfaces real PBR materials and textures with correct color space and tiling. |
| camera | 124 | Set up the character camera (third/first-person orbit, collision, zoom) or build camera effects. |
| navigation | 123 | Route AI pathfinding to navcat: navmesh generation, path queries and agent movement. |
| pointer-events | 122 | Forward DOM pointer events into a Three.js scene for click, tap and hover on 3D objects. |
| ecs | 122 | Structure game state with the EliCS entity-component-system and Input/State/View architecture. |
| actions | 120 | Map player input to game logic with the @pmndrs/viverse action and binding system. |
| world | 118 | Make a 3D world feel large: scale, draw distance, fog, LOD and prop scale. |
| user-interface | 118 | Design and build spatial 3D/XR UI and 2D HUD UI for games and apps. |
| performance | 112 | Keep a Three.js game smooth: instancing, LOD, pooling, culling and draw-call discipline. |
| third-person | 1 | No counterpart directory in the current tree. |
| gaia-postprocessing | 1 | No counterpart directory in the current tree. |
| gaia-pointer-events | 1 | No counterpart directory in the current tree. |
| gaia-physics | 1 | No counterpart directory in the current tree. |
| gaia-navigation | 1 | No counterpart directory in the current tree. |
| gaia-math | 1 | No counterpart directory in the current tree. |
| gaia-map | 1 | No counterpart directory in the current tree. |
| gaia-lights | 1 | No counterpart directory in the current tree. |
| gaia-ecs | 1 | No counterpart directory in the current tree. |
| gaia-character | 1 | No counterpart directory in the current tree. |
| gaia-camera | 1 | No counterpart directory in the current tree. |
| gaia-assets | 1 | No counterpart directory in the current tree. |
| gaia-actions | 1 | No counterpart directory in the current tree. |

No indexed listings fall below the threshold; all 28 appear above.

## Why This Matters for Hermes Agents

Building a 3D web game means wiring together a dozen subsystems, each with its own library and its own wrong ways to do it. Drawcall Skills splits those subsystems into single-purpose guides, so an agent can load the exact one it needs rather than a wall of framework docs.

The skills are grounded in a real, opinionated stack: Three.js plus the @pmndrs/viverse library for physics, actions and cameras, EliCS for the entity-component-system, and the postprocessing library for screen-space effects. That specificity is the value; each skill names the actual classes and APIs, not generic advice.

For a Hermes agent doing game work, the value is speed and correctness on the fiddly parts: Euler versus Quaternion, color-space handling, draw-call discipline and LOD. The "use when" triggers also make the skills dispatchable without user intervention.

## Usage

| You say | What happens |
|---|---|
| "Set up a third-person camera with collision for this scene" | The camera skill wires the viverse character camera with orbit, collision and zoom. |
| "Why does my scene look flat and gray?" | The materials skill fixes PBR textures, color space and tiling. |
| "Add muzzle flashes and hit sparks to the shooter" | The vfx skill adds pooled particle bursts for impacts and deaths. |
| "Make the objects in my scene clickable" | The pointer-events skill forwards DOM events into the scene and filters clicks and hovers. |
| "The game stutters once I have a few hundred enemies" | The performance skill applies instancing, pooling and culling. |
| "Route enemies around walls with a navmesh" | The navigation skill generates a navmesh and queries paths for agents. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/drawcall-ai/game-skills/main/skills/math/SKILL.md | head -12
```

The repo is small (17 files), so reading the SKILL.md files directly is a faster review than installing blind.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| math | Pass | Pass | Pass |
| physics | Pass | Pass | Pass |
| lights | Pass | Pass | Pass |
| vfx | Pass | Pass | Pass |
| audio | Pass | Pass | Warn |
| postprocessing | Pass | Pass | Pass |
| materials | Pass | Pass | Warn |
| camera | Pass | Pass | Pass |
| navigation | Pass | Pass | Pass |
| pointer-events | Pass | Pass | Pass |
| ecs | Pass | Pass | Warn |
| actions | Pass | Pass | Pass |
| world | Pass | Pass | Pass |
| user-interface | Pass | Pass | Warn |
| performance | Pass | Pass | Pass |
| third-person | Pass | Pass | Pass |
| gaia-postprocessing | Pass | Pass | Pass |
| gaia-pointer-events | Pass | Pass | Pass |
| gaia-physics | Pass | Pass | Pass |
| gaia-navigation | Pass | Pass | Pass |

The sample covers 20 of 28 indexed listings. All 20 pass the Gen Agent Trust Hub and Socket; four skills (audio, materials, ecs, user-interface) carry a Warn on Snyk. No sampled skill carries a Fail.

## Limitations

- Snapshot data, verified 2026-12-21: 1,961 combined installs across 28 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-09-08. Counts drift over time.
- The install index outruns the tree: 13 listings (third-person and twelve gaia-prefixed skills) carry install counts but have no matching directory in the current tree.
- The repository ships no LICENSE file, so redistribution terms are unspecified.
- The repo is young (0 stars, last pushed 2026-09-08); treat it as a moving target and pin the skills you rely on.
- The README is a single sentence; the SKILL.md files are the actual documentation, so review them directly.

## Related

- [R3F Skills - React Three Fiber for Agents](/hermes/skills/catalog/r3f-skills-setup)
- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [Awwwards Animations - Web Animation Skill Setup](/hermes/skills/catalog/awwwards-animations-setup)
- [Bevy Skills - Rust Game Engine Agent Skills Setup](/hermes/skills/catalog/chrisgliddon-bevy-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load one skill per subsystem; the guides are single-purpose and the triggers make them safe to dispatch on demand.
- Check the current tree before assuming a gaia-prefixed or third-person skill exists; 13 listings have no directory.
- Read the SKILL.md files directly (17 files, tiny repo) rather than installing the whole suite blind.
- Use the math skill whenever rotation code appears; Euler versus Quaternion mistakes are the most common Three.js bug.
- Pin the version you ship; the repo is young and may reorganize its layout.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
