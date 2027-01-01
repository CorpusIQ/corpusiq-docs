---
title: "Video Motion Craft - Cinematic Video Editing Skill Setup"
description: "vibegameengine/video-motion-craft: 0.2K combined installs across 1 listing; a Claude Code skill for cinematic video editing with Remotion and FFmpeg."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vibegameengine-video-motion-craft-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "remotion", "ffmpeg"]
---

# Video Motion Craft - Setup Guide

**Source:** [vibegameengine/video-motion-craft](https://www.skills.sh/vibegameengine/video-motion-craft) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 82 stars, MIT license, `main` branch, last pushed 2026-09-07, single skill at the repo root (`SKILL.md` with `references/` and `scripts/`), 21 files.
**Category:** Cinematic video editing with Remotion and FFmpeg
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Video Motion Craft is a Claude Code skill for making and editing video with cinematic motion, using Remotion for motion graphics, reels, intros, promos and game trailers, and FFmpeg plus Whisper for editing real footage. Its stated premise is that the bottleneck in generated video is not the code but the motion design craft: uncalibrated models produce linear easing, opacity-only fades, simultaneous entrances, flat fills and silence.

The skill was assembled from four open projects, keeping their case law intact, and ships its references (motion laws, Remotion patterns, beat-sync, sound design, FFmpeg editing, shot vocabulary and a review checklist) alongside FFmpeg editing scripts and an SFX synthesiser. Its core rule is to render, extract frames, look at them, fix and re-render before delivery.

## Installation

Clone the repository into the Claude Code skills directory:

```bash
git clone https://github.com/vibegameengine/video-motion-craft.git \
  ~/.claude/skills/video-motion-craft
```

Claude Code picks the skill up automatically; verify with `/video-motion-craft`. The README carries no plain `npx skills add` line, so `npx skills add vibegameengine/video-motion-craft` is the skills.sh listing form. Dependencies are installed as needed: Remotion for programmatic video, FFmpeg static binaries for footage editing, and openai-whisper for optional captions.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| video-motion-craft | 161 | Make and edit video with cinematic motion using Remotion, FFmpeg and Whisper. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Generated video fails in ways that are invisible in the code and visible only on extracted frames: dark gaps at scene seams, overlapping captions, a counter frozen at zero, a headline sitting unreadable on the background. This skill exists to catch those, and its rule set was derived from real redos rather than general principle, which is exactly the kind of tacit craft an agent cannot reason its way to. For a Hermes agent producing video, the references give copy-paste Remotion components, a beat-sync method with a three-frame error target, and a pre-delivery checklist with frame numbers, while the scripts automate the FFmpeg editing and transcription steps. The mandatory render, extract frames, look, fix, re-render loop is the guardrail that keeps an unverified render from being delivered.

## Usage

| You say | What happens |
|---|---|
| "Make an intro with cinematic motion" | Loads video-motion-craft and builds a Remotion composition from the pattern library. |
| "Cut this footage to the beat" | Uses the beat-sync reference to cut to music within three frames. |
| "Add captions to this video" | Uses the caption script and Whisper transcription. |
| "Trim and overlay text on my footage" | Runs the FFmpeg editing scripts for trim and overlays. |
| "Review my render before I ship" | Walks the review checklist with frame numbers before delivery. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/vibegameengine/video-motion-craft/main/SKILL.md | head -8
```

After installing, verify the skill is discovered with `/video-motion-craft`, then confirm the scripts and references are present in the cloned folder.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| video-motion-craft | Pass | Pass | Warn |

The sample covers the single indexed listing, with 2 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn cell is Snyk on video-motion-craft, so review the flagged dependencies before production use.

## Limitations

- Snapshot data, verified 2027-01-01: 161 combined installs across 1 indexed listing; 82 GitHub stars; MIT; last pushed 2026-09-07. Counts drift over time.
- The skill is Claude Code focused; the README documents the clone-into-skills-directory install rather than a skills CLI path.
- It is assembled from four upstream projects, so borrowed material stays under its own MIT or Apache-2.0 licenses with attribution in THIRD-PARTY-NOTICES.md.
- The README has not been updated since 2026-09-07, so behavior may have drifted from the current Remotion or FFmpeg versions.

## Related

- [DaVinci Resolve Skills - Video Editing Skill Suite](/hermes/skills/catalog/davinci-resolve-skills-setup)
- [Video Editor Skills - DaVinci Resolve Edit Suite Setup](/hermes/skills/catalog/appariciojunior-video-editor-skills-setup)
- [Cut as Code - Agentic Video Editing Skills Setup](/hermes/skills/catalog/whitetowerai-cut-as-code-setup)
- [Claude Code Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/claude-code-video-toolkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the render, extract frames, look, fix, re-render loop on every video, not just the first one.
- Install FFmpeg static binaries from npm instead of Homebrew to avoid system package drift.
- Check THIRD-PARTY-NOTICES.md before redistributing, since borrowed material keeps its own license.
- Use the review checklist with frame numbers as the acceptance gate before delivery.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
