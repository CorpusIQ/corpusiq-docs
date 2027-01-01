---
title: "FavStash AI Video Editing Skills - Video Studio Setup"
description: "alisadiq-ai/favstash-ai-video-editing-skills: 1.7K combined installs; AI video editing skills for Reels, TikToks, Shorts and YouTube explainers."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/alisadiq-ai-favstash-ai-video-editing-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "ai video", "reels", "motion graphics"]
---

# FavStash AI Video Editing Skills - Setup Guide

**Source:** [alisadiq-ai/favstash-ai-video-editing-skills](https://www.skills.sh/alisadiq-ai/favstash-ai-video-editing-skills) via skills.sh - 1.7K combined installs across 18 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 227 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-27, skills nested in stage folders (`skills/<stage>/<name>/SKILL.md`) plus a local FavStash Studio web app, 457 files.
**Category:** AI video editing and generation (Reels, TikToks, Shorts, YouTube explainers, film styles, motion graphics)
**Quality Tier:** 🟡 Yellow. 18 of 18 sampled skills, 3 scanners each: 42 Pass, 12 Warn, 0 Fail.

alisadiq-ai/favstash-ai-video-editing-skills turns Claude Code or Codex into a video studio. Its 18 indexed listings (the README says 17 skills) make and post Reels, TikToks, Shorts and YouTube explainers on your own machine, with no camera, video model or stock footage required. Every frame is written as code and rendered locally with HyperFrames and FFmpeg.

The suite spans the whole creator loop: find-ideas finds proven reels to adapt, write-script drafts the hook and body, edit-video plus a style skill builds the cut, and publish-and-analyze schedules and learns from results. FavStash Studio is a localhost dashboard to watch and approve every edit, and the optional FavStash account closes the loop with scheduling, Auto DM and analytics.

## Installation

Install the skills yourself with the skills CLI, then connect FavStash:

```bash
npx skills add https://github.com/alisadiq-ai/favstash-ai-video-editing-skills
```

Add `--skill edit-video --skill film-styles` (for example) to pick individual skills. For Claude Code or Codex, the FavStash CLI connects your stash and uploads local files:

```bash
npm install -g @sketric/favstash-mcp@latest
favstash auth login
favstash setup --agent claude-code
favstash doctor
```

Use `--agent codex` for Codex. Or load the repository as a Claude plugin for one session:

```bash
claude --plugin-dir ./favstash-ai-video-editing-skills
```

The bundled one-prompt install clones the repo, installs all skills and media tools, and renders a test video.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| edit-video | 131 | Base editor for Reels, TikToks and Shorts: cut, captions, sound, motion graphics and review of the export. |
| motion-effects | 119 | Style: a library of 33 named motion effects for talking-head reels. |
| text-over-footage | 114 | Style: one short line of text over matching B-roll for jokes and observations. |
| product-motion-ads | 114 | Style: a vertical motion-graphics ad built in code from the product itself. |
| write-script | 111 | Write or critique hooks and scripts for Reels, TikToks and Shorts. |
| adaptive-glass | 111 | Style: the speaker with moving proof in footage-matched glass panels. |
| paper-grid | 110 | Style: a white paper pane with one animated UI artifact per spoken line. |
| breakout-card | 109 | Style: the speaker in a rounded card with their head breaking out and short captions. |
| find-ideas | 108 | Find what to make next: proven reels to adapt and outliers in a niche. |
| publish-and-analyze | 105 | Take an approved cut to a scheduled post and learn from the results. |
| film-styles | 91 | Style: 99 film looks drawn in code, each as a 9:16 reel or 16:9 explainer. |
| animated-explainer | 86 | Style: a fully animated reel with no camera, one hero card per spoken beat. |
| cartoon-character | 84 | Style: a lip-synced 2D cartoon character that talks, blinks and swaps poses. |
| 3d-character | 82 | Style: a cute 3D character reel with no camera and no Blender, built in Three.js. |
| clip-stream | 79 | Turn a stream, VOD or gameplay recording into vertical highlight clips. |
| blender-director | 78 | Style: direct a narrated 3D episode in Blender from a script. |

The remaining 2 indexed listings range from 1 to 48 installs.

## Why This Matters for Hermes Agents

Short-form video is easy to request and hard to do well, and the failure modes are measurable: flat captions, off-brand colours, renders nobody reviewed. This suite packages the whole creator loop as task-scoped skills, so an agent picks find-ideas, write-script, edit-video plus a style, and publish-and-analyze per job instead of improvising.

The style library is the differentiator: 99 film looks plus character, motion and on-camera styles mean an agent renders a distinct look from code rather than a generic template, with no video model and no stock footage. Everything renders locally with HyperFrames and FFmpeg, so cost is bounded by the agent plan already in use.

FavStash Studio gives a localhost dashboard to watch and approve every edit, and the optional FavStash account closes the loop with scheduling, Auto DM and analytics. All 18 indexed listings carry sampled verdicts, which is rare for a suite this size.

## Usage

| You say | What happens |
|---|---|
| "Make a 30-second reel in the Whiteboard style" | Loads film-styles with edit-video and renders a whiteboard explainer from your script. |
| "Turn these takes into a 40-second reel" | Loads edit-video to cut, caption, add sound and review the export. |
| "Make a motion ad for my app from its code" | Loads product-motion-ads and builds a vertical ad from the product itself. |
| "Clip last night's stream into Shorts" | Loads clip-stream to find and cut the best moments. |
| "Learn the editing style of these three reels" | Loads capture-style, saves a named style and shows a 15-second test. |
| "Make a cartoon of me from these photos" | Loads cartoon-character and builds a lip-synced character. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/alisadiq-ai/favstash-ai-video-editing-skills/main/skills/3-editing/edit-video/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/alisadiq-ai/favstash-ai-video-editing-skills/main/skills/3-styles-animated/film-styles/SKILL.md | head -8
```

After installing, confirm the skills are present in the agent's skills directory and read each SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| edit-video | Pass | Pass | Warn |
| motion-effects | Warn | Pass | Pass |
| text-over-footage | Pass | Pass | Pass |
| product-motion-ads | Pass | Pass | Warn |
| write-script | Pass | Pass | Warn |
| adaptive-glass | Pass | Pass | Warn |
| paper-grid | Pass | Pass | Warn |
| breakout-card | Pass | Pass | Pass |
| find-ideas | Pass | Pass | Warn |
| publish-and-analyze | Pass | Pass | Warn |
| film-styles | Pass | Pass | Warn |
| animated-explainer | Pass | Pass | Pass |
| cartoon-character | Pass | Pass | Pass |
| 3d-character | Pass | Warn | Pass |
| clip-stream | Pass | Pass | Warn |
| blender-director | Pass | Pass | Pass |
| capture-style | Pass | Pass | Warn |
| favstash-shortform | Pass | Pass | Pass |

All 18 listings were sampled, with 42 Pass, 12 Warn and 0 Fail across the three scanners. Ten Warn cells sit in Snyk, one in the Gen Agent Trust Hub (motion-effects) and one in Socket (3d-character).

## Limitations

- Snapshot data, verified 2027-01-01: 1,681 combined installs across 18 indexed listings; 227 GitHub stars; Apache-2.0; last pushed 2026-12-27. Counts drift over time.
- The README counts 17 skills while skills.sh indexes 18 listings (favstash-shortform is the extra indexed name).
- Editing needs Node.js 22+, FFmpeg, and Python for several styles; the breakout-card person matte needs Apple Vision on macOS.
- Scheduling, Auto DM and analytics need a FavStash account; the skills alone produce a local file you post yourself.
- Most style previews come from the maintainer's own reels, so reuse terms vary.

## Related

- [Video Editor Skills - DaVinci Resolve Edit Suite Setup](/hermes/skills/catalog/appariciojunior-video-editor-skills-setup)
- [Claude Code Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/claude-code-video-toolkit-setup)
- [DaVinci Resolve Skills - Video Editing Skill Suite](/hermes/skills/catalog/davinci-resolve-skills-setup)
- [Motion Graphics Skills - Code-Driven Motion Studio Setup](/hermes/skills/catalog/immamdouhaboammar-motion-graphics-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the one-prompt install for the full studio plus media tools, then start your first reel.
- Pair edit-video with one style skill, and approve style frames before a long render.
- Use capture-style to clone a look you already like instead of describing it.
- Clip your own streams, or streams whose owner lets you clip them.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
