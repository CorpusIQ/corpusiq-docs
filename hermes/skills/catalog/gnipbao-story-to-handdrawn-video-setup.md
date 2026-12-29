---
title: "Story to Hand-Drawn Video - AI Animation Skill Setup"
description: "gnipbao/story-to-handdrawn-video: 0.2K combined installs across 1 listing; converts Chinese story copy into a hand-drawn diary-comic animation."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gnipbao-story-to-handdrawn-video-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "hand-drawn animation", "remotion", "video generation"]
---

# Story to Hand-Drawn Video - Setup Guide

**Source:** [gnipbao/story-to-handdrawn-video](https://www.skills.sh/gnipbao/story-to-handdrawn-video) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 2,649 stars, MIT license, `main` branch, last pushed 2026-09-22, SKILL.md under `skill-package/story-to-handdrawn-video/SKILL.md` with scripts and references, 433 files.
**Category:** Hand-drawn animation video generation (Remotion, story to silent MP4)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Story to Hand-Drawn Video turns Chinese story copy or ordered local images into a silent 3:4 hand-drawn diary-comic animation with Remotion. An agent drives the whole pipeline in natural language: storyboarding, illustration generation, asset processing and rendering, with the default workflow drawing exact handwritten captions together with the art, then revealing text, derived grayscale and color.

The skill ships 327 built-in style assets (297 style recipes and 30 theme palettes), a curated 30-style menu across 11 categories, and automatic reference-image style analysis with optional private reuse. The default is a locked colored-pencil diary style when no other style is requested. Output is a silent H.264 MP4 ready for voiceover and music in post.

## Installation

The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add gnipbao/story-to-handdrawn-video`. Install the Remotion renderer first:

```bash
git clone https://github.com/gnipbao/story-to-handdrawn-video.git
cd story-to-handdrawn-video
npm ci
npm run check
```

Then copy the skill into the agent's skills directory:

```bash
cp -R skill-package/story-to-handdrawn-video ~/.codex/skills/
cp -R skill-package/story-to-handdrawn-video ~/.claude/skills/
cp -R skill-package/story-to-handdrawn-video ~/.agents/skills/
```

When running outside the renderer project, set the project location:

```bash
export STORY_VIDEO_PROJECT=/absolute/path/to/story-to-handdrawn-video
```

Requirements: Node.js 20+, Python 3.10+, FFmpeg (with `ffprobe`), npm, and a compatible browser. Generating new artwork also needs an image-generation tool available to the agent.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| story-to-handdrawn-video | 179 | Convert Chinese stories or ordered images into silent hand-drawn Remotion videos with 327 style assets. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

This skill is a full render pipeline compressed into a portable skill folder, and it demonstrates a clean division of labor worth copying: the agent understands the story and the style, the local scripts derive assets from confirmed master pages, and Remotion plays the layers out to video. A Hermes agent can drive the creative decisions while the deterministic parts stay in code.

The style system is the standout. A machine-readable library of 297 recipes and 30 palettes, a curated 30-style menu, and reference-image analysis that saves a private style for reuse mean an agent can hold a consistent visual grammar across a whole project instead of regenerating it per shot.

The honesty about limits is also a model: the layered reveal derives grayscale from the final color image rather than simulating brush strokes, and page-flip mode preserves the original page unchanged. Knowing what a technique does not do is exactly the information an agent needs to pick the right mode.

## Usage

| You say | What happens |
|---|---|
| "Turn this story into a hand-drawn animation, preview first" | Loads the skill and plans storyboards, master pages and a preview render. |
| "Use HS-128 for this story" | Loads the skill and applies the watercolor style recipe to the storyboard. |
| "Make a page-flip video from these images" | Loads the skill and imports the ordered images with the page-flip transition. |
| "Analyze this reference image's style" | Loads the skill and derives line, shape, color and material for new shots. |
| "Save that style as travel-watercolor" | Loads the skill and stores the private style under `.story-video/styles/`. |
| "Render the finished video" | Loads the skill and exports the silent 1080x1440 MP4. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/gnipbao/story-to-handdrawn-video/main/skill-package/story-to-handdrawn-video/SKILL.md | head -8
```

After installing the renderer, confirm the style catalog loads:

```bash
python3 scripts/run_story_video.py --list-styles
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| story-to-handdrawn-video | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listing, with 3 Pass, 0 Warn and 0 Fail across the three scanners. There is no other listing to review.

## Limitations

- Snapshot data, verified 2026-12-28: 179 combined installs across 1 indexed listing; 2,649 GitHub stars; MIT; last pushed 2026-09-22. Counts drift over time.
- The skill targets Chinese story copy by default; output is a silent MP4 picture track, with voiceover and music added in post.
- New artwork still requires an image-generation tool available to the agent; the local scripts do not generate images themselves.
- Layered mode derives grayscale from the final color image, and page-flip mode preserves the whole page; neither simulates hand-drawn brush strokes.

## Related

- [Stickman Video Director - AI Animation Skill Setup](/hermes/skills/catalog/doorlessai-stickman-video-director-setup)
- [Xiaohei Illustrations - Chinese Article Image Skill Setup](/hermes/skills/catalog/xiaohei-illustrations-setup)
- [Brag - Launch Video Skill for Agents](/hermes/skills/catalog/brag-launch-video-setup)
- [PixVerse Skills - Image and Video Generation Setup](/hermes/skills/catalog/pixverseai-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for a preview first; the `--mode preview` output is 720x960, and the full render is 1080x1440.
- Preserve the colored-pencil diary default when no other style is requested.
- Specify a style by built-in ID (HS-001 to HS-277) or palette (C-01 to C-30) to hold a consistent look.
- Check the Chinese captions and character continuity on every master page before importing.
- Save a reference-derived style with a name so you can reuse it later via `custom:<id>`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
