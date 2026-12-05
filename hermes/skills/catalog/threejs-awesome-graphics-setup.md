---
title: "Three.js Awesome Graphics - Procedural Rendering Setup"
description: "scottstts/threejs-awesome-graphics-agent-skills: 5,480 combined installs across 28 indexed listings, three.js graphics skills for scenes and games."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/threejs-awesome-graphics-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "threejs", "webgl", "procedural graphics"]
---

# Three.js Awesome Graphics - Setup Guide

**Source:** [scottstts/threejs-awesome-graphics-agent-skills](https://www.skills.sh/scottstts/threejs-awesome-graphics-agent-skills) via skills.sh - 5,480 combined installs across 28 indexed listings; first seen 2026-12-04 (Dec 4, 2026 evening sweep)

**GitHub:** [scottstts/threejs-awesome-graphics-agent-skills](https://github.com/scottstts/threejs-awesome-graphics-agent-skills), 1,077 stars, MIT license, branch main, last pushed 2026-12-04, not archived. 28 skills ship under `skills/<name>/`, each a SKILL.md with an `agents/openai.yaml` and one or more `references/` documents (many also carry `examples/`, `assets/`, and `scripts/`); a 941-file tree includes an `example-gallery/` and a `source_materials/` directory.

**Category:** 3D graphics - procedural Three.js rendering, materials, lighting, shading, and VFX for scenes and games.

**Quality Tier:** 🟠 Orange. 12 of 28 skills sampled: 35 Pass, 0 Warn, 1 Fail verdicts across the three scanners. Snyk returned a Fail on threejs-procedural-materials.

threejs-awesome-graphics is a collector of 28 agent skills for producing graphics in Three.js scenes and games, published by scottstts. It spans the entire rendering pipeline and 3D workflow: geometry design and quality gates, lighting, materials, textures, shaders, shadows and ambient occlusion, post-processing, realism, stylization, particles, procedural visuals, color management, and tone mapping. skills.sh indexes all 28 skills.

Each skill is a plain Markdown SKILL.md with YAML frontmatter plus an `agents/openai.yaml` and one or more references documents. The stated operating model is that every graphics system exposes deterministic inputs, named controlling fields and perceptual parameters, diagnostic outputs, stability rules, an intentional quality tier, and a no-post baseline that still reads. A bundled example gallery (`example-gallery/`) renders each included example for visual inspection, while the agent needs only the implementation and assets for the example itself.

## Installation

```bash
# Add the whole collection via skills.sh
npx skills add scottstts/threejs-awesome-graphics-agent-skills

# Or install through the repository's own installer for a Hermes agent
npx threejs-awesome-graphics-agent-skills@latest install --agent hermes-agent

# Project-scoped install
npx threejs-awesome-graphics-agent-skills@latest install --agent hermes-agent --scope project

# Uninstall
npx threejs-awesome-graphics-agent-skills uninstall --agent hermes-agent
```

The `hermes-agent` target writes to `~/.hermes/skills` (project scope uses `.hermes/skills`); other targets cover codex, claude-code, cursor, copilot, and more.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| threejs-camera-direction | 280 | Direct advanced camera systems and solve reference-matched lenses: FOV, pitch, roll, eye height, chase rigs, quaternion handoffs. |
| threejs-exposure-color-grading | 267 | Measured exposure, tone-mapping, and color-grading path: AgX/ACES/Neutral selection, 3D LUT grading, luminance metering. |
| threejs-visual-validation | 260 | Validate graphics as authored systems: quantitative region/contrast/glow metrics, sub-pixel flicker sweeps, cost-by-redesign. |
| threejs-skill-router | 242 | Route ambitious graphics work to the smallest relevant expert skill set. |
| threejs-procedural-materials | 242 | Production procedural materials: PBR scans, simulated cloth/fur/denim, raytraced gem and glass optics, lava and emissive surfaces. |
| threejs-bloom | 237 | Production bloom: HDR signal ordering, veiling glare, dual selective bloom, off-screen pop prevention. |
| threejs-procedural-vfx | 235 | Real-time VFX: filmic lens flares, raymarched aurora curtains, WebGPU voxel fire and smoke, reentry plasma. |
| threejs-procedural-animation | 233 | Procedural animation: launch kinematics, gravity turns, spin docking, spring-follow motion, analytic timelines. |
| threejs-shadow-systems | 230 | Stable directional shadows: CSM cascades, cached clipmaps, texel stabilization, bias and peter-panning fixes. |
| threejs-procedural-geometry | 225 | Production procedural meshes: profile extrusion, lofts, bevels, topology audits, hard-surface assemblies. |
| threejs-procedural-architecture | 224 | Procedural buildings and ornament: massing grammars, full-thickness walls, classical orders, relief and mesh compilation. |
| threejs-water-optics | 221 | Analytic and bounded water: luminescent rivers, FFT waves, caustics, pool simulation, refraction and absorption. |

These are the 12 highest-installed skills, which are also the 12 skills.sh sampled for security. The remaining 16 indexed skills cover terrain, planets, vegetation, precipitation, volumetric clouds, raymarched space effects, spectral oceans, temporal effects, parallax occlusion mapping, screen-space AO, lighting/GI, image pipeline, and reference reading.

## Why This Matters for Hermes Agents

For a Hermes agent this is a rendering-lane capability set. The installer targets `hermes-agent` directly and writes to `~/.hermes/skills`, so the skills land where Hermes already reads them. threejs-visual-validation is the standout: it replaces subjective screenshot review with quantitative region, contrast, glow, and horizon-barcode measurements plus sub-pixel flicker sweeps, which fits evidence-before-claims discipline. threejs-skill-router decomposes a visual target into the smallest relevant expert set, so a broad graphics request fans out to the right geometry, material, atmosphere, and post-processing skills instead of one catch-all answer. Because every skill is a plain SKILL.md with frontmatter, the agent can read the contract before acting. Verification is cheap: list the installed directory and curl a raw SKILL.md at the pinned branch.

## Usage

| You say | What happens |
|---|---|
| "Route this scene's graphics work to the right skills" | threejs-skill-router decomposes the target into the smallest relevant expert set. |
| "Match this reference lens in my Three.js scene" | threejs-camera-direction solves FOV, pitch, roll, eye height, and back-projected landmarks. |
| "Add production bloom to this renderer" | threejs-bloom applies HDR extraction, veiling glare, and dual selective bloom with material restoration. |
| "Validate my render as an authored system, not a screenshot" | threejs-visual-validation runs quantitative region, contrast, glow, and flicker measurements. |
| "Simulate cloth, fur, denim, or gem refraction" | threejs-procedural-materials authors the corresponding GPU material system. |
| "Give me an ocean with caustics and refraction" | threejs-water-optics and threejs-spectral-ocean build the FFT wave and optics systems. |

## Verification

```bash
# Install the full collection via skills.sh
npx skills add scottstts/threejs-awesome-graphics-agent-skills

# Confirm a skill landed (hermes-agent target writes ~/.hermes/skills)
ls ~/.hermes/skills/threejs-bloom/SKILL.md

# Fetch the raw SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/scottstts/threejs-awesome-graphics-agent-skills/main/skills/threejs-bloom/SKILL.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-04) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| threejs-camera-direction | Pass | Pass | Pass |
| threejs-exposure-color-grading | Pass | Pass | Pass |
| threejs-visual-validation | Pass | Pass | Pass |
| threejs-skill-router | Pass | Pass | Pass |
| threejs-procedural-materials | Pass | Pass | Fail |
| threejs-bloom | Pass | Pass | Pass |
| threejs-procedural-vfx | Pass | Pass | Pass |
| threejs-procedural-animation | Pass | Pass | Pass |
| threejs-shadow-systems | Pass | Pass | Pass |
| threejs-procedural-geometry | Pass | Pass | Pass |
| threejs-procedural-architecture | Pass | Pass | Pass |
| threejs-water-optics | Pass | Pass | Pass |

Of the 36 sampled cells, 35 are Pass, 0 are Warn, and 1 is Fail; Snyk flags threejs-procedural-materials, so review that skill before enabling it.

## Limitations

- Snapshot data, verified 2026-12-04: 5,480 combined installs across 28 indexed listings; 1,077 GitHub stars; MIT license; last pushed 2026-12-04. Counts drift over time.
- Only 12 of the 28 skills carry skills.sh security verdicts; the other 16 are not sampled.
- Several skills ship their own JavaScript, TypeScript, GLSL, and WGSL sources plus third-party assets, some with bundled GPL-3.0 license files; inspect before enabling.
- The install count is concentrated in the first 24 procedural skills; threejs-lighting-and-gi (42), threejs-terrain-and-landscapes (41), threejs-temporal-stability (35), and threejs-reference-reading (35) sit well below the rest.
- One Snyk Fail verdict on threejs-procedural-materials means you should re-check the security page before production use.

## Related

- [Three.js Agent Skills - 3D & WebGL Suite Setup](/hermes/skills/catalog/threejs-agent-skills-setup)
- [img2threejs - Image-to-3D Procedural Three.js Setup](/hermes/skills/catalog/img2threejs-setup)
- [Three.js Skills - 3D Graphics Toolkit for Agents](/hermes/skills/catalog/threejs-skills-setup)
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install the whole collection with `npx skills add scottstts/threejs-awesome-graphics-agent-skills`, then enable per-project with the installer's `--scope project` flag.
- Start any broad graphics request with threejs-skill-router so it fans out to the smallest relevant expert set.
- Run threejs-visual-validation's quantitative metrics before accepting any render as done.
- Re-check the threejs-procedural-materials security page on skills.sh before enabling that skill (Snyk Fail).
- Keep the `example-gallery/` available for visual inspection of each included example before committing to an approach.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
