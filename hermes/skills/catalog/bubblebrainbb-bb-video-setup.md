---
title: "BB Video - Code-Made Explainer and Promo Skill Setup"
description: "bubblebrainbb/bb-video: 0.3K combined installs across 2 listings; makes narrated explainers and product promos in pure code across 49 visual styles."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bubblebrainbb-bb-video-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "video", "code-made video", "explainer"]
---

# BB Video - Setup Guide

**Source:** [bubblebrainbb/bb-video](https://www.skills.sh/bubblebrainbb/bb-video) via skills.sh - 0.3K combined installs across 2 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 329 stars, MIT license, `main` branch, last pushed 2026-12-22, one skill folder under `skills/bb-video/` with `styles/`, `promo/` and `explainer/` subfolders plus an `examples/` gallery, 507 files.
**Category:** Code-made video generation: narrated explainers and beat-synced promos.
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 3 Pass, 3 Warn, 0 Fail.

BB Video is an agent skill that makes videos in pure code: no editing app and no stock footage. The user picks the style, and the agent handles narration, storyboard, voice, music, sound, layout and the self-checks. Output is an mp4 in 16:9 or 9:16, rendered frame by frame in headless Chrome and encoded with ffmpeg.

The skill spans 49 visual styles across five families: hand-drawn and painted, paper and craft, print and graphic, retro film and cartoons, and 3D and diagrams. Explainers cover phenomena, walkthroughs and historical stories; promos research a given URL and build a beat-driven ad from the product's real UI and brand colors. Chinese and English are fully tuned, and every frame is a pure function of time, so renders are deterministic and parallel.

## Installation

```bash
npx skills add BubbleBrainBB/BB-Video
npx skills add BubbleBrainBB/BB-Video --skill bb-video -a claude-code -g
```

The first command picks interactively; the second installs the bb-video skill globally for Claude Code. To copy by hand, clone the repo and copy the folder into your skills directory. There are no npm dependencies, but rendering needs Node.js 18+, Chrome or Chromium, ffmpeg on your PATH, and Python 3 with edge-tts for the voiceover.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bb-video | 264 | Make narrated explainers and beat-synced promos in pure code across 49 visual styles. |
| explainer-video | 1 | Narrated explainer videos; no standalone SKILL.md in the current tree, the capability lives in the bb-video skill's explainer guide. |

Every indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Video is usually the medium an agent cannot reach without an editing app or a stock library. BB Video removes both: the agent writes narration and a storyboard, then voices, draws and renders the frames as pure functions of time, so it can inspect any moment as a still before committing to a full render.

The self-checking is the part that transfers beyond video. A lint pass runs before rendering and reports overlaps, unreadable text, off-frame elements and facts not in the source, and a frame pass after rendering reports jumps, one-frame flashes and dead air. That before-and-after check discipline is worth copying into any generated artifact pipeline.

For builders, the promo mode is a concrete differentiator: it researches a live URL, captures the real UI, and builds the ad from the product's actual brand colors, which is far more useful than a generic motion template.

## Usage

| You say | What happens |
|---|---|
| "Make a whiteboard explainer: why is the sky blue?" | The agent writes facts, narration and a storyboard, then voices, draws and renders the mp4. |
| "Turn this geometry problem into a walkthrough video" | Renders a problem walkthrough with screenshots of the problem and step-by-step narration. |
| "Make a launch video for https://example.com, 16:9 and 9:16" | Researches the site, captures its UI and builds a beat-driven promo in both aspect ratios. |
| "Tell the story of Liu Bang as a shadow-puppet video" | Renders the historical story in the shadow style with character voices. |
| "Tell a historical anecdote as a chat-log video" | Renders the story as a messaging-app conversation. |

## Verification

Confirm the skill file and the explainer guide exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/BubbleBrainBB/BB-Video/main/skills/bb-video/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/BubbleBrainBB/BB-Video/main/skills/bb-video/explainer/GUIDE.md | head -12
```

After installing, check the requirements before the first run: Node.js 18+, Chrome, ffmpeg on your PATH, and `pip install edge-tts`. Output lands in `videos/<name>/out/`, and `videos/<name>/index.html` opens in a browser to preview and scrub.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bb-video | Pass | Pass | Warn |
| explainer-video | Pass | Warn | Warn |

Both indexed listings were sampled: 3 Pass, 3 Warn and 0 Fail across the three scanners. The Warn cells flag Snyk for bb-video and both Socket and Snyk for explainer-video.

## Limitations

- Snapshot data, verified 2026-12-24: 265 combined installs across 2 indexed listings; 329 GitHub stars; MIT; last pushed 2026-12-22. Counts drift over time.
- Narration text is sent to Microsoft's online speech service (that is how edge-tts works); do not put confidential material in the narration.
- Rendering needs Node.js 18+, Chrome or Chromium, ffmpeg and Python 3 with edge-tts, so it is heavier than a text-only skill.
- The explainer-video listing has no standalone SKILL.md in the current tree; its capability is documented inside the bb-video skill's explainer guide.
- `render.mjs` runs a project's `index.html` in headless Chrome with local file access, so render only projects you or your agent made.

## Related

- [Explainer Video Skills - Script to Render Setup](/hermes/skills/catalog/explainer-video-skills-setup)
- [Product Launch Motion - Launch Video Skill Setup](/hermes/skills/catalog/abubakrchan-product-launch-motion-setup)
- [Take One - One-Line Video Studio Skill Setup](/hermes/skills/catalog/talsiach-take-one-setup)
- [Video Shotcraft - Cinematic Product Video Skill Setup](/hermes/skills/catalog/video-shotcraft-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pick only the style; let the skill own narration, storyboard, voice, music and the checks.
- Confirm Chrome, ffmpeg and edge-tts are present before the first render to avoid a mid-run failure.
- Keep confidential material out of the narration, since edge-tts sends the text to Microsoft.
- Review the lint report before rendering and the frame report after; both catch defects a silent render would ship.
- For promos, give it the live URL so the ad uses the product's real UI and brand colors rather than a placeholder.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
