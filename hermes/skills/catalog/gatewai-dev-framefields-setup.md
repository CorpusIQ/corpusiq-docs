---
title: "Framefields - Code-First WebGPU Video Skills Setup"
description: "gatewai-dev/framefields: 0.7K combined installs across 11 listings; code-first video and image rendered natively on WebGPU."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gatewai-dev-framefields-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "video", "webgpu", "motion graphics", "3d"]
---

# Framefields - Setup Guide

**Source:** [gatewai-dev/framefields](https://www.skills.sh/gatewai-dev/framefields) via skills.sh - 0.7K combined installs across 11 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 536 stars, Apache-2.0 license (LICENCE file), `main` branch, last pushed 2026-12-12, seven skills under `plugins/framefields/skills/` with copies under `.agents/skills/` and `.claude/skills/` (2470 files).
**Category:** Code-first video and image rendering
**Quality Tier:** 🟡 Yellow. 11 of 11 sampled skills, 3 scanners each: 31 Pass, 2 Warn, 0 Fail.

Framefields packs compositing, motion graphics and 3D into one npm package that coding agents drive with TypeScript, rendered natively on the GPU through WebGPU, Dawn, Metal or Vulkan. There is no headless browser, no screenshot pipeline; the agent writes a composition, inspects rendered frame grids, and exports hardware-encoded MP4s.

Seven skills cover the pipeline: framefields scaffolds a project, framefields-compose authors scenes and animations, framefields-effects applies shaders and grading, framefields-render renders and exports, framefields-vision adds on-device detection and tracking, framefields-styles picks the creative direction, and framefields-cloud runs renders on cloud GPUs.

## Installation

Install the skills for your agent:

```bash
npx skills add gatewai-dev/framefields
```

The package itself installs with pnpm, and `framefields init` scaffolds a whole project (package.json, TypeScript, a film.ts to edit and a render.ts, assets with Git LFS, and bundled fonts):

```bash
pnpm add framefields
pnpm dlx framefields init my-film --install
```

Requirements: Node.js 22 or later with native WebGPU acceleration (macOS Metal, Linux Vulkan, Windows D3D12). Machines without a dedicated GPU can render on CPU via Mesa lavapipe or WARP, roughly 10 to 12 times slower, which suits headless CI and test frames.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| framefields-effects | 158 | Apply and configure WebGPU post-processing shaders, stylized looks and color grading. |
| framefields-render | 156 | Render, inspect, test, preview and export WebGPU video and frame grids. |
| framefields-compose | 155 | Design, structure and animate code-first video compositions with the WebGPU SDK. |
| framefields | 154 | Start a new framefields project or add it to an existing Node.js project. |
| framefields-vision | 42 | On-device vision: detection, tracking, segmentation, pose, mattes and SAM tracking. |
| framefields-cloud | 28 | Render projects on framefields cloud GPUs or a self-hosted render worker. |
| framefields-styles | 24 | Choose the creative direction: look, format, genre, media and presets. |
| gitframes | 8 | No counterpart in the current plugins/framefields tree (legacy listing). |
| gitframes-render | 8 | No counterpart in the current plugins/framefields tree (legacy listing). |
| gitframes-effects | 8 | No counterpart in the current plugins/framefields tree (legacy listing). |
| gitframes-compose | 8 | No counterpart in the current plugins/framefields tree (legacy listing). |

No indexed listings fall below the threshold; all 11 appear above.

## Why This Matters for Hermes Agents

Framefields is the most complete code-first video SDK for agents, and the skills make it directly usable by an agent that writes TypeScript. Instead of screenshotting a browser, the agent renders deterministically on the GPU, so a given frame is reproducible and frame-accurate, which matters when a builder wants an agent to generate a launch film or an explainer video without a human animator.

The skill split mirrors how a human motion studio works: one skill owns the project, one owns composition, one owns effects, one owns rendering, and two cover vision and cloud scale-out. An agent can be told "render the film on cloud GPUs" and hand that single concern to framefields-cloud rather than re-deriving the whole pipeline.

The vision layer is unusually deep: SAM 2.1 and SAM 3 prompted tracking, pose, mattes and cutouts run on-device with pinned ONNX models. For a builder doing product demos or person-tracking shots, that removes the need to call a separate vision API.

## Usage

| You say | What happens |
|---|---|
| "Make a product launch video" | framefields scaffolds a project and framefields-compose builds scenes and transitions. |
| "Animate this typography with a snappy entrance" | framefields-compose applies keyframes and easing. |
| "Give this a VHS glitch look" | framefields-effects applies the shader and modulates the effect. |
| "Render the film to MP4" | framefields-render exports a hardware-encoded MP4 and runs video QA. |
| "Track the person in this clip" | framefields-vision runs SAM tracking and returns masks and bounds. |
| "Render the long film across GPUs" | framefields-cloud splits the render across cloud workers. |
| "Make a vertical 9:16 social short" | framefields-styles picks the format, genre and look. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/gatewai-dev/framefields/main/plugins/framefields/skills/framefields/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/gatewai-dev/framefields/main/plugins/framefields/skills/framefields-compose/SKILL.md | head -12
```

After install, verify the CLI and a first render: `npx framefields list` lists components, and `pnpm dlx framefields init my-film --install` scaffolds the project; then run the frames script with frame numbers 0, 30 and 60 to write the first frames into output/.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| framefields-effects | Pass | Pass | Pass |
| framefields-render | Pass | Pass | Pass |
| framefields-compose | Pass | Pass | Pass |
| framefields | Pass | Pass | Warn |
| framefields-vision | Pass | Pass | Pass |
| framefields-cloud | Pass | Pass | Warn |
| framefields-styles | Pass | Pass | Pass |
| gitframes | Pass | Pass | Pass |
| gitframes-render | Pass | Pass | Pass |
| gitframes-effects | Pass | Pass | Pass |
| gitframes-compose | Pass | Pass | Pass |

The sample covers all 11 indexed listings. There are no Fail cells; only framefields and framefields-cloud carry a Snyk Warn each, and every skill passes the Gen Agent Trust Hub and Socket. The optional cloud render and AI gateway involve network calls, so review those paths before production use.

## Limitations

- Snapshot data, verified 2026-12-21: 749 combined installs across 11 indexed listings; 536 GitHub stars; Apache-2.0 license; last pushed 2026-12-12. Counts drift over time.
- The four gitframes listings (8 installs each) have no counterpart in the current plugins/framefields tree; they appear to be legacy names for the framefields skills.
- Rendering requires Node.js 22 or later and native WebGPU; CPU-only rendering works but is roughly 10 to 12 times slower.
- SAM 3 model weights ship under Meta's SAM License and are downloaded on first use; you must accept that license explicitly before using SAM 3 prompts.
- The AI gateway for image, video, music and voice generation needs a key at framefields.dev/dashboard and is optional.

## Related

- [Atlas Cloud Skills - Image, Video and LLM Generation](/hermes/skills/catalog/atlascloudai-atlas-cloud-skills-setup)
- [Canghe Skills - AI Content Generation Suite Setup](/hermes/skills/catalog/canghe-skills-setup)
- [earshot - Sound Effects for Coding Agents](/hermes/skills/catalog/earshot-setup)
- [iart JavaScript Animation Skills - Code-Drawn Motion](/hermes/skills/catalog/iart-javascript-animation-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `npx framefields init my-film --install` first; it is non-interactive and never overwrites existing files.
- Use `npx framefields list` and `npx framefields add <component>` to pull ready-made components instead of building from scratch.
- For long films, split the render into chunks; framefields-render documents chunked rendering and video QA.
- Set `FRAMEFIELDS_API_KEY` only if you use the AI gateway; copy .env.example to .env in an initialized project.
- On a machine without a GPU, set the backend or rely on the CPU fallback for CI test frames before paying for cloud renders.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
