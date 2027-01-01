---
title: "Pro 3D Animator - Setup Guide"
description: "matinsizen/ai-3d-animator-skill: 0.1K combined installs across 1 listing; Three.js and Blender 3D animation agent skill with 14 art styles."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/matinsizen-ai-3d-animator-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "3d animation", "threejs", "blender"]
---

# Pro 3D Animator - Setup Guide

**Source:** [matinsizen/ai-3d-animator-skill](https://www.skills.sh/matinsizen/ai-3d-animator-skill) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 31, 2026 (evening sweep)
**GitHub:** 131 stars, MIT license, `main` branch, last pushed 2026-12-17, a single skill at the repo-root `SKILL.md` plus 7 reference documents, 2 production templates, 5 example models and live GitHub Pages demos, 54 files.
**Category:** 3D modeling and animation (Three.js and Blender)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

matinsizen/ai-3d-animator-skill (Pro 3D Animator) turns any LLM that can read files into a 3D artist and animator. One structured knowledge package (SKILL.md plus 7 reference documents, 2 production templates and 5 fully-built example models) encodes a studio pipeline from client intake through art direction, storyboarding, building, animation with the 12 principles, sound design, a QA gate and delivery.

It ships two production paths: Path A (Three.js) for interactive and looping web scenes, and Path B (headless Blender) for photoreal MP4 renders, plus 14 complete art-style bibles and a library of rigged example models (human, cat, jet, robot, car) in both pipelines. The live GitHub Pages demo gallery shows real output rendered headlessly from the shipped templates.

## Installation

```bash
git clone https://github.com/matinsizen/ai-3d-animator-skill.git ~/.claude/skills/pro-3d-animator
```

For any other agent, copy the repository folder into the agent's workspace and tell it to read SKILL.md. The skill itself has no dependencies. Path B needs Blender 3.6+, and headless Path A video needs Node plus Playwright. The skills.sh listing uses `npx skills add matinsizen/ai-3d-animator-skill` (from the listing).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pro-3d-animator | 145 | Turns an LLM into a 3D artist and animator: Three.js and Blender pipelines, 14 art styles, 5 rigged example models, 12 animation principles and synthesized sound design. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Procedural 3D is a domain where generic LLM output is famously bad: gray cubes, linear easing, no anticipation or squash and stretch. This skill encodes the discipline (timing charts, an easing library with when-to-use rules, volume-preserving squash, the anticipation-action-settle trio) so an agent produces film-grade motion instead of the default.

The two-path design matters because the deliverable determines the toolchain: interactive loops and web scenes run in a browser with no Blender install, while photoreal MP4s need headless Blender. The templates run as-is, and the 5 example models give an agent a working starting point to remix rather than build from zero.

The QA gate and anti-pattern audit (11 checks that catch AI-looking motion) keep the agent honest before delivery, and the style-bible approach turns "make it look good" into a real system of palette, geometry laws, material values, light and motion rather than vibes.

## Usage

| You say | What happens |
|---|---|
| "Make a 3D animation of a jet flying at sunset, 10 seconds, low-poly" | Runs intake, picks a style, then animates and renders through the chosen pipeline. |
| "Animate a character with a proper walk cycle" | Loads the rigged human example and the 12-principles recipes. |
| "Render a headless MP4 from the Three.js demo" | Runs Path A with render-frames.mjs and assembles with ffmpeg. |
| "Render a photoreal car turntable in Blender" | Runs Path B with blender-car.py in drive mode. |
| "Add sound design to my animation" | Uses the sound-design reference and the synthesized SFX kit. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/matinsizen/ai-3d-animator-skill/main/SKILL.md | head -8
```

After installing, confirm SKILL.md is present at the repo root and read references/intake.md for the exact intake questions and defaults matrix.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pro-3d-animator | Pass | Pass | Pass |

The single sampled listing carries Pass across all three scanners, with 3 Pass, 0 Warn and 0 Fail. Re-check the skills.sh page before production use.

## Limitations

- Snapshot data, verified 2026-12-31: 145 combined installs across 1 indexed listing; 131 GitHub stars; MIT; last pushed 2026-12-17. Counts drift over time.
- It is a single skill, not a suite; photoreal Path B requires Blender 3.6+, and headless Path A video requires Node plus Playwright.
- The skill targets browser and Blender output only; Unity and Godot pipeline paths are listed in the README as future contributions.
- Install counts are modest relative to the 131 stars, so treat adoption as early.
- The example models and demos are procedural, so they cover a specific stylistic range rather than arbitrary asset import.

## Related

- [Claude Blender Skills - Cinematic Animation Setup](/hermes/skills/catalog/mromidev-claude-blender-skills-setup)
- [OpenVibeModel - Blender Character Modeling Skills Setup](/hermes/skills/catalog/somiona-openvibemodel-setup)
- [Three.js Skills - WebGL Design and Game Development Setup](/hermes/skills/catalog/softwareinfocus-threejs-skills-setup)
- [Three.js Skills (Emiliodominguez) - Web 3D Agent Suite Setup](/hermes/skills/catalog/emiliodominguez-threejs-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start from an example model (human, cat, jet, robot, car) and remix rather than building a rig from zero.
- Choose the pipeline by deliverable: Path A (Three.js) for web and loops, Path B (Blender) for photoreal MP4s.
- Enforce one of the 14 style bibles instead of improvising palette and materials.
- Run the QA checklist and anti-pattern audit before delivery to catch AI-looking motion.
- The demos accept URL params (?res, ?fps, ?secs, ?mode) for deterministic headless frames.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
