---
title: "Claude Video Editing Skills - Local Video Editor Setup"
description: "viprasol-tech/claude-video-editing-skills: 4.0K combined installs across 95 listings; a free local video editor for Reels, Shorts and YouTube edits."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/viprasol-tech-claude-video-editing-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "content creation", "claude code"]
---

# Claude Video Editing Skills - Setup Guide

**Source:** [viprasol-tech/claude-video-editing-skills](https://www.skills.sh/viprasol-tech/claude-video-editing-skills) via skills.sh - 4.0K combined installs across 95 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 66 stars, MIT license, `main` branch, last pushed 2026-12-16, one Claude Code plugin at `plugins/video-studio/` holding 95 skill folders under `plugins/video-studio/skills/` plus the `video-studio-core` engine and scripts (264 files).
**Category:** Video editing / content creation
**Quality Tier:** 🟠 Orange. 20 of 95 sampled skills, 3 scanners each: 57 Pass, 2 Warn, 1 Fail.

Claude Video Editing Skills is a free, local, no-account video editor for Claude Code from Viprasol-Tech. It turns raw footage into cut, graded, mixed, captioned and delivered edits, with Hindi and Devanagari captions treated as first class. The suite layers a core engine (`video-studio-core`), a director skill that watches footage and picks the right approach, 42 genre skills (short-form, YouTube, podcast, documentary, ads, weddings, music and more) and 46 style skins, all runnable in any combination.

The engine transcribes and auto-cuts footage, assembles multi-clip timelines, reframes to any aspect ratio by following faces, grades colour, renders motion-graphics overlays frame by frame, mixes to platform loudness and delivers platform exports with subtitles, chapters, thumbnails and QC. Everything runs on a laptop CPU with no GPU, no account and no watermark.

## Installation

The README offers three install paths. The Claude Code plugin marketplace:

```bash
claude plugin marketplace add Viprasol-Tech/claude-video-editing-skills
claude plugin install video-studio@claude-video-editing-skills
```

The skills.sh CLI (needs Node.js):

```bash
npx skills add Viprasol-Tech/claude-video-editing-skills --agent claude-code
```

Choose all skills when prompted, since some of them share a script. Or clone and run the installer, which copies every skill to `~/.claude/skills`:

```bash
git clone https://github.com/Viprasol-Tech/claude-video-editing-skills
cd claude-video-editing-skills
bash install.sh
```

Then install the tools once:

```bash
pip install faster-whisper playwright numpy pillow opencv-contrib-python mediapipe fastapi uvicorn fonttools
python -m playwright install chromium
python ~/.claude/skills/video-studio-core/scripts/check_env.py
```

FFmpeg 7, 8 or 9 with `ffprobe` on PATH is required, and Python 3.10 or newer. `check_env.py` prints the exact fix for anything missing.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| video-studio-core | 94 | Shared engine and editor brain: transcribe, auto-cut, assemble timelines, reframe, grade colour, motion graphics, sound mix, deliver and QC. |
| retention-reel | 64 | Professional retention editing for 15-60 s talking-head Reels, TikToks and Shorts: hook by 1.5 s, open loop, visual change every 1.5-3 s, payoff, CTA or loop. |
| gaming-vod | 48 | Mines long Twitch / YouTube / Kick streams for loud, chaotic moments, cuts each into a 9:16 clip with facecam over gameplay plus a 16:9 best-of. |
| wedding-india | 47 | Indian multi-day wedding films sorted by event (Haldi, Mehndi, Sangeet, pheras), with per-event 9:16 reels and Devanagari / Indic-script titles. |
| longform-retention | 47 | High-retention YouTube long-form editing: minute-one payoff, re-engagement every few minutes, constant visual change. |
| video-director | 46 | Watches and listens to footage first, then picks the genre, style, format and platform and runs the whole edit to delivery and QC. |
| sports-highlight | 46 | Finds big moments in game footage from crowd and commentary peaks; freeze-frame spotlights, player cards and scoreboards. |
| platform-pack | 46 | Turns one master into every platform version in one pass: YouTube, Shorts, Reels, TikTok, LinkedIn, X and more, each with QC. |
| halo-cut | 46 | Clean premium talking-head reel: tight jump cuts, word-by-word captions and zoom punches on key words. |
| finishing-pro | 46 | Finishing department for any locked edit: colour, mix to loudness, legal levels, platform encodes, captions, chapters, thumbnails and QC. |
| faceless-explainer | 46 | Turns a script or voice-over into a faceless explainer: offline TTS, one visual per sentence, word-synced captions. |
| countdown-list | 46 | Top-N countdown videos with a big rank number and name banner stamped in for each item. |
| clip-miner-pro | 46 | Finds the 5-15 strongest stand-alone moments in a long recording and reframes them to 9:16 shorts with hook and CTA. |
| wedding-highlight | 45 | Turns wedding footage into a 3-5 min cinematic highlight, 60 s teaser and ceremony cut, cut on the music. |
| hook-lab | 45 | Makes the first 3 seconds impossible to scroll past: freeze-flash, snap zoom, red circle, then a clean edit. |
| bold-bounce | 45 | High-energy business captions: two huge words bouncing in at a time with green and yellow highlights. |

The remaining 79 indexed listings range from 37 to 44 installs.

## Why This Matters for Hermes Agents

Video editing is a deep multi-step skill that most coding agents perform poorly because each step (transcription, cut selection, timing, colour, sound, export) has its own conventions. This suite encodes that craft as instructions plus a real Python and FFmpeg pipeline, so an agent that follows the skills produces a finished edit instead of a description of one.

The separation of concerns matters for builders: the core engine does the mechanical work, genre skills carry editorial logic (structure, pacing, cut rules, deliverables), and style skins carry the look (captions, fonts, graphics). An agent can mix any genre with any skin without re-learning the pipeline.

The director skill is a useful pattern in its own right: it watches and listens to footage first, then decides what the video should be rather than asking the user to specify every parameter. For any Hermes task that starts with "here is some footage, do something with it", that watch-then-decide flow is worth copying.

## Usage

| You say | What happens |
|---|---|
| "Edit this video: clips/talk.mp4" | `video-director` analyses the footage, picks genre, style, format and platform, and runs the edit through to delivery and QC. |
| "Make a 30 s Instagram reel from podcast.mp4" | A short-form genre skill (for example `retention-reel`) cuts the talking-head clip with hook, captions and zooms, then delivers a 9:16 file. |
| "Cut a wedding highlight from the wedding/ folder" | `wedding-highlight` (or `wedding-india` for multi-event Indian weddings) cuts a highlight film, teaser and ceremony cut on the music. |
| "Put my shayari lines as captions and keep the song at the end" | `transcribe.py --text` places your own lyrics on the speech timing with grapheme-safe text animation. |
| "Export this for all platforms" | `platform-pack` renders YouTube, Shorts, Reels, TikTok, LinkedIn, X and more from one master, each with QC. |
| "Finish and QC this edit" | `finishing-pro` grades and mixes the locked edit, then runs automated QC and platform encodes. |

## Verification

Confirm the engine skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Viprasol-Tech/claude-video-editing-skills/main/plugins/video-studio/skills/video-studio-core/SKILL.md | head -12
```

After installing, run `python ~/.claude/skills/video-studio-core/scripts/check_env.py` to confirm Python, FFmpeg and the tool dependencies are present, then start a new Claude Code session and ask for an edit on a small test clip.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| video-studio-core | Pass | Pass | Pass |
| retention-reel | Pass | Pass | Pass |
| gaming-vod | Pass | Pass | Warn |
| wedding-india | Pass | Pass | Pass |
| longform-retention | Pass | Pass | Pass |
| video-director | Fail | Pass | Pass |
| sports-highlight | Pass | Pass | Pass |
| platform-pack | Pass | Pass | Pass |
| halo-cut | Pass | Pass | Pass |
| finishing-pro | Pass | Pass | Pass |
| faceless-explainer | Pass | Pass | Pass |
| countdown-list | Pass | Pass | Pass |
| clip-miner-pro | Pass | Pass | Pass |
| wedding-highlight | Pass | Pass | Pass |
| hook-lab | Pass | Pass | Pass |
| bold-bounce | Pass | Pass | Pass |
| real-estate-tour | Pass | Pass | Pass |
| paper-cut | Pass | Pass | Pass |
| comic-panel | Pass | Pass | Warn |
| saas-launch-demo | Pass | Pass | Pass |

The sample covers 20 of 95 indexed listings and is mostly clean: 57 Pass, 2 Warn and 1 Fail verdicts across the three scanners. The single Fail is on `video-director` under the Gen Agent Trust Hub; the two Warns are `gaming-vod` and `comic-panel` on Snyk. The scripts run FFmpeg and Python locally and download models only on first use, so review the pipeline scripts before production use.

## Limitations

- Snapshot data, verified 2026-12-21: 3,975 combined installs across 95 indexed listings; 66 GitHub stars; MIT license; last pushed 2026-12-16. Counts drift over time.
- The skills are written for Claude Code and read `allowed-tools` frontmatter that is a Claude Code convention; Hermes and other SKILL.md-capable agents can read the skill layer but not that field.
- Real-footage testing is limited: face tracking, the person matte and skin protection are tested on generated clips and low-resolution phone footage, not a wide range of faces, skin tones or lighting.
- No lip-sync and no voice cloning; dubs are voice-over style with synthetic offline voices, and several optional models carry personal-use or non-commercial licences.
- Requires FFmpeg (full build), Python 3.10+ and roughly 500 MB of disk for the first Whisper model; the first run needs internet for model downloads and Google Fonts.

## Related

- [Motion Graphics Skills - Launch Video Suite](/hermes/skills/catalog/motion-graphics-skills-setup)
- [Claude Reel Editor - Branded Reel Cutdown Setup](/hermes/skills/catalog/nicolapocock-claude-reel-editor-setup)
- [Video Shotcraft - Cinematic Product Video Skill Setup](/hermes/skills/catalog/video-shotcraft-setup)
- [iArt Ad Video Skills - Ad Creative and Launch Films Setup](/hermes/skills/catalog/iart-ad-video-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run any genre with any skin: `wedding-highlight` with `doc-real`, or `retention-reel` with `glass-ribbon`.
- Use `--stop-after plan` and render a contact sheet (`--frames 1,4,8,12`) before committing to a full render, so you review cheaply.
- For Hindi lyrics or shayari, pass your own text with `transcribe.py --text` instead of relying on speech transcription.
- Always check the contact sheet before delivery; automated QC is heuristics and does not replace a watch-down.
- Use only music, footage and fonts you have the rights to; the testimonial skills are for real customers and real words only.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
