---
title: "Video Skills - Download, Transcribe and Narrate Setup"
description: "feiskyer/video-skills: 0.7K combined installs across 3 listings; skills to download, transcribe and narrate videos for agent workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/feiskyer-video-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "video", "transcription", "voiceover"]
---

# Video Skills - Setup Guide

**Source:** [feiskyer/video-skills](https://www.skills.sh/feiskyer/video-skills) via skills.sh - 0.7K combined installs across 3 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 18 stars, MIT license, `main` branch, last pushed 2026-11-25, skills under `skills/<name>/SKILL.md` with per-skill scripts, references and requirements files, 21 files.
**Category:** Video processing / download, transcription and narration
**Quality Tier:** 🟠 Orange. 3 of 3 sampled skills, 3 scanners each: 6 Pass, 1 Warn, 2 Fail.

Video Skills (feiskyer/video-skills) is a compact three-skill suite for agent video workflows: download videos from over 1,000 sites with yt-dlp, transcribe local video files, and generate voiceover narration with audio-video sync. The README packages the same skills for Claude Code, Codex and a skill-only install.

The three skills compose into a pipeline: download a remote video, transcribe it to text, and optionally add a narrated voice track. Narration defaults to Azure TTS and can switch to Gemini 3.1 Flash TTS or ElevenLabs, including Chinese-language requests. Dependencies are pinned and each skill documents its own setup.

## Installation

The README recommends plugin installation for Claude Code and Codex, and offers a skill-only path. Install all skills with:

```bash
npx skills add feiskyer/video-skills
```

Claude Code plugin install:

```bash
claude plugin marketplace add feiskyer/video-skills
claude plugin install video-skills@video-skills
```

Codex plugin install:

```bash
codex plugin marketplace add feiskyer/video-skills
codex plugin add video-skills@video-skills
```

Plugin installs do not fetch Python packages or external tools. From a local checkout, set up dependencies in an isolated environment with `python3 -m venv .venv`, activate it, then `python -m pip install --upgrade -r requirements.txt`. FFmpeg and ffprobe are external executables (for example `brew install ffmpeg deno` on macOS), and YouTube downloads need a JavaScript runtime such as Deno.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| transcribe-video | 273 | Extract transcripts or subtitles from local video files, with embedded-subtitle detection before API recognition. |
| download-video | 204 | Download videos and audio from 1,000+ sites such as YouTube, Bilibili, TikTok and Vimeo via yt-dlp. |
| narrate-video | 198 | Generate voiceover narration with audio-video sync via Azure, Gemini 3.1 Flash or ElevenLabs TTS. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Video is the hardest medium for an agent to work with because it is opaque: there is no text to read until someone transcribes it. This suite gives an agent the three verbs it needs, download, transcribe and narrate, as discrete skills that can run separately or in a pipeline.

The transcription skill is scoped to local files and explicitly routes online URLs through the download skill first, which is a clean separation of concerns worth copying. The narration skill analyzes scenes, writes a timed script, and produces an audio-video synced result, so narration is not just a voice tacked onto silence.

For builders shipping content or meeting-recording products, the pinned dependencies (yt-dlp, OpenAI, Azure Speech SDK) and the per-skill environment files are a working template for packaging a media pipeline that respects each provider's API key requirements.

## Usage

| You say | What happens |
|---|---|
| "Download this video: https://youtube.com/watch?v=..." | Loads download-video and fetches the file with yt-dlp. |
| "Transcribe ~/Downloads/meeting.mp4" | Loads transcribe-video and extracts the transcript or subtitles. |
| "Add voiceover narration to ~/Desktop/demo.mov" | Loads narrate-video and produces a narrated, audio-synced video. |
| "Extract audio only from this video URL" | Loads download-video and pulls the audio track. |
| "Give this screen recording a Chinese voiceover" | Loads narrate-video with the Mandarin Azure voice or a cloned ElevenLabs voice. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/feiskyer/video-skills/main/skills/download-video/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/feiskyer/video-skills/main/skills/transcribe-video/SKILL.md | head -20
```

After installing, confirm FFmpeg and ffprobe are on PATH (`ffmpeg -version`) and read each skill's requirements and environment files to set the API keys it needs before relying on it.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| transcribe-video | Pass | Pass | Fail |
| download-video | Pass | Pass | Fail |
| narrate-video | Pass | Pass | Warn |

The sample covers all 3 indexed listings. Every skill passes Gen Agent Trust Hub and Socket; the flags are Snyk-only, with 2 Fail (transcribe-video, download-video) and 1 Warn (narrate-video). The Snyk findings likely reflect the media libraries these skills pull (yt-dlp and the speech SDKs); re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 675 combined installs across 3 indexed listings; 18 GitHub stars; MIT; last pushed 2026-11-25. Counts drift over time.
- Plugin installation does not install Python packages or external executables; FFmpeg, ffprobe and a JavaScript runtime must be set up separately.
- Transcription and narration require provider API keys (OpenAI for transcription, Azure, Gemini or ElevenLabs for narration) configured in `~/.transcribe_video.env` and `~/.narrate_video.env`.
- download-video handles remote URLs; transcribe-video is local-only and expects the file to be downloaded first.
- Some APIs and the optional Gemini preview model are configured separately from the pinned dependencies and are not changed by installing.

## Related

- [Clueso Skills - Product Video Workflows Setup](/hermes/skills/catalog/clueso-ai-skills-setup)
- [Agent Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/digitalsamba-agent-video-toolkit-setup)
- [Agent Video Editing Skills - AI Video Workflows Setup](/hermes/skills/catalog/iamaanahmad-agents-video-editing-skills-setup)
- [Krea AI Skills - Image and Video Generation Setup](/hermes/skills/catalog/krea-ai-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Download first, then transcribe: the transcription skill is local-only and expects a file.
- Set the API keys in the per-skill environment files before the first narration or transcription run.
- Install FFmpeg, ffprobe and Deno once, since download and narration both lean on them.
- Use the plugin install for Claude Code or Codex so updates come through the marketplace.
- Ask for a provider by name (Gemini or ElevenLabs) to override the Azure narration default.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
