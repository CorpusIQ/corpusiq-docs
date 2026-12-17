---
title: "MoneyPrinterTurbo - AI Short Video Generator Setup"
description: "harry0703/moneyprinterturbo: 0.4K combined installs across 1 listing; topic-to-video AI workflow with script, stock clips, captions and TTS."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/harry0703-moneyprinterturbo-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "video generation", "short-form video", "tts"]
---

# MoneyPrinterTurbo - Setup Guide

**Source:** [harry0703/moneyprinterturbo](https://www.skills.sh/harry0703/moneyprinterturbo) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 149,462 stars, MIT license, `main` branch, last pushed 2026-12-17, a single SKILL.md at docs/skill/SKILL.md (skill name moneyprinterturbo-video).
**Category:** AI video generation / topic-to-video short-form content
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

harry0703/MoneyPrinterTurbo is a one-stop AI short-video generator: from a topic or keyword it writes the script, matches stock footage, generates subtitles and background music, and composes an HD video. The repo ships a Streamlit Web UI, an API, a CLI and desktop builds for macOS, Windows and Linux.

The indexed skill (moneyprinterturbo-video) is an agent-facing wrapper at docs/skill/SKILL.md: it has the agent handle installation, configuration reuse, generation and final MP4 delivery end to end, asking only for missing API credentials. The main README is in Chinese, with English and Japanese translations shipped alongside.

## Installation

The README has no npx skills line. The skills.sh listing command is:

```bash
npx skills add harry0703/moneyprinterturbo
```

For the product itself (Python 3.11 or newer, Windows/macOS/Linux), the pip route:

```bash
python -m pip install mpt
mpt webui
```

Or use the README's agent route, which points an agent at the skill directly:

```text
Use this Skill: https://raw.githubusercontent.com/harry0703/MoneyPrinterTurbo/main/docs/skill/SKILL.md
Generate a video on the topic "how AI changes everyday life".
```

Docker and source (uv) deployment are also documented; the desktop ZIP builds are the no-install option.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| moneyprinterturbo-video | 421 | Generate a finished video from a topic, title, idea, prompt or script: short-form, voice-over, educational, marketing and stock-footage videos, with install, generation and MP4 delivery handled end to end. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The skill turns one prompt into a finished MP4 without stopping at instructions. Its required behavior tells the agent to execute rather than plan, ask only for missing credentials, run the helper as one long foreground command, and deliver the file path at the end. Defaults (a Chinese 9:16 portrait video with Pexels footage, Edge TTS, subtitles and background music) make a zero-config first render possible.

For Hermes agents this is a long-running job, not a chat turn: it needs terminal, network, filesystem and long-running command support, and uv on macOS or Windows. That makes it a natural fit for agents that can hold a 20-minute foreground command and resume a session ID rather than poll.

## Usage

| You say | What happens |
|---|---|
| "Generate a video about how AI changes daily life." | Installs or reuses config, generates the video, and returns the MP4 path. |
| "Make a 16:9 English video about ocean conservation." | Overrides the defaults for landscape and English. |
| "Create videos from these three topics in a batch." | Runs batch generation from the topic list. |
| "The last generation failed, fix it." | Reads the short error and retries the helper command. |
| "Which API keys am I missing?" | Identifies missing credentials and asks for them once. |
| "Where is the finished MP4?" | Locates and delivers the file from storage/tasks. |

## Verification

Probe the skill before installing. The SKILL.md under docs/skill/ returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/harry0703/MoneyPrinterTurbo/main/docs/skill/SKILL.md | head -20
```

The helper is the adjacent mpt_agent.py; the skill invokes it by relative filename with the skill directory as the working directory.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| moneyprinterturbo-video | Pass | Pass | Fail |

The sample covers 1 of 1 indexed listings. The Fail cell is Snyk on moneyprinterturbo-video; the Gen Agent Trust Hub and Socket both Pass.

## Limitations

- Snapshot data, verified 2026-12-16: 421 combined installs across 1 indexed listing; 149,462 GitHub stars; MIT license; last pushed 2026-12-17. Counts drift over time.
- The last-pushed date (2026-12-17) is one day after the snapshot date (2026-12-16); it is carried verbatim from the repo metadata.
- The main README is in Chinese, with English and Japanese translations; it has no npx skills line.
- A large provider surface: many LLM, TTS and video-material providers are supported, and each paid service needs its own API key.
- Python 3.11 or newer is required; a GPU is optional but recommended for local transcription and batch generation.
- The official PyPI package is mpt (maintained by harry0703); a third-party package named MoneyPrinterTurbo also exists on PyPI.

## Related

- [TikTok Video Skills - Short-Form Video Suite Setup](/hermes/skills/catalog/tiktok-video-skills-setup)
- [OpenMontage Video Production Skills - Setup Guide](/hermes/skills/catalog/openmontage-video-skills-setup)
- [Explainer Video Skills - Script to Render Setup](/hermes/skills/catalog/explainer-video-skills-setup)
- [YouTube Content - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/youtube-content-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the docs/skill/SKILL.md agent route when you want the agent to own install and delivery end to end.
- Edge TTS is free and needs no API key; start there before wiring paid TTS providers.
- Use the desktop builds for a GUI-first experience on macOS, Windows or Ubuntu.
- Watch the 100-task and 1 MiB limits on CLI batch files.
- Set MPT_HOME to relocate config and output; generated videos land in storage/tasks.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
