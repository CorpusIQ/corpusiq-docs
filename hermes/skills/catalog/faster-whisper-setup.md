---
title: "faster-whisper - Audio Transcription Skill Setup"
description: "theplasmak/faster-whisper: 2.5K combined installs across 1 indexed listing, faster-whisper audio transcription with speaker diarization for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/faster-whisper-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "audio", "transcription", "whisper", "diarization"]
---

# faster-whisper - Setup Guide

**Source:** [theplasmak/faster-whisper](https://www.skills.sh/theplasmak/faster-whisper) via skills.sh - 2.5K combined installs across 1 indexed listing; first seen 2026-12-03 (Dec 3, 2026 evening sweep)

**GitHub:** [ThePlasmak/faster-whisper](https://github.com/ThePlasmak/faster-whisper), 10 stars, MIT license, branch master, last pushed 2026-02-22, not archived. The skill ships as SKILL.md plus a scripts/transcribe.py entrypoint and setup.sh and setup.ps1 launchers at the repo root.

**Category:** Audio - faster-whisper transcription with diarization, subtitle, and batch output for OpenClaw agents

**Quality Tier:** 🟠 Orange. 1 of 1 skills sampled: 1 Pass, 0 Warn, 2 Fail across the three scanners. Gen Agent Trust Hub and Snyk both Fail; only Socket passes.

faster-whisper is a skill for the OpenClaw agent runtime that transcribes audio with faster-whisper, a CTranslate2 reimplementation of OpenAI's Whisper that is about 4-6x faster at identical accuracy. Beyond plain transcription it adds speaker diarization via pyannote.audio, subtitle output in SRT, VTT, ASS, LRC, TTML, and HTML, word-level timestamps, voice activity detection, batch processing, YouTube and podcast RSS input, and translation to English.

The README flags an antivirus caveat up front: some scanners, including VirusTotal on ClawHub, mark the skill "suspicious" because a specially crafted URL or file path could exploit a command-injection flaw in yt-dlp or ffmpeg. That caveat aligns with the two Fail verdicts recorded on skills.sh.

## Installation

Install from ClawHub via CLI (npx shown; pnpm and bun variants exist):

```bash
npx clawdhub@latest install faster-whisper
```

Then run the setup script on Linux, macOS, or WSL2 (add --diarize for speaker diarization):

```bash
./setup.sh
./setup.sh --diarize
```

Windows uses `.\setup.ps1`, which auto-installs Python via winget if missing.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| faster-whisper | 2,493 | Transcribe audio with faster-whisper, diarization, and batch output options |

All 1 indexed listing appears in the table above.

## Why This Matters for Hermes Agents

This skill is a strong reference for how much a single transcription entrypoint can do when the flags are pushed into a well-documented CLI. One scripts/transcribe.py command covers models, languages, output formats, VAD, diarization, batch resume, RSS, and YouTube input, so an agent can express most transcription tasks as a flag set rather than a pile of glue code. For a Hermes agent, that means predictable, scriptable audio ingestion with word-level timestamps and speaker labels instead of ad hoc calls to a raw model. The tradeoff is explicit in the security verdicts: the two Fail cells trace to the same yt-dlp and ffmpeg command-injection risk the README itself warns about, which makes this a good case study in reading a skill's threat model before wiring it into a pipeline that touches untrusted URLs.

## Usage

| You say | What happens |
|---|---|
| "Transcribe this audio file" | scripts/transcribe.py runs faster-whisper on the attached file, using the GPU if present |
| "Who's speaking in this recording?" | The --diarize flag labels each speaker via pyannote.audio |
| "Generate SRT subtitles for this video" | The script writes subtitles in SRT, VTT, ASS, or HTML format |
| "Transcribe this in Spanish" | A language code is passed, skipping auto-detection |
| "Translate this audio to English" | The --translate flag returns an English translation |
| "Transcribe this YouTube link" | yt-dlp downloads the audio, then the script transcribes it |
| "Transcribe my podcast feed" | The --rss flag fetches and transcribes episodes from the feed |

## Verification

Confirm the skill installed via ClawHub:

```bash
npx clawdhub@latest install faster-whisper
```

Run the system check and review the SKILL.md:

```bash
./setup.sh --check
curl -sL https://raw.githubusercontent.com/ThePlasmak/faster-whisper/master/SKILL.md
```

A basic smoke test transcribes an audio file directly:

```bash
./scripts/transcribe audio.mp3
```

## Security

skills.sh verdicts for sampled skills (verified Dec 3, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| faster-whisper | Fail | Pass | Fail |

Two of three scanners fail: Gen Agent Trust Hub and Snyk. The README attributes the flags to command-injection risk in yt-dlp and ffmpeg when processing crafted URLs or paths.

## Limitations

- Snapshot data, verified 2026-12-03: 2,493 combined installs across 1 indexed listing; 10 GitHub stars; MIT license; last pushed 2026-02-22. Counts drift over time.
- Gen Agent Trust Hub and Snyk both return Fail, so re-check the security pages before production use and avoid feeding untrusted URLs or paths.
- The default branch is master, not main.
- Last pushed 2026-02-22, so the skill has seen little recent activity.
- Python 3.10+ is required; ffmpeg is only needed for preprocessing, burn-in, channel selection, and speaker export, not basic transcription.
- The skill targets the OpenClaw runtime; other harnesses require the manual zip or GitHub release download paths.

## Related

- [Claude Video Watch Skill - Agent Video Input Setup](/hermes/skills/catalog/claude-video-watch-skill-setup)
- [ai-video-generation - AI Video Production (196K installs)](/hermes/skills/catalog/ai-video-generation-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `./setup.sh --diarize` if you need speaker labels; pyannote.audio is not installed by default.
- Specify `--language` to skip auto-detection and speed up long files.
- On limited VRAM, use `--compute-type int8` or a distilled model such as distil-medium.en.
- Use `--skip-existing` to resume interrupted batch jobs.
- Review the raw SKILL.md before transcribing untrusted URLs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
