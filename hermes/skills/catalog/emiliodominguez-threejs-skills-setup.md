---
title: "Three.js Skills (Emiliodominguez) - Web 3D Agent Suite Setup"
description: "emiliodominguez/threejs-skills: 6.8K combined installs across 28 listings; agent skills for three.js, React Three Fiber and web 3D model workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/emiliodominguez-threejs-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "three.js", "react three fiber", "webgl", "3d"]
---

# Three.js Skills (Emiliodominguez) - Setup Guide

**Source:** [emiliodominguez/threejs-skills](https://www.skills.sh/emiliodominguez/threejs-skills) via skills.sh - 6.8K combined installs across 28 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 1 star, MIT, `main` branch, last pushed 2026-12-22, skills in `skills/<name>/SKILL.md` (28 directories, most with `agents/openai.yaml` and `references/`), 124 files.
**Category:** 3D web development / three.js, React Three Fiber and WebGL agent skills
**Quality Tier:** 🟡 Yellow. 20 of 28 sampled skills, 3 scanners each: 56 Pass, 4 Warn, 0 Fail.

emiliodominguez/threejs-skills is an agent skill suite built around the everyday work of getting a 3D model on screen and keeping it right: what is inside the file, why it renders black, how to make it smaller without breaking the code that uses it, how to play its clips and change its parts. It also covers scroll stories, physics, Gaussian splats, WebXR and `<model-viewer>`, all targeting three r186, React Three Fiber 9 and drei 10.

Unlike reference-only skills, the model skills run code and look at the result: one script reports what a model contains, another renders it from six angles, a third diffs before and after, a linter catches outdated three.js APIs, and a scene doctor profiles a running app. Foundation skills are forked from cloudai-x/threejs-skills and threejs-model-generate from majidmanzarpour/threejs-game-skills, both MIT.

## Installation

Install any of the 28 skills with the skills.sh CLI:

```bash
npx skills@1 add emiliodominguez/threejs-skills
```

Per agent, user-wide or into the current project:

```bash
npx skills@1 add emiliodominguez/threejs-skills --agent claude-code --global --yes
npx skills@1 add emiliodominguez/threejs-skills --agent codex --global --yes
```

As a plugin, Claude Code reads `.claude-plugin/` and Codex reads `.codex-plugin/` plus `.agents/plugins/marketplace.json`:

```bash
claude plugin marketplace add emiliodominguez/threejs-skills
codex plugin marketplace add emiliodominguez/threejs-skills && codex plugin add threejs-skills@threejs-skills
```

A wrapper script (`./install.sh`) installs by profile (models, experiences, foundations, create); flags after the shell argument separator are forwarded to every `npx skills add` call. Runtime needs Node 22+ and, for rendering and the scene doctor, a Chrome-family browser (or `npx playwright install chromium`).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| threejs-performance | 274 | Measure and optimize scene speed: render stats, draw calls via merging and instancing, fill rate, shadows and shader stalls. |
| threejs | 270 | Router that maps a 3D task to the right threejs-* skill and checks the stack (vanilla or R3F) and three version. |
| threejs-lighting | 264 | Light types and physical units, shadow maps, HDR environment lighting, light probes and lighting performance. |
| threejs-model-inspect | 263 | Report what a glTF/GLB model contains (nodes, materials, clips, bones, bounds, texture sizes) and what three.js needs to load it. |
| threejs-scroll | 261 | Scroll-driven 3D: camera paths, model reveals and clips scrubbed by scroll, pinned sections, HTML overlays. |
| threejs-react-three-fiber | 257 | Build three.js scenes from React with React Three Fiber and drei: renderer setup, JSX scene graph, hooks, pointer events. |
| threejs-animation | 254 | Keyframe, skeletal and morph-target animation, procedural motion and clip blending on WebGL or WebGPU with TSL. |
| threejs-materials | 253 | Choose and configure three.js materials (PBR, toon, line, point) plus blending, stencil and environment response. |
| threejs-fundamentals | 253 | Scene setup: scenes and fog, cameras, renderer and tone mapping, the animation loop, hierarchies, transforms and cleanup. |
| threejs-scene-doctor | 249 | Runtime diagnosis of a running app: draw calls, triangles, GPU memory leaks, missing lights, color spaces, stuck mixers. |
| threejs-model-optimize | 249 | Shrink a glTF/GLB model with use-case presets over gltf-transform, with a before/after report and loader wiring. |
| threejs-interaction | 244 | Picking with raycasting, camera controls, transform gizmos, drag, hover and box selection. |
| threejs-model-animate | 243 | Play a loaded model's animations: clips, crossfades, one-shots, root motion, Mixamo clips and morph targets. |
| threejs-shaders | 243 | Custom GLSL vertex and fragment shaders, uniforms, varyings, extending built-in materials, TSL node materials. |
| threejs-model-fix | 241 | Diagnose and fix a model that loads or renders wrong (black, invisible, huge, off-center, untextured, loader errors). |
| threejs-assets | 240 | Find and download 3D models, HDRIs and textures with licenses recorded (Poly Haven, Sketchfab, Kenney, Quaternius, Mixamo). |
| threejs-geometry | 240 | Create and shape geometry: built-in shapes, 3D text, vertex buffers, merging, instancing, batching, point clouds and lines. |

The remaining 11 indexed listings range from 213 to 238 installs.

## Why This Matters for Hermes Agents

The model pipeline skills (inspect, fix, optimize, animate) are a ready-made loop for the most common 3D failure mode: a model that looks wrong. An agent can hand the file through inspect to report, fix to diagnose, optimize to shrink, then animate to wire clips, each skill handing off to the next by name. Because the scripts actually run and compare output, the agent verifies against the artifact rather than asserting from memory.

The foundation skills cover the current API surface with Common Mistakes lists of outdated patterns, so an agent loading them avoids r120-era answers that no longer compile against r186. Everything is version-pinned and checked against the real packages, which matters in a fast-moving library like three.js.

## Usage

| You say | What happens |
|---|---|
| "Inspect this GLB before I load it" | Reports node and material names, clips, bones, bounds, texture sizes and decoders. |
| "Why is my model rendering black?" | Routes to the symptom-to-fix guide and checks against a known-good reference viewer. |
| "Make this model smaller for the web" | Runs gltf-transform presets and reports the before/after size and loader wiring. |
| "This scene is janky, fix it" | Profiles draw calls, triangles, GPU memory and shader stalls and suggests merges and instancing. |
| "Add a scroll story to this landing page" | Builds scroll-driven camera paths and clip scrubbing with GSAP ScrollTrigger or drei ScrollControls. |
| "Animate the clips on this character" | Wires clips, crossfades, one-shots, root motion and Mixamo clips. |

## Verification

Confirm the router and one model skill exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/emiliodominguez/threejs-skills/main/skills/threejs/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/emiliodominguez/threejs-skills/main/skills/threejs-model-inspect/SKILL.md | head -12
```

After installing, confirm the skill directory you want exists under `skills/` and read its SKILL.md frontmatter `description` to confirm the trigger scenario.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| threejs-performance | Pass | Pass | Pass |
| threejs | Pass | Pass | Pass |
| threejs-lighting | Pass | Pass | Pass |
| threejs-model-inspect | Pass | Pass | Warn |
| threejs-scroll | Pass | Pass | Pass |
| threejs-react-three-fiber | Pass | Pass | Pass |
| threejs-animation | Pass | Pass | Pass |
| threejs-materials | Pass | Pass | Pass |
| threejs-fundamentals | Pass | Pass | Warn |
| threejs-scene-doctor | Pass | Pass | Pass |
| threejs-model-optimize | Warn | Pass | Pass |
| threejs-interaction | Pass | Pass | Pass |
| threejs-model-animate | Pass | Pass | Pass |
| threejs-shaders | Pass | Pass | Pass |
| threejs-model-fix | Pass | Pass | Pass |
| threejs-assets | Pass | Pass | Warn |
| threejs-geometry | Pass | Pass | Pass |
| threejs-loaders | Pass | Pass | Pass |
| threejs-postprocessing | Pass | Pass | Pass |
| threejs-textures | Pass | Pass | Pass |

The sample covers 20 of 28 indexed listings. Four listings carry a single Warn (threejs-model-inspect and threejs-fundamentals on Snyk, threejs-model-optimize on Gen Agent Trust Hub, threejs-assets on Snyk) and there are no Fails. These are prompt-and-reference skills with bundled Node scripts, so review the scripts before running them in production.

## Limitations

- Snapshot data, verified 2026-12-23: 6,803 combined installs across 28 indexed listings; 1 GitHub star; MIT; last pushed 2026-12-22. Counts drift over time.
- The skill count (28) exceeds the sampled set (20); eight listings carry no skills.sh security verdict.
- Runtime scripts need Node 22+, a Chrome-family browser for rendering and the scene doctor, and network access for `optimize.mjs`; Blender is required for format conversion.
- The creation skills (threejs-model-generate) need a `TRIPO_API_KEY` and Sketchfab downloads need a `SKETCHFAB_TOKEN`.
- This repository is one of several three.js skill collections; foundation skills are forked upstream, so fixes may lag the parent repos.

## Related

- [Three.js Skills (Cesartevisual) - 3D Web Suite Setup](/hermes/skills/catalog/threejs-cesartevisual-setup)
- [R3F Skills - React Three Fiber for Agents](/hermes/skills/catalog/r3f-skills-setup)
- [Blender Agent Skills - 3D Production Workflows](/hermes/skills/catalog/blender-agent-skills-setup)
- [Awwwards Animations - Web Animation Skill Setup](/hermes/skills/catalog/awwwards-animations-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install by profile (`./install.sh --profile models`) instead of the whole suite when you only do one kind of 3D work.
- Route everything through `threejs` first; it checks the stack and three version before handing off to the right skill.
- Use threejs-upgrade's linter (`node skills/threejs-upgrade/scripts/lint.mjs src --fix`) to catch outdated three.js and R3F APIs.
- Run the scene doctor before optimizing, so you fix the measured bottleneck rather than a guessed one.
- Read each SKILL.md frontmatter `description` before relying on a skill, since the trigger wording is what loads it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
