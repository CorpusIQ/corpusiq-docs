---
title: "ACE Music ACE-Step 1.5 - Local Music Generation Setup"
description: "ace-music/ace-step-1.5: 0.9K combined installs across 6 listings; skills for local music generation, songwriting, lyrics transcription and cover art."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ace-music-ace-step-1-5-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "music generation", "songwriting", "local ai"]
---

# ACE Music ACE-Step 1.5 - Setup Guide

**Source:** [ace-music/ace-step-1.5](https://www.skills.sh/ace-music/ace-step-1.5) via skills.sh - 0.9K combined installs across 6 indexed listings; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 16,613 stars, MIT license, `main` branch, last pushed 2026-12-14, one skill per folder under `.claude/skills/<skill>/SKILL.md` (scripts and guides alongside), 1,222 files.
**Category:** Local AI music generation (text-to-music, songwriting, lyrics transcription, music video rendering and cover art)
**Quality Tier:** 🟠 Orange. 6 of 6 sampled skills, 3 scanners each: 11 Pass, 3 Warn, 4 Fail.

ACE-Step 1.5 is an open-source local music generation model co-led by ACE Studio and StepFun, and this repository ships a set of skills plus the full model runtime. The skills.sh index lists six skills that wrap the workflow: songwriting guidance, the core acestep API skill, documentation, music video rendering, lyrics transcription and cover art.

The skills are aimed at Claude Code (they live under `.claude/skills/`) but any skills-aware agent can load the SKILL.md files. The model itself runs locally with under 4GB of VRAM and supports Mac, AMD, Intel and CUDA devices.

## Installation

The README documents the model runtime install with uv; it carries no `npx skills add` line. The skills.sh listing command is:

```bash
npx skills add ace-music/ace-step-1.5
```

To run the model locally (Python 3.11-3.12, CUDA recommended, also MPS / ROCm / Intel XPU / CPU):

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
git clone https://github.com/ACE-Step/ACE-Step-1.5.git
cd ACE-Step-1.5
uv sync
uv run acestep
```

`uv run acestep` launches the Gradio UI at http://localhost:7860 (models auto-download on first run); `uv run acestep-api` launches the REST API at http://localhost:8001. The skills themselves are the `.claude/skills/*/SKILL.md` folders, which a Claude Code project can load directly.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| acestep-songwriting | 306 | Songwriting guidance for ACE-Step: captions, lyrics, BPM, key and duration choices and song structure before generating. |
| acestep | 221 | Use the ACE-Step API to generate music, edit songs and remix: text-to-music, lyrics generation, audio continuation and repainting. |
| acestep-docs | 125 | Setup and API documentation for ACE-Step: getting started, environment setup, GPU compatibility, Gradio, inference and script configuration guides. |
| acestep-simplemv | 114 | Render music videos from audio and lyrics with Remotion: an MP4 with waveform visualization and synced lyrics. |
| acestep-lyrics-transcription | 105 | Transcribe audio to timestamped lyrics with OpenAI Whisper or ElevenLabs Scribe; outputs LRC, SRT or JSON with word-level timestamps. |
| acestep-thumbnail | 57 | Generate song cover and thumbnail images with the Gemini API for album art and music video backgrounds. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

Music generation usually means calling a cloud API per song and paying for it. ACE-Step runs the whole model locally, so a Hermes agent can generate, edit and remix music without a per-generation bill, and the skills package the workflow: plan the song first, generate it, then render the video, transcribe the lyrics and make cover art.

The songwriting skill is the guardrail: it forces captions, lyrics, BPM, key and duration to be decided before generation, which turns a vague request into a prompt the model can actually follow. The transcription and thumbnail skills close the loop for publishing, so one agent can take a track from idea to a video with timed lyrics and cover art.

## Usage

| You say | What happens |
|---|---|
| "Write a song about summer nights" | Loads acestep-songwriting to plan lyrics, BPM, key and structure, then hands the plan to acestep to generate. |
| "Generate a track from this prompt" | Loads acestep and calls the ACE-Step API for text-to-music generation. |
| "Transcribe the lyrics of this song" | Loads acestep-lyrics-transcription and returns LRC or SRT with word-level timestamps. |
| "Make a music video for this track" | Loads acestep-simplemv and renders an MP4 with a waveform and synced lyrics via Remotion. |
| "Make cover art for this song" | Loads acestep-thumbnail and generates album art with the Gemini API. |
| "How do I set this up on my GPU?" | Loads acestep-docs and walks through environment setup, GPU compatibility and inference. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ace-music/ace-step-1.5/main/.claude/skills/acestep/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/ace-music/ace-step-1.5/main/.claude/skills/acestep-songwriting/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| acestep-songwriting | Pass | Pass | Pass |
| acestep | Pass | Pass | Fail |
| acestep-docs | Pass | Pass | Pass |
| acestep-simplemv | Pass | Warn | Fail |
| acestep-lyrics-transcription | Pass | Warn | Fail |
| acestep-thumbnail | Pass | Warn | Fail |

All six listings were sampled, with 11 Pass, 3 Warn and 4 Fail across the three scanners. The four Fail cells are Snyk flags on acestep, acestep-simplemv, acestep-lyrics-transcription and acestep-thumbnail; the three Warn cells are Socket flags on the same three video, transcription and thumbnail skills.

## Limitations

- Snapshot data, verified 2026-12-25: 928 combined installs across 6 indexed listings; 16,613 GitHub stars; MIT; last pushed 2026-12-14. Counts drift over time.
- The four Fail and three Warn verdicts land in the generation, video, transcription and thumbnail skills; only songwriting and docs are clean across all three scanners.
- The README's clone URL points at the ACE-Step/ACE-Step-1.5 repository, while skills.sh indexes this repo as ace-music/ace-step-1.5.
- The README documents the model runtime, not skill install: there is no `npx skills add` line, and the skills are Claude Code folders under `.claude/skills/`.
- Local generation needs Python 3.11-3.12 and a CUDA GPU for best results (MPS, ROCm, Intel XPU and CPU are also supported); XL models need 12GB VRAM or more.

## Related

- [Music Production Skills - Songwriting, Lyrics and Release](/hermes/skills/catalog/claude-ai-music-skills-setup)
- [MiniMax Music 3 - Music Caption Rewriter Skill Setup](/hermes/skills/catalog/minimax-music3-setup)
- [Open Artifact - Agent-Native Artifacts Suite Setup](/hermes/skills/catalog/open-artifact-setup)
- [Songwriting & AI Music Generation - Hermes Skill Setup Guide](/hermes/skills/catalog/songwriting-and-ai-music-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Plan with acestep-songwriting before generating with acestep; the model follows a good prompt better than a vague one.
- Check the Model Zoo table in the README to pick the right DiT and LM for your VRAM before the first run.
- Run `uv sync` once and `uv run acestep` after; models download on first launch, so the first run is the slow one.
- Try acemusic.ai first for a free cloud preview before committing to a local install.
- Keep the six skills in `.claude/skills/` so they load only when the task calls for them, not all at once.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
