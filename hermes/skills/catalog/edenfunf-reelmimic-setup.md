---
title: "ReelMimic - AI Video Style Cloning Skills Setup"
description: "edenfunf/reelmimic: 1.2K combined installs across 9 listings; 2D animation skills that rebuild a reference video's pacing, shots and transitions."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/edenfunf-reelmimic-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "ai video", "2d animation", "style cloning"]
---

# ReelMimic - Setup Guide

**Source:** [edenfunf/reelmimic](https://www.skills.sh/edenfunf/reelmimic) via skills.sh - 1.2K combined installs across 9 indexed listings; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 2,110 stars, MIT license, `main` branch, last pushed 2026-11-21, one style per `.claude/skills/<skill>/SKILL.md`, 1,239 files.
**Category:** AI video generation and 2D animation style cloning
**Quality Tier:** 🟡 Yellow. 9 of 9 sampled skills, 3 scanners each: 13 Pass, 14 Warn, 0 Fail.

ReelMimic is an open-source AI video style-cloning tool for 2D animation, made by Claude Code or Codex agents. Give it a reference video (a file, a phone recording or a YouTube link) and a one-line brief, and it takes the reference apart to measure its shot lengths, transitions, framing and colors, then rebuilds a new original animation in the same style. It learns technique, not footage: the reference's characters and assets are never reused.

The repository ships nine skills, one per animation style plus a router and a media helper: paper-cutout, anime-cel, video-clone, crayon-storybook, pixel-art, painted-animation, whiteboard, blender-product-film and ffmpeg. It runs on your own machine with Node 22.18+, Python 3.10+, FFmpeg, Chrome and a logged-in Claude Code or Codex, and it splits production across up to six agents with per-shot review.

## Installation

The README carries no `npx skills add` line; it installs as a local app that Claude Code and Codex pick up directly. The skills.sh listing command is:

```bash
npx skills add edenfunf/reelmimic
```

The README install path is:

```bash
git clone https://github.com/edenfunf/reelmimic.git && cd reelmimic
./install.sh
./start.sh
```

Then open http://localhost:4318. On Windows, double-click `install.bat` and `start.bat`. The install script checks the setup and reports anything missing; re-run the check any time with `cd app && npm run doctor`. Claude Code picks up the skills in the repo on its own, and Codex reads `AGENTS.md`, so there is nothing else to set up. Optional API keys for voices and stock media go in `~/.reelmimic/secrets.json`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| paper-cutout | 191 | Handmade paper cut-out and stop-motion animation with jointed paper puppets moving in 12 fps steps. |
| anime-cel | 155 | Japanese TV-anime style animation with cel-shaded characters, painted skies and anime subtitles. |
| video-clone | 131 | The style-cloning router that breaks down a reference video and hands the rebuild to the matching style skill. |
| crayon-storybook | 129 | Warm children's picture-book animation drawn in crayon, colored pencil and pastel on cream paper. |
| pixel-art | 124 | Modern pixel-art animation with indie-game looks, limited palettes and dithered lighting. |
| painted-animation | 123 | Hand-painted watercolor and ink cartoon animation starring Clawd or any character. |
| whiteboard | 115 | Hand-drawn whiteboard and sketch-note explainer animation with a marker hand that draws itself. |
| blender-product-film | 114 | Premium 3D product films rendered in Blender with studio lighting and crisp 2D titles. |
| ffmpeg | 98 | Video and audio processing for format conversion, resizing, compression and asset prep. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

Style cloning is a tempting but hard task: an agent that just re-renders a reference produces something derivative, while one that invents from nothing drifts off-style. ReelMimic splits the difference with a deterministic pipeline, measuring shot count, shot lengths, BPM, transitions, framing and camera moves before any frame is drawn.

The multi-agent review loop is the part worth borrowing. Each finished shot goes to a different agent for review, so nobody grades their own work, and every fix needs before-and-after screenshots. That is a concrete pattern for keeping an autonomous video pipeline honest.

For Hermes builders, the suite is also a clean example of a router-plus-specialists layout: one `video-clone` skill classifies the reference and delegates to a style skill, while `ffmpeg` covers the media plumbing. New styles are single Markdown files, so extending the system does not mean touching code.

## Usage

| You say | What happens |
|---|---|
| "Make a video in the style of this reference" | Loads video-clone, breaks down the reference and routes the rebuild to the matching style skill. |
| "Make a paper cut-out kids' story about a lost cat" | Loads paper-cutout and renders a stop-motion style animation with paper puppets. |
| "Turn my product photo into a premium 3D film" | Loads blender-product-film and renders a studio-lit product film in Blender. |
| "Make an anime-style music video" | Loads anime-cel and builds a cel-shaded animation synced to the track. |
| "Draw a whiteboard explainer for our pricing" | Loads whiteboard and renders a hand-drawn doodle explainer. |
| "Convert this GIF to MP4 and resize it" | Loads ffmpeg and returns the conversion and resize commands. |

## Verification

Confirm the router skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/edenfunf/reelmimic/main/.claude/skills/video-clone/SKILL.md | head -8
```

After running `./install.sh`, open http://localhost:4318 and confirm the setup check reports no missing tools.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| paper-cutout | Pass | Warn | Pass |
| anime-cel | Warn | Warn | Pass |
| video-clone | Warn | Warn | Warn |
| crayon-storybook | Pass | Warn | Pass |
| pixel-art | Pass | Warn | Pass |
| painted-animation | Pass | Warn | Warn |
| whiteboard | Warn | Warn | Warn |
| blender-product-film | Pass | Warn | Pass |
| ffmpeg | Pass | Pass | Pass |

The sample covers all 9 indexed listings, with 13 Pass, 14 Warn and 0 Fail across the three scanners. There are no Fail cells, but Warn cells are spread across Gen Agent Trust Hub and Socket, with three skills (video-clone, whiteboard and painted-animation) warning on both. The Snyk column is clean except video-clone, painted-animation and whiteboard.

## Limitations

- Snapshot data, verified 2026-12-27: 1,180 combined installs across 9 indexed listings; 2,110 GitHub stars; MIT; last pushed 2026-11-21. Counts drift over time.
- Star and fork counts were reset to zero on October 20, 2026 when the repo was briefly made private; the project is still maintained.
- It only makes 2D animation, not live-action edits or realistic video, and never reuses the reference's footage or characters.
- Rendering needs a local stack: Node 22.18+, Python 3.10+, FFmpeg and Chrome, plus a logged-in Claude Code or Codex.
- The README installs via `./install.sh` and a local web app, not the skills CLI, so the `npx skills add` listing command is not the documented path.

## Related

- [Claude Reel Editor - Branded Reel Cutdown Setup](/hermes/skills/catalog/nicolapocock-claude-reel-editor-setup)
- [DansUGC ReelClaw - UGC Reel Production Setup](/hermes/skills/catalog/dansugc-reelclaw-setup)
- [Ootto Content Skills - Instagram Reels Factory Setup](/hermes/skills/catalog/ootto-content-skills-setup)
- [Remotion Ads - Instagram Reels and Carousel Ad Setup](/hermes/skills/catalog/maartenlouis-remotion-ads-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Give it a reference and a one-line description; it works best when the description names the subject, not the style.
- Approve the storyboard and style frames before production starts, since the plan is the last cheap checkpoint.
- Keep the reference's footage out of scope: ReelMimic clones technique, so bring your own characters and assets.
- Add optional voice and stock-media keys only when a job needs them; Openverse works without a key.
- Re-run `cd app && npm run doctor` whenever a render fails to catch missing tools early.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
