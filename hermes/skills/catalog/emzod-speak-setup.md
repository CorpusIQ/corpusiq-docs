---
title: "Speak - Chatterbox TTS for Agent Output Setup"
description: "emzod/speak: 0.7K combined installs across 1 listing; local text-to-speech CLI for agents using Chatterbox on Apple Silicon."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/emzod-speak-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "text-to-speech", "voice", "chatterbox", "apple silicon"]
---

# Speak - Setup Guide

**Source:** [emzod/speak](https://www.skills.sh/emzod/speak) via skills.sh - 0.7K combined installs across 1 indexed listing; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 9 stars, no LICENSE file (README badge claims MIT), `main` branch, last pushed 2026-01-28, a single SKILL.md at the repo root (skill name speak-tts).
**Category:** Text-to-speech / local voice output for agents
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

emzod/speak gives an agent the ability to speak its text output aloud, running entirely on-device on Apple Silicon. The skill (speak-tts) wraps a local CLI built on Chatterbox TTS, with streaming, voice cloning, long-document chunking and batch output.

The README positions it as "talk to your Claude": reading articles aloud, audiobook narration or voice responses, with no API keys and private on-device generation. A faster sibling repo, emzod/speak-turbo, targets near-instant (about 90ms) audio.

## Installation

For AI agents (Claude Code, Cursor, Windsurf), the README documents:

```bash
npx skills add EmZod/speak
```

For the CLI:

```bash
git clone https://github.com/EmZod/speak.git
cd speak && bun install
alias speak="bun run $(pwd)/src/index.ts"
```

Requirements: macOS Apple Silicon (macOS 12.0+ per the skill's prerequisite table), Bun, Python 3.10+ and sox (`brew install sox`). The skill's prerequisite table also lists ffmpeg and poppler for PDF input.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| speak-tts | 742 | Give an agent real-time speech on Apple Silicon: local TTS, voice cloning and audio generation via MLX, with no API keys. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Agents mostly answer in text; adding a local voice path turns long reads (articles, PDFs, docs) into audio without shipping text off-device. speak-tts runs entirely on Apple Silicon via MLX, so there is no API key or data egress, which matters for builders handling private documents.

The CLI is built for agent output: it reads text files, markdown, direct strings, the clipboard and stdin, and streams long content with auto-chunking and resume. Voice cloning from a 10-30 second sample keeps a single voice consistent across outputs.

For Hermes specifically, the skill is a drop-in capability rather than a rewrite: install it, then let the agent call speak when a spoken reply or an audiobook render is requested.

## Usage

| You say | What happens |
|---|---|
| `speak "Hello, world!" --play` | Generates speech with Chatterbox TTS and plays it back immediately. |
| `speak article.md --stream` | Streams a long document as audio, starting playback in seconds. |
| `speak document.md --output out.wav` | Converts a document to speech and saves it to a WAV file. |
| `speak --clipboard --play` | Reads text from the clipboard and speaks it. |
| `speak "Hello" --voice ~/.chatter/voices/sample.wav --play` | Uses a cloned voice from a 10-30 second sample. |
| `speak book.md --auto-chunk --output book.wav` | Chunks a long document for reliability and writes one audio file. |

## Verification

Probe the skill before installing. The SKILL.md at the repo root returns 200 on the `main` branch and carries the `speak-tts` name:

```bash
curl -fsSL https://raw.githubusercontent.com/emzod/speak/main/SKILL.md | head -12
```

The repo also ships docs (usage, configuration, troubleshooting) and a `dev/` tree of implementation notes and issue logs; the skill itself is a single SKILL.md at the root.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| speak-tts | Warn | Pass | Warn |

The sample covers 1 of 1 indexed listings. speak-tts carries Warn on both the Gen Agent Trust Hub and Snyk, and Pass on Socket.

## Limitations

- Snapshot data, verified 2026-12-16: 742 combined installs across 1 indexed listing; 9 GitHub stars; no LICENSE file; last pushed 2026-01-28. Counts drift over time.
- License is unclear: GitHub repo metadata reports no license, while the README carries an MIT badge that links to a LICENSE file absent from the tree.
- Apple Silicon only: Intel Macs are not supported, and there is no Linux or Windows build.
- Requires Bun, Python 3.10+, sox, ffmpeg and poppler (for PDF input); the model runs locally, so model files can be large.
- Built on Chatterbox TTS (Resemble AI); behavior and model availability track that upstream project.
- The sibling repo emzod/speak-turbo is the faster follow-up for near-instant audio.

## Related

- [Speak Turbo - Local TTS for AI Agents Setup](/hermes/skills/catalog/emzod-speak-turbo-setup)
- [Marswave Skills - Voice, TTS and Slides Setup](/hermes/skills/catalog/marswaveai-skills-setup)
- [Deepgram Skills - Speech and Voice Agent Suite](/hermes/skills/catalog/deepgram-skills-setup)
- [Noiz AI Skills - Voice and Speech for Agents](/hermes/skills/catalog/noizai-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- For near-instant (about 90ms) audio, use the sibling emzod/speak-turbo repo instead.
- Use --auto-chunk for long documents and --resume manifest.json to restart interrupted generation.
- Run `speak health` before a long render to confirm the model and audio device are ready.
- Clone a voice once from a 10-30 second sample and reuse --voice for consistent output.
- PDFs need poppler (pdftotext); the skill's prerequisite table lists ffmpeg and poppler alongside sox.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
