---
title: "Video Edit CLI - Setup Guide"
description: "computerlovetech/video-edit-cli: 0.1K combined installs across 2 listings; headless CLI for editing, transcribing and mastering video from your agent."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/computerlovetech-video-edit-cli-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "podcast", "youtube shorts"]
---

# Video Edit CLI - Setup Guide

**Source:** [computerlovetech/video-edit-cli](https://www.skills.sh/computerlovetech/video-edit-cli) via skills.sh - 0.1K combined installs across 2 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 6 stars, MIT license, `main` branch, last pushed 2026-07-19, two skills at `skills/video-edit-cli/SKILL.md` and `skills/video-edit-cli-release/SKILL.md`, 84 files.
**Category:** Video editing (podcasts, Shorts, subtitles, multicam, audio mastering)
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

computerlovetech/video-edit-cli turns raw recordings into publish-ready video through a headless CLI the agent drives. The video-edit-cli skill edits podcasts, makes vertical Shorts with burned-in subtitles, syncs multi-camera shoots, and masters audio, all local and watermark-free.

The tool is built and used at computerlove.tech to edit its own video podcasts, then open sourced. It works with Claude Code, Codex, Cursor, GitHub Copilot, Pi and other coding agents that support skills, and needs only ffmpeg and ffprobe.

## Installation

Install the skill into your project, then ask your agent to edit a recording:

```bash
npx skills add computerlovetech/video-edit-cli --skill video-edit-cli
```

Install the CLI directly with `uv tool install video-edit-cli`, or with the Apple Silicon transcription extra:

```bash
uv tool install 'video-edit-cli[mlx]'
```

Run `video-edit-cli doctor` to check dependencies. The tool runs on macOS and Linux; Windows is untested.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| video-edit-cli | 108 | Edit, inspect, transcribe, cut, master or package video and audio with the headless CLI, from rough cuts to captioned Shorts. |
| release | 4 | The maintainer's release process for the video-edit-cli package: version bumping, changelog updates, wheel verification and PyPI publishing. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Editing media by hand is slow and error-prone, and most agents cannot drive a GUI editor. This skill gives an agent a small, fixed set of commands: it gathers evidence from transcripts, frames and waveforms, writes an edit plan as an ordered keep-list with a reason for every cut, and lets the CLI validate and render the plan.

Two design choices matter for trust: commands never change source media, and every derived file gets a provenance sidecar recording how it was made. That means a Hermes agent can trace and reproduce every edit instead of leaving an opaque output.

## Usage

| You say | What happens |
|---|---|
| "Make clips for YouTube Shorts from this video with burned-in subtitles" | The agent picks moments from the transcript, reframes to 9:16 and burns in styled subtitles. |
| "Edit this podcast into a publishable episode" | The agent cuts false starts and dead air from the transcript, keeping the conversation intact. |
| "Sync these multi-camera clips" | The agent estimates and applies offsets, then cuts between angles in one plan. |
| "Master the audio for YouTube" | The agent extracts, denoises and loudness-normalizes the track. |
| "Inspect this media file" | The agent probes streams, durations, frames and waveforms before editing. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/computerlovetech/video-edit-cli/main/skills/video-edit-cli/SKILL.md | head -8
```

After installing, run `video-edit-cli doctor` to confirm ffmpeg and ffprobe are present before the first edit.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| video-edit-cli | Pass | Pass | Pass |
| release | Pass | Pass | Warn |

The video-edit-cli listing carries Pass across all three scanners; the release listing carries a Warn on Snyk. Both are local Python tools with no network calls during editing, but check the skills.sh security pages before production use.

## Limitations

- Snapshot data, verified 2027-01-01: 112 combined installs across 2 indexed listings; 6 GitHub stars; MIT; last pushed 2026-07-19. Counts drift over time.
- The `release` listing is a maintainer-facing release-process skill, not an editing skill, despite sharing the repository.
- Editing needs ffmpeg and ffprobe; Apple Silicon transcription additionally needs the mlx extra.
- Windows is untested; the README recommends WSL there.
- The project is small (6 stars) and early-stage; treat the CLI as evolving.

## Related

- [EditAtlas Skills - Video Editing for Agents Setup](/hermes/skills/catalog/editatlas-skills-setup)
- [ChatGPT Video Editing Skills - Short-Form Editor Setup](/hermes/skills/catalog/jaycheng1103-chatgpt-video-editing-skills-setup)
- [DaVinci Resolve Skills - Video Editing Skill Suite](/hermes/skills/catalog/davinci-resolve-skills-setup)
- [OpusClip Skills - Video Clipping Suite Setup](/hermes/skills/catalog/opus-pro-opus-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the video-edit-cli skill; the release skill is for the package's own maintainers.
- Read the edit plan before rendering; every cut carries a reason you can audit.
- Keep the provenance sidecars alongside outputs so every edit is reproducible.
- Run `video-edit-cli doctor` before a session rather than mid-edit when a dependency is missing.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
