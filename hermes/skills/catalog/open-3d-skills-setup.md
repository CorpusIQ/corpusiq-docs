---
title: "Open 3D Skills - 3D and Animated Website Skills Setup"
description: "moh4696/open-3d-skills: 6,212 combined installs across 9 indexed listings, nine skills for building 3D and animated websites in three.js."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/open-3d-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "three.js", "3d web", "animation"]
---

# Open 3D Skills - Setup Guide

**Source:** [moh4696/open-3d-skills](https://www.skills.sh/moh4696/open-3d-skills) via skills.sh - 6,212 combined installs across 9 indexed listings; first seen 2026-12-04

**GitHub:** [moh4696/open-3d-skills](https://github.com/moh4696/open-3d-skills), 672 stars, MIT license, branch main, last pushed 2026-11-30, not archived. 9 SKILL.md files under `skills/<name>/`, plus Claude Code, Codex, Cursor and Gemini plugin manifests and an `install.sh` shell installer.

**Category:** Creative Engineering - three.js 3D scenes, scroll-driven films, and animated web experiences built from code.

**Quality Tier:** 🟡 Yellow. 9 of 9 skills sampled: 24 Pass, 3 Warn, 0 Fail verdicts across the three scanners. Snyk returned Warn on threejs-scene, frame-capture, and render-reel.

open-3d-skills is a collection of nine agent skills for building 3D and animated websites from code. Each skill is a plain folder with a SKILL.md plus supporting scripts or assets, installed through `npx skills` or a shell installer, and loadable by Claude Code, Codex, Cursor, Gemini CLI and OpenCode. The techniques span real-time three.js scenes, scroll-scrubbed film sections, transparent video that plays in Safari, characters that follow the cursor, exploded-view machine explainers, AI asset planning, and headless-browser QA with 60 fps recording.

The skills were each used to build a real site before shipping, and the scripts ran on real footage. Five of the nine need no image or video generation service; the other four describe what a model must be able to do and how to check its output.

## Installation

```bash
# Add all nine skills (skills.sh form)
npx skills add Moh4696/open-3d-skills

# All skills, every agent, no questions
npx skills add Moh4696/open-3d-skills -g -y

# Just one skill
npx skills add Moh4696/open-3d-skills --skill threejs-scene

# Or the shell installer, which links all nine for every coding agent it finds
curl -fsSL https://raw.githubusercontent.com/Moh4696/open-3d-skills/main/install.sh | bash
```

The repo uses `Moh4696` (capital M) in install commands while skills.sh lists it as `moh4696`; both resolve.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| threejs-scene | 832 | Real-time three.js scenes from code: procedural geometry, sky, lighting, and a 60 fps starter. |
| exploded-view | 821 | Interactive 3D explainers with staged explode, x-ray, section cuts, and part labels. |
| site-check | 774 | Headless Chromium and WebKit QA at three widths: frame time, errors, overflow, reduced motion. |
| frame-capture | 772 | Frame-exact 60 fps MP4 recording and side-by-side comparison of animated pages. |
| scroll-film | 739 | Scroll-scrubbed film sections that play pre-rendered clips one frame at a time. |
| motion-assets | 728 | Plan and generate AI images and video clips with prompts and cost approved up front. |
| cursor-rig | 712 | A painted character whose head follows the cursor, with live blinks, no 3D model. |
| alpha-cutout | 712 | Transparent web-ready video by keying clips shot on a flat chroma plate. |
| render-reel | 122 | Short 3D-in-process product reels that cut one model through render looks. |

This table lists all nine skills in the repository, sorted by skills.sh installs.

## Why This Matters for Hermes Agents

For a Hermes agent the immediate value is QA and output. site-check shoots every state of a 3D or animated page in real Chromium and WebKit before it ships, catching blank WebGL canvases, horizontal overflow and reduced-motion regressions - exactly the verification a Hermes session should run before declaring a page done. frame-capture records the result as a smooth 60 fps MP4 on a virtual clock, producing demo clips and before-and-after comparisons without a stuttering screen capture. threejs-scene and exploded-view build real-time scenes from code alone, so no model files or textures have to be sourced. Every skill is a plain Markdown contract the agent can read before acting, the scripts need only Python 3.9+, Playwright and ffmpeg, and nothing installs behind your back or stores API keys.

## Usage

| You say | What happens |
|---|---|
| "Build a three.js hero for this product" | threejs-scene constructs the scene from code with sky, shadows and a 60 fps starter. |
| "Show me how this machine works" | exploded-view builds a staged exploded view with labels and section cuts. |
| "Check my 3D page on mobile and Safari" | site-check runs headless Chromium and WebKit at three widths and reports frame time and errors. |
| "Record this scene as a smooth video" | frame-capture records a frame-exact 60 fps MP4 or a side-by-side comparison. |
| "Turn this clip into transparent video" | alpha-cutout keys the plate and emits stacked-alpha MP4 or VP9 alpha WebM. |

## Verification

```bash
# Confirm a skill landed from the shell installer
ls ~/.open-3d-skills/skills

# Fetch the raw SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/Moh4696/open-3d-skills/main/skills/threejs-scene/SKILL.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| threejs-scene | Pass | Pass | Warn |
| exploded-view | Pass | Pass | Pass |
| site-check | Pass | Pass | Pass |
| frame-capture | Pass | Pass | Warn |
| scroll-film | Pass | Pass | Pass |
| motion-assets | Pass | Pass | Pass |
| cursor-rig | Pass | Pass | Pass |
| alpha-cutout | Pass | Pass | Pass |
| render-reel | Pass | Pass | Warn |

Of the 27 sampled cells, 24 are Pass, 3 are Warn, and 0 are Fail, so review threejs-scene, frame-capture, and render-reel before enabling them.

## Limitations

- Snapshot data, verified 2026-12-04: 6,212 combined installs across 9 indexed listings; 672 GitHub stars; MIT license; last pushed 2026-11-30. Counts drift over time.
- The scripts need Python 3.9+ with Playwright, Pillow, NumPy and OpenCV, plus ffmpeg on PATH; `npx skills` needs Node 22.20+.
- Four skills (motion-assets, alpha-cutout, cursor-rig, scroll-film) require an external image or video generation service; the other five run with none.
- Three of the nine skills carry a Warn verdict (threejs-scene, frame-capture, render-reel), all from Snyk; no skill carries a Fail.

## Related

- [Anatomy Skill - Isometric SVG Explainer Setup](/hermes/skills/catalog/anatomy-skill-setup) - isometric SVG explainer figures, a complement the open-3d-skills README lists.
- [Cinematic Skill - Code-Built Film Production Setup](/hermes/skills/catalog/cinematic-film-setup) - cinematic films built from code by the same author.
- [Awesome Hermes Agent Ecosystem - Comprehensive Ecosystem](/hermes/skills/catalog/awesome-hermes-agent-ecosystem-setup) - the broader Hermes skills ecosystem this plugs into.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install all nine at once with `npx skills add Moh4696/open-3d-skills -g -y`, then pull single skills later with `--skill <name>`.
- Run site-check before publishing any 3D or animated page; it catches blank WebGL canvases and mobile overflow that a screenshot misses.
- Install Playwright's Chromium and WebKit plus ffmpeg before using frame-capture or site-check, or the scripts fail at run time.
- The repo spells the author `Moh4696` in install commands but skills.sh lists it lowercase `moh4696`; both resolve.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
