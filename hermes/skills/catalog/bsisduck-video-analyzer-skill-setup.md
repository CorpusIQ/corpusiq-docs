---
title: "Video Analyzer Skill - Setup Guide"
description: "bsisduck/video-analyzer-skill: 0.4K combined installs across 1 listing; frame extraction, scene detection and transcription for video analysis."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bsisduck-video-analyzer-skill-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "video analysis", "transcription", "ffmpeg"]
---

# Video Analyzer Skill - Setup Guide

**Source:** [bsisduck/video-analyzer-skill](https://www.skills.sh/bsisduck/video-analyzer-skill) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 76 stars, GPL-3.0 license, `main` branch, last pushed 2026-12-29, a single SKILL.md at the repo root with `references/`, `scripts/` and `tests/`, 18 files.
**Category:** Video analysis (frame extraction, scene detection, transcription, parallel subagent analysis)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

bsisduck/video-analyzer-skill is a single video analysis skill for Claude Code that samples frames into timestamped grids, detects scene changes, gets a transcript, and dispatches parallel subagents for visual and audio analysis. It follows the Agent Skills open standard and produces a structured Markdown analysis document with a timeline and scene breakdown.

The skill picks an analysis tier from the video's duration, honors custom frame rates and time ranges, and lowers the frame rate when a requested rate would exceed its frame budget so whole-video coverage is preserved.

## Installation

As a Claude Code skill, clone and copy into the skills directory:

```bash
git clone https://github.com/bsisduck/video-analyzer-skill.git
cp -r video-analyzer-skill ~/.claude/skills/video-analyzer
chmod +x ~/.claude/skills/video-analyzer/scripts/*.sh
```

Via the skills CLI:

```bash
npx skills add bsisduck/video-analyzer-skill
```

Claude Code auto-discovers the skill and activates it when you ask to analyze a video. To update, pull and copy again, or symlink the clone instead of copying. Prerequisites are ffmpeg, ffprobe and python3; a Whisper CLI is only needed when the video has no subtitles.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| analyzing-video | 448 | Sample video frames into timestamped grids, detect scene changes, transcribe, and dispatch parallel subagents for visual and audio analysis. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Agents cannot watch a video, and the naive approach (grab a few frames or read a transcript alone) misses the structure: scene changes, orientation, and the alignment of visual and audio evidence. This skill turns that into a deterministic pipeline with an automatic tier for video duration, readable timestamped grids sized for the model, and separate grid, key-frame and audio subagents that run in parallel.

For a Hermes agent the value is a bounded, repeatable result: a Markdown analysis document with a timeline and scene breakdown, generated from commands whose behavior is visible in the script headers. The frame-budget logic also prevents runaway cost on long videos by lowering the rate instead of cutting coverage short.

## Usage

| You say | What happens |
|---|---|
| "Analyze this video: /path/to/video.mp4" | Picks the tier, samples frames, detects scenes, gets a transcript and returns a Markdown analysis. |
| "Analyze this video at 5fps" | Overrides the default frame rate for the run. |
| "Analyze from 0:10 to 0:30" | Limits analysis to that time range. |
| "Analyze this video, visual only" | Skips audio and transcription for a visual-only pass. |
| "Use this transcript for the analysis" | Skips extraction and uses the supplied subtitle file. |
| "What happens in this video?" | Activates the skill through its trigger phrases and runs the same pipeline. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/bsisduck/video-analyzer-skill/main/SKILL.md | head -8
```

After installing, confirm the skill is present in `~/.claude/skills/` and run `bash scripts/video-info.sh video.mp4` to see the metadata and analysis plan it picks.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| analyzing-video | Pass | Pass | Pass |

The single indexed listing passes all three scanners (Gen Agent Trust Hub, Socket and Snyk) with no Warn or Fail cells.

## Limitations

- Snapshot data, verified 2027-01-02: 448 combined installs across 1 indexed listing; 76 GitHub stars; GPL-3.0; last pushed 2026-12-29. Counts drift over time.
- Transcription needs a Whisper CLI (mlx-whisper on Apple Silicon or openai-whisper) only when the video has no embedded subtitles.
- Frame extraction, audio processing and metadata handling require ffmpeg and ffprobe.
- The skill is licensed GPL-3.0, which matters if the scripts are modified and redistributed.

## Related

- [Claude Video Watch Skill - Agent Video Input Setup](/hermes/skills/catalog/claude-video-watch-skill-setup)
- [Watch Skill - Video Evidence and Verification Setup](/hermes/skills/catalog/oxbshw-watch-skill-setup)
- [faster-whisper - Audio Transcription Skill Setup](/hermes/skills/catalog/faster-whisper-setup)
- [Video Skills - Download, Transcribe and Narrate Setup](/hermes/skills/catalog/feiskyer-video-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use a custom frame rate for short clips and the default tiers for long videos; the frame budget will lower a rate that would exceed it.
- Ask for visual-only analysis when you have a transcript already and only need the visual pass.
- Run `bash scripts/video-info.sh video.mp4` alone first to see the tier, frame rate and grid layout it would choose.
- Symlink the clone into `~/.claude/skills/` so upstream updates apply immediately without re-copying.
- Set `VA_KEEP_FRAMES=1` to retain individual frames when a follow-up pass needs them.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
