---
title: "Breakthrough Meeting Scribe - Meeting Notes Skill Setup"
description: "breakthrough-edu/breakthrough-meeting-scribe: 0.2K combined installs across 2 listings; local Whisper transcription to transcript, canvas and summary."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/breakthrough-edu-breakthrough-meeting-scribe-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "transcription", "meeting notes", "whisper"]
---

# Breakthrough Meeting Scribe - Setup Guide

**Source:** [breakthrough-edu/breakthrough-meeting-scribe](https://www.skills.sh/breakthrough-edu/breakthrough-meeting-scribe) via skills.sh - 0.2K combined installs across 2 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-10-14, a single skill under `breakthrough-meeting-scribe/` with SKILL.md, scripts/ and assets/, 9 files.
**Category:** Meeting transcription (local Whisper transcription to corrected transcript, HTML canvas and AI summary)
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 1 Warn, 1 Fail.

Breakthrough Meeting Scribe is a Claude Code skill that turns a meeting audio file (or an existing transcript) into three artifacts: a corrected transcript, a single self-contained HTML visual canvas, and a Markdown summary with an AI-insights section. Transcription runs locally with Whisper on any platform, with no cloud upload and no external transcription app.

The notable design is two accuracy passes before anything else is written: you confirm the names Whisper mis-heard, then a fresh reader agent audits the full transcript cold, and only then are the canvas and summary generated from the corrected file on disk. A separate Insights mode analyzes your corpus across meetings with evidence-cited claims.

## Installation

Install the skill, then let first-run setup detect your platform and install the right transcription engine:

```bash
npx skills add breakthrough-edu/breakthrough-meeting-scribe
```

On Apple Silicon it uses whisperkit-cli (Apple Neural Engine); on Intel Mac, Windows or Linux it uses faster-whisper in a Python venv; whisper.cpp is available for power users. All platforms need ffmpeg and roughly 1.5 to 3 GB of disk for the large-v3 model.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| breakthrough-meeting-scribe | 184 | Turn meeting audio into a corrected transcript, an HTML visual canvas and a Markdown summary with AI insights, transcribed locally with Whisper. |
| meeting-scribe | 11 | Earlier listing name for the same local Whisper transcription skill; no separate directory in the current tree. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Meeting transcription is easy to start and hard to finish well: Whisper mis-hears names, and a wrong name silently propagates into every downstream artifact. This skill fixes that with two passes before generation, so the canvas and summary inherit a transcript a human has already confirmed and a fresh reader has audited.

The local-first guarantee matters to builders handling confidential meetings: audio never leaves the machine, and Plaud is only a way for the audio to arrive, never a transcription backend. The config lives in one external file so it survives skill updates, and the artifacts are written straight to disk instead of echoed into chat, keeping runs token-lean.

## Usage

| You say | What happens |
|---|---|
| "Process my meeting recording" | Transcribes locally, asks you to confirm unclear names, then writes the three artifacts. |
| "Correct this transcript for me" | Takes a .txt from the drop-zone and applies the two accuracy passes. |
| "Pull my latest Plaud recording" | Downloads the audio from your Plaud account into the drop-zone and processes it. |
| "What are my patterns across meetings?" | Runs Insights mode and writes an evidence-cited report on your communication patterns. |
| "Fix the name you got wrong" | Applies the corrected term everywhere in the file at once. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/breakthrough-edu/breakthrough-meeting-scribe/main/breakthrough-meeting-scribe/SKILL.md | head -8
```

After installing, invoke the skill once; first-run setup writes `~/.config/meeting-transcripts/config.json` and confirms the engine and model are ready.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| breakthrough-meeting-scribe | Pass | Pass | Fail |
| meeting-scribe | Pass | Pass | Warn |

The sample covers both 2 of 2 indexed listings, with 4 Pass, 1 Warn and 1 Fail across the three scanners. The Fail (breakthrough-meeting-scribe) and Warn (meeting-scribe) are both Snyk findings; Gen Agent Trust Hub and Socket pass on both.

## Limitations

- Snapshot data, verified 2026-12-28: 195 combined installs across 2 indexed listings; 0 GitHub stars; MIT; last pushed 2026-10-14. Counts drift over time.
- The repository is small and new (0 stars, 9 files), so it has little community review history.
- Transcription needs ffmpeg plus 1.5 to 3 GB of disk for the large-v3 model, and faster-whisper needs Python 3.9+.
- meeting-scribe is an earlier listing name for the same skill; the current tree has only the breakthrough-meeting-scribe directory.
- Windows support runs through WSL or the faster-whisper engine directly.

## Related

- [Meeting Brief Skill - Call Transcription Setup](/hermes/skills/catalog/marks97-meeting-brief-setup)
- [faster-whisper - Audio Transcription Skill Setup](/hermes/skills/catalog/faster-whisper-setup)
- [AiHaoJi Skills - AI Video Notes and Transcription Setup](/hermes/skills/catalog/aihaoji-agent-aihaoji-skills-setup)
- [Spark CLI Skills - Email, Calendar and Meetings for Agents](/hermes/skills/catalog/spark-cli-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Answer the name-confirmation pass carefully; every confirmed term is fixed everywhere in the file at once.
- Keep the config file external so skill updates never wipe your engine and model choices.
- Set the drop-zone and archive folders once, then processing is a drop-and-invoke flow.
- Use Insights mode only after a few meetings are transcribed, so patterns have enough evidence to cite.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
