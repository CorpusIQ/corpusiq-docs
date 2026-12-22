---
title: "Claude Image Generation Skills Setup"
description: "hassancs91/claude-image-generation: 0.2K combined installs across 8 listings; connect Claude to image generation from code-based design to diffusion."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/hassancs91-claude-image-generation-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "image generation", "storybook", "three.js", "diffusion"]
---

# Claude Image Generation Skills - Setup Guide

**Source:** [hassancs91/claude-image-generation](https://www.skills.sh/hassancs91/claude-image-generation) via skills.sh - 0.2K combined installs across 8 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 132 stars, MIT license, `main` branch, last pushed 2026-08-18, 8 skills in `.claude/skills/` (165 files).
**Category:** Image generation / storybook pipeline agent skills
**Quality Tier:** 🟠 Orange. 8 of 8 sampled skills, 3 scanners each: 20 Pass, 3 Warn, 1 Fail.

Claude Image Generation connects Claude to image generation in three levels, then composes them into an application. Level 1 (indexed as prompt-to-design) is a zero-cost, code-based design engine built on Pillow and numpy. Level 2 (3d-image-renderer) builds a real Three.js scene and captures one frame headlessly. Level 3 (cf-image) is a hosted diffusion model on Cloudflare Workers AI. Levels 1 and 2 never touch an image model, so they are free, deterministic and exact on text and geometry.

On top of the three generators sits the AI Storybook pipeline: five skills that turn a plain-English story into an illustrated, narrated, self-contained HTML book, with one image and one narration clip per scene. The through-line is that Claude does the prompt engineering and orchestration, runs the right tool, verifies the result and hands back a file, rather than passing a raw prompt through an API.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add hassancs91/claude-image-generation
```

Opening the folder in Claude Code picks the skills up automatically. The dependencies are:

```bash
pip install pillow numpy requests python-dotenv
cp .env.example .env
cp .mcp.json.example .mcp.json
```

Level 2 runs its own `scripts/setup.sh` on first use to install npm dependencies and drop in the prebuilt WebGL binary.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| prompt-to-design | 39 | Level 1 code-based design engine: PNGs from gradients, mesh fields, glow, grain, shapes and real typography, with no image model. |
| cf-image | 33 | Level 3 diffusion model on Cloudflare Workers AI (flux-1-schnell); Claude expands the prompt and runs the bundled script. |
| story-illustrator | 30 | One consistent image per story scene using cascading reference images, through the Fal API. |
| 3d-image-renderer | 29 | Level 2 real Three.js 3D scene rendered to one frame headlessly, with no image model. |
| story-narrator | 27 | One expressive narration MP3 per scene via the ElevenLabs MCP text-to-speech. |
| scene-splitter | 27 | Splits a plain English story into numbered scenes for the storybook pipeline. |
| storybook-pipeline | 25 | Orchestrates the four storybook skills end to end into one self-contained HTML book. |
| story-html-publisher | 24 | Consolidates scenes, images and audio into one self-contained, offline HTML storybook. |

No indexed listings fall below the threshold; all 8 appear above.

## Why This Matters for Hermes Agents

The three levels are a useful calibration tool: the same prompt rendered three ways shows exactly where a diffusion model earns its cost and where deterministic code is the better call. For an agent that generates marketing assets, thumbnails or covers, knowing that crisp text and geometry should go through code rather than a model is a real cost and quality lever.

The storybook pipeline is the more transferable pattern. It chains five skills with a locked filename convention so every image and audio clip pairs by scene index, and it preserves an approval gate before money is spent on Fal or ElevenLabs. That is skills composed into a product, not a pile of unrelated commands.

The character-continuity approach is also worth studying: the illustrator extracts a visual bible and cascades reference images so a character stays stable across scenes, which is the hardest part of any multi-image generation task.

## Usage

| You say | What happens |
|---|---|
| "Make a synthwave poster with chrome title NEON HORIZON" | prompt-to-design draws the poster with math and typography, no image model. |
| "Render a pair of headphones, Apple-light style" | 3d-image-renderer builds a Three.js scene and captures one frame headlessly. |
| "Generate a thumbnail for my AI video" | cf-image expands the request into a prompt and runs the Cloudflare flux model. |
| "Split this story into scenes" | scene-splitter produces a {slug}_scenes.json spine for the pipeline. |
| "Illustrate this story consistently" | story-illustrator generates one reference image per character and location, then one per scene. |
| "Narrate this story" | story-narrator generates one expressive MP3 per scene via ElevenLabs. |
| "Make a storybook from stories/my-story.md" | storybook-pipeline runs all four steps and hands back one self-contained HTML file. |

## Verification

Confirm the pipeline orchestrator and the Level 1 skill exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/hassancs91/claude-image-generation/main/.claude/skills/storybook-pipeline/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/hassancs91/claude-image-generation/main/.claude/skills/level-1-image-generator/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| prompt-to-design | Pass | Pass | Pass |
| cf-image | Pass | Pass | Pass |
| story-illustrator | Pass | Pass | Pass |
| 3d-image-renderer | Fail | Warn | Pass |
| story-narrator | Pass | Pass | Pass |
| scene-splitter | Pass | Pass | Pass |
| storybook-pipeline | Pass | Pass | Warn |
| story-html-publisher | Pass | Warn | Pass |

The sample covers 8 of 8 listings. 3d-image-renderer carries a Gen Agent Trust Hub Fail and a Socket Warn, story-html-publisher carries a Socket Warn, and storybook-pipeline carries a Snyk Warn. Level 2 runs Node and a prebuilt WebGL binary headlessly, so review it before first use.

## Limitations

- Snapshot data, verified 2026-12-22: 234 combined installs across 8 indexed listings; 132 GitHub stars; MIT license; last pushed 2026-08-18. Counts drift over time.
- The three generator listings are named prompt-to-design, 3d-image-renderer and cf-image, but their skill folders are level-1, level-2 and level-3 image-generator respectively.
- Levels 1 and 2 need no API keys; Level 3 needs Cloudflare keys, story-illustrator needs a Fal key, and story-narrator needs ElevenLabs.
- The bundled fonts are not MIT; each is under the SIL Open Font License 1.1 with its own license file.
- The repo is framed for Claude Code, and the storybook pipeline assumes its `.claude/skills/` folder layout.

## Related

- [PPT Agent Skills - Code-Driven Presentation Generation Setup](/hermes/skills/catalog/sunbigfly-ppt-agent-skills-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Claude Code Game Studios - Game Dev Agent Suite Setup](/hermes/skills/catalog/donchitos-game-studios-setup)
- [MayStudios Claude Skills - UE5, llama.cpp and OpenCode](/hermes/skills/catalog/maystudios-unreal-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Route typographic or geometric work to prompt-to-design and 3d-image-renderer first; they are free and deterministic.
- Keep keys only in `.env` and `.mcp.json`, both gitignored; rotate at the provider if a token ever lands in a commit.
- Enable the "with QA" flag on the pipeline to run the illustrator's vision-QA pass before accepting images.
- Use the locked `{slug}_*` filename convention; it is what makes images and audio pair by scene index.
- Review the scene, character bible and narration script before generation; the pipeline preserves an approval gate before money is spent.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
