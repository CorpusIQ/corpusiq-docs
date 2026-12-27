---
title: "Video Editing Skills - Deterministic Agent Tools Setup"
description: "gitethanwoo/video-editing: 1.8K combined installs across 5 listings; deterministic video analysis, editing, B-roll and product demo skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gitethanwoo-video-editing-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "ffmpeg", "b-roll", "product video"]
---

# Video Editing Skills - Setup Guide

**Source:** [gitethanwoo/video-editing](https://www.skills.sh/gitethanwoo/video-editing) via skills.sh - 1.8K combined installs across 5 indexed listings; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 10 stars, MIT license, `main` branch, last pushed 2026-12-02, one skill per folder (`skills/<skill>/SKILL.md` with agents, references and scripts), 57 files.
**Category:** Video editing, editorial analysis, B-roll sourcing and product demo production
**Quality Tier:** 🟡 Yellow. 5 of 5 sampled skills, 3 scanners each: 11 Pass, 4 Warn, 0 Fail.

gitethanwoo/video-editing is a small suite of general-purpose agent skills and deterministic tools for understanding and editing arbitrary videos. It deliberately separates analysis, sourcing and production: analyze-video-editing reverse-engineers a reference video into a timecoded account of its editorial structure, find-broll sources and places B-roll against spoken words, and make-product-video and video-editing turn footage into finished deliverables.

The suite favors deterministic scripts over model guesses. Bundled scripts inspect real media payloads before constructing timelines, and model descriptions are treated as hypotheses whenever deterministic signal evidence disagrees, which makes the analysis outputs citable rather than approximate.

## Installation

List the available skills, then install all or one by name:

```bash
npx skills add gitethanwoo/video-editing --list
npx skills add gitethanwoo/video-editing
npx skills add gitethanwoo/video-editing --skill analyze-video-editing
```

The open skills CLI supports Codex, Claude Code, Cursor, OpenCode and other agents. Requirements: Python 3.11 or newer, FFmpeg and FFprobe, and uv for the analysis script's declared dependencies. Node.js and npm are needed only for the Remotion motion-graphics starter, and the ElevenLabs CLI only for product-video voiceover, music and sound effects.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| analyze-video-editing | 598 | Reverse-engineer a video into a timecoded account of its shots, cuts, pacing and editorial structure. |
| video-editing | 537 | Cut footage, composite sources, mix audio and render validated deliverables. |
| find-broll | 378 | Plan, source, vet and time B-roll to exact spoken words with provenance. |
| make-product-video | 153 | Make narrated product demos, walkthroughs and launch videos with ElevenLabs audio. |
| record-agent-browser-demo | 145 | Record rehearsed, review-ready web app walkthroughs with Agent Browser. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Video editing is a chain of lossy decisions, and most agent output falls down because each step is guessed. This suite replaces the guessing with deterministic scripts: source probing, checksums, shot-boundary and quiet-interval detection, and a generic FFmpeg render-plan runner with candidate validation. A Hermes agent that loads these skills gets evidence about a media file instead of a description of it.

The separation of concerns matters for builders who orchestrate long jobs. Analysis, B-roll sourcing and production are independent, so an agent can reverse-engineer a reference film, produce an annotated B-roll plan with provenance, and only then run a validated render, with quality gates on geometry, duration, codec, frame rate, loudness and checksums closing the loop.

The repository is small and young, but its value is in the bundled scripts, which run without a paid model and inspect real payloads. That makes the suite usable in local and offline-heavy pipelines.

## Usage

| You say | What happens |
|---|---|
| "How was this reference video cut?" | Loads analyze-video-editing and returns a timecoded breakdown of shots, cuts, fades, pacing and sound. |
| "Find B-roll for my talking head" | Loads find-broll and plans, sources and times cutaways to specific spoken words. |
| "Make a demo video of my app" | Loads make-product-video and produces a narrated walkthrough with ElevenLabs voiceover, music and SFX. |
| "Cut this footage and mix the audio" | Loads video-editing and composites sources with FFmpeg recipes and a Remotion graphics starter. |
| "Record a review-ready walkthrough" | Loads record-agent-browser-demo and captures a rehearsed demo with frame QA. |
| "Validate my render" | Loads video-editing and its quality gates for geometry, duration, codec, frame rate and loudness. |

## Verification

Confirm skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/gitethanwoo/video-editing/main/skills/analyze-video-editing/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/gitethanwoo/video-editing/main/skills/video-editing/SKILL.md | head -8
```

After installing, run the bundled smoke tests to confirm the scripts execute:

```bash
python3 skills/video-editing/tests/smoke_test.py
python3 skills/analyze-video-editing/tests/smoke_test.py
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| analyze-video-editing | Pass | Pass | Warn |
| video-editing | Pass | Pass | Pass |
| find-broll | Pass | Pass | Warn |
| make-product-video | Pass | Pass | Warn |
| record-agent-browser-demo | Pass | Pass | Warn |

All five sampled skills carry Pass from Gen Agent Trust Hub and Socket, with 4 Warn verdicts from Snyk and no Fail. The Warns sit on the analysis, B-roll, product-video and demo-recording skills; only video-editing is clean across all three scanners.

## Limitations

- Snapshot data, verified 2026-12-27: 1,811 combined installs across 5 indexed listings; 10 GitHub stars; MIT; last pushed 2026-12-02. Counts drift over time.
- The analysis and production scripts need Python 3.11 or newer, FFmpeg, FFprobe and uv.
- Optional features each need their own dependency: a Gemini API key for semantic audio, Tesseract for OCR, mlx-whisper for Apple Silicon transcription, yt-dlp for reference downloads, and the ElevenLabs CLI for voiceover.
- The Remotion starter uses Remotion under its own licensing terms; the README points to NOTICE.md before commercial use.
- The repo is small and young (10 stars), so treat the deterministic scripts as the core value rather than a large community.

## Related

- [Vidmoat Skills - Video Editing Craft Suite Setup](/hermes/skills/catalog/vidmoat-skills-setup)
- [Tella Agent Skills - Video Editing Suite Setup](/hermes/skills/catalog/tellahq-skills-setup)
- [Agent Video Editing Skills - AI Video Workflows Setup](/hermes/skills/catalog/iamaanahmad-agents-video-editing-skills-setup)
- [MakeMyClip Editor - Agent Video Editing Setup](/hermes/skills/catalog/makemyclip-editor-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep private footage and transcripts local unless the owner authorizes upload; download reference media only when permitted.
- Treat analysis output as machine evidence, not estimates: the scripts inspect real payloads before constructing timelines.
- Install one skill at a time; analysis, sourcing and production are independent and rarely all needed at once.
- Pass `--list` first to see the exact skill names before installing.
- Run the smoke tests right after install so a broken script is caught before a real job.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
