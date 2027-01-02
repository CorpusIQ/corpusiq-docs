---
title: "qwen-voice - Voice Understanding and TTS Skill Setup"
description: "ada20204/qwen-voice: 0.2K combined installs across 1 listing; adds voice understanding and voice replies to agent chats via Qwen ASR and TTS."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ada20204-qwen-voice-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "voice", "speech-to-text", "text-to-speech"]
---

# qwen-voice - Setup Guide

**Source:** [ada20204/qwen-voice](https://www.skills.sh/ada20204/qwen-voice) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 6 stars, no LICENSE file, `main` branch, last pushed 2026-04-08, SKILL.md and `scripts/` at the root (well-known discovery layout) with a `.qwen-voice/` env template, 11 files.
**Category:** Voice (speech-to-text ASR, text-to-speech TTS, voice cloning for agent chat)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

qwen-voice adds voice understanding and voice replies to agent chats, built for Clawdbot and other agent hosts that support Agent Skills. It provides ASR (voice to text, with optional coarse timestamps via chunking), TTS (text to voice, default voice Cherry) and voice cloning from a single sample. It reads its DashScope API key only from .env files, never from system environment variables.

The single indexed listing carries 229 installs. Scripts run under Python 3.10+ with ffmpeg, and produce Opus .ogg output that is friendly to Telegram voice notes. The repository ships no LICENSE file, so treat the source as all-rights-reserved until the publisher states terms.

## Installation

```bash
npx skills add ada20204/qwen-voice
```

Then set up the environment, copying the template into your user config:

```bash
cp -r .qwen-voice ~/.config/qwen-voice
cp ~/.config/qwen-voice/.env.example ~/.config/qwen-voice/.env
```

Set `DASHSCOPE_API_KEY` in that .env file. User-level config takes precedence over project-level, and system environment variables are intentionally ignored. Requirements are ffmpeg and Python 3.10+.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| qwen-voice | 229 | Add voice to agent chats: ASR speech-to-text, TTS text-to-speech with a preset or cloned voice, and voice cloning from one sample. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Voice is a natural interface for agent chat, and the failure modes are subtle: timestamps that claim word alignment but are really chunk-based, stereo input that must be downmixed, and output codecs the receiving channel rejects. This skill handles those: inputs are converted to mono 16k WAV before ASR, timestamps are chunk-based rather than word-aligned, and output is Opus .ogg for Telegram voice notes. For a Hermes agent, the value is a single dependency-light path (Python plus ffmpeg) with a DashScope key, and a clean separation of the API key from system environment.

## Usage

| You say | What happens |
|---|---|
| "Transcribe this audio clip" | Runs qwen_asr.py on the file and returns text, optionally with coarse timestamps. |
| "Say this back to me in Chinese" | Runs qwen_tts.py with the given text and voice, writing an .ogg file. |
| "Clone my voice from this sample" | Runs qwen_voice_clone.py to build a reusable voice profile, then speaks with it. |
| "Give my agent a voice reply" | The skill adds voice replies to the agent chat host via the installed SKILL.md entrypoint. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ada20204/qwen-voice/main/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| qwen-voice | Pass | Pass | Warn |

The single sampled skill carries Pass on Gen Agent Trust Hub and Socket with a Warn from Snyk, and no Fail cells.

## Limitations

- Snapshot data, verified 2027-01-01: 229 combined installs across 1 indexed listing; 6 GitHub stars; no LICENSE file; last pushed 2026-04-08. Counts drift over time.
- Timestamps are chunk-based, not word-level alignment.
- Requires a DashScope API key set in a .env file; system environment variables are intentionally ignored.
- The repository ships no LICENSE file, so treat the source as all-rights-reserved until the publisher states terms.

## Related

- [Speak - Chatterbox TTS for Agent Output Setup](/hermes/skills/catalog/emzod-speak-setup)
- [Speak Turbo - Local TTS for AI Agents Setup](/hermes/skills/catalog/emzod-speak-turbo-setup)
- [VoiceStudio Skills - Local Voice Platform Setup](/hermes/skills/catalog/voicestudio-setup)
- [Noiz AI Skills - Voice and Speech for Agents](/hermes/skills/catalog/noizai-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Set the key in the user-level .env so project checkouts never carry credentials.
- Convert inputs to mono 16k WAV before ASR if you feed your own files.
- Use voice cloning once to build a profile, then reuse the profile across TTS calls.
- Keep ffmpeg installed; the scripts assume it for audio conversion.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
