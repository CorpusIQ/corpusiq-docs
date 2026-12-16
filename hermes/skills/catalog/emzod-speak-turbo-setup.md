---
title: "Speak Turbo - Local TTS for AI Agents Setup"
description: "emzod/speak-turbo: 1.0K combined installs across 2 listings; local text-to-speech engine with ~90ms to first sound."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/emzod-speak-turbo-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "text-to-speech", "tts", "voice", "local"]
---

# Speak Turbo - Setup Guide

**Source:** [emzod/speak-turbo](https://www.skills.sh/emzod/speak-turbo) via skills.sh - 1.0K combined installs across 2 indexed listings; first seen Dec 15, 2026 (evening sweep)
**GitHub:** 21 stars, MIT license, `main` branch, last pushed 2026-02-21, a single `SKILL.md` at the repo root with a `speakturbo/` Python package and a `speakturbo-cli/` Rust binary.
**Category:** Local text-to-speech / voice for agents
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 0 Warn, 2 Fail.

`emzod/speak-turbo` is an ultra-fast local text-to-speech engine for AI agents, promising about 90ms to first sound. It runs entirely on-device: a small Rust CLI (about 2.2MB) streams text to a Python plus MLX daemon over HTTP on port 7125, which synthesizes audio locally and plays it through rodio. No cloud TTS call, no network round-trip.

The skill exposes a `speakturbo` command with eight bundled voices and a quiet mode, plus a health endpoint at `http://127.0.0.1:7125/health`. It is built on Pocket TTS and targets Apple Silicon; cold start takes a few seconds while the model loads.

## Installation

For AI agents (Claude Code, Cursor, Windsurf):

```bash
npx skills add EmZod/Speak-Turbo
```

CLI only:

```bash
pip install pocket-tts uvicorn fastapi
cd speakturbo-cli && cargo build --release
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| speakturbo-tts | 1,023 | Ultra-fast local text-to-speech, about 90ms to first sound, with eight bundled voices. |
| speakturbo | 4 | The speakturbo CLI and streaming daemon served over HTTP on port 7125. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Voice output for an agent usually means a cloud TTS round-trip with latency, cost and a privacy surface. Speak Turbo keeps synthesis on-device, which matters for any Hermes deployment where spoken replies must be fast and data must stay local.

The architecture is a clean pattern: a tiny Rust CLI front end over an HTTP socket to a Python plus MLX daemon, with a health endpoint for supervision. An agent can treat the daemon as a service to poll rather than a blocking call.

For builders, the repo demonstrates how to package a binary plus a skill in one install, and the health-check endpoint is exactly the kind of hook a Hermes agent can use to verify the voice path before speaking.

## Usage

| You say | What happens |
|---|---|
| "Talk to me" | speakturbo-tts synthesizes the reply locally in about 90ms to first sound. |
| "Save that to a WAV file" | `speakturbo "Hello" -o out.wav` writes the audio to out.wav. |
| "Which voices are available?" | `speakturbo --list-voices` shows the eight bundled voices. |
| "Is the daemon running?" | `curl http://127.0.0.1:7125/health` confirms the local endpoint. |
| "Run quietly" | `speakturbo "Hello" -q` runs in quiet mode. |
| "Unstick the daemon" | `pkill -f "daemon_streaming"` restarts a stuck background process. |

## Verification

Probe before installing. The SKILL.md and README return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/emzod/speak-turbo/main/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/emzod/speak-turbo/main/README.md | head -30
```

The repo is a single skill: `SKILL.md` at the root, a `speakturbo/` Python package with a streaming daemon and tests, and a `speakturbo-cli/` Rust binary. Confirm the daemon is reachable with the health check before wiring voice output in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| speakturbo-tts | Fail | Pass | Pass |
| speakturbo | Fail | Pass | Pass |

The sample covers 2 of 2 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 1,027 combined installs across 2 indexed listings; 21 GitHub stars; MIT; last pushed 2026-02-21. Counts drift over time.
- Both listings fail the Gen Agent Trust Hub check (Socket and Snyk pass), which is why the tier is Orange; review the security pages before production use.
- The engine targets Apple Silicon; behavior on other platforms is not documented in the README.
- Cold start takes 2 to 5 seconds while the model loads, so the first utterance is not instant.
- The repo has not been pushed since 2026-02-21, so treat the skill as stable but aging.

## Related

- [Deepgram Skills - Speech and Voice Agent Suite](/hermes/skills/catalog/deepgram-skills-setup)
- [Noiz AI Skills - Voice and Speech for Agents](/hermes/skills/catalog/noizai-skills-setup)
- [Marswave Skills - Voice, TTS and Slides Setup](/hermes/skills/catalog/marswaveai-skills-setup)
- [VoiceStudio Skills - Local Voice Platform Setup](/hermes/skills/catalog/voicestudio-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the CLI with the skill so the `speakturbo` command is available when the agent routes speech through it.
- Poll `http://127.0.0.1:7125/health` before the first utterance; the daemon is the single point of failure.
- Expect the first run to take 2 to 5 seconds as the model loads, then subsequent utterances hit the ~90ms target.
- Use `-o out.wav` to capture audio deterministically for tests instead of relying on the speaker.
- On Apple Silicon, keep the Python plus MLX daemon warm between requests to avoid cold-start stalls.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
