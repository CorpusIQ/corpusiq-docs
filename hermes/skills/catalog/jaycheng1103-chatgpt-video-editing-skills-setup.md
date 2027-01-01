---
title: "ChatGPT Video Editing Skills - Short-Form Editor Setup"
description: "jaycheng1103/chatgpt-video-editing-skills: 1.0K combined installs across 2 listings; a two-skill workflow that cuts vertical short videos."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jaycheng1103-chatgpt-video-editing-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "short-form"]
---

# ChatGPT Video Editing Skills - Setup Guide

**Source:** [jaycheng1103/chatgpt-video-editing-skills](https://www.skills.sh/jaycheng1103/chatgpt-video-editing-skills) via skills.sh - 1.0K combined installs across 2 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 672 stars, MIT license, `main` branch, last pushed 2026-11-24, two skills under `skills/<name>/SKILL.md` with references and scripts, 28 files.
**Category:** Short-form video editing (vertical Reels, Shorts and TikTok, transcription, captions, effects)
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 3 Pass, 1 Warn, 2 Fail.

jaycheng1103's chatgpt-video-editing-skills is a two-skill workflow that turns raw footage into vertical short-form video. The README is written in Traditional Chinese, but the two skills themselves (and their SKILL.md descriptions) are in English. One skill handles environment setup and the other handles the edit, split across a documented seven-step workflow.

The setup skill (chatgpt-video-editing-setup) checks the machine, connects ElevenLabs (hosted MCP) and HyperFrames By HeyGen, and installs FFmpeg, video-use, a subtitle font and the ElevenLabs API key file. The editor skill (chatgpt-short-video-editor) transcribes with ElevenLabs Scribe v2, suggests cuts, studies a reference short, then cuts a vertical Reel/Short/TikTok with subtitles, a 720p preview and a verified 1080x1920 final.

## Installation

Install with the skills CLI; the README recommends the full-depth install and offers an all-skills variant:

```bash
npx skills add Jaycheng1103/chatgpt-video-editing-skills --full-depth
npx skills add Jaycheng1103/chatgpt-video-editing-skills --all --full-depth
```

Update or remove by skill name, and add `--global` for a global install:

```bash
npx skills update chatgpt-video-editing-setup chatgpt-short-video-editor
npx skills remove chatgpt-video-editing-setup chatgpt-short-video-editor
```

Prerequisites are macOS or Linux with a file-and-terminal-capable agent, an ElevenLabs account, and Node.js 22 or newer for HyperFrames rendering. The setup skill installs the rest (uv, Agent Reach, video-use, FFmpeg, a subtitle font, Pillow) in one approved pass.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| chatgpt-short-video-editor | 499 | Steps 3-7 of the workflow: transcribe with ElevenLabs Scribe v2, suggest cuts, study a reference short, then cut a vertical short with subtitles, a 720p preview and a verified 1080x1920 final. |
| chatgpt-video-editing-setup | 467 | Steps 1-2: check the machine, connect ElevenLabs and HyperFrames skills, install FFmpeg, video-use, the subtitle font and the ElevenLabs key file in one approved pass. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Short-form video is a workflow where the outcome is a real file, not a suggestion, and this suite is built around that: every step ends in a verified artifact (a transcript with timecodes, an EDL, a 720p preview, a 1080x1920 final that passed decode checks). The skills even spell out that a plan is not a completed edit and a preview is not a final deliverable.

The two-skill split is a clean design for Hermes builders: one skill owns the environment (checks and installs, with backups before repairs) and one owns the edit. That keeps a long, fiddly setup out of the editing skill and lets the setup skill refuse to touch media it should not.

The guardrails are worth copying: original footage is never overwritten, everything lands in an edit/ directory next to the source, the API key is never printed or pasted into chat, and media upload requires explicit consent first. The security scan does flag Fail cells, so review those before production use.

## Usage

| You say | What happens |
|---|---|
| "Set up my short-video editing environment" | Loads chatgpt-video-editing-setup, checks the machine and installs the toolchain after one approval. |
| "Cut this video into a vertical short" | Loads chatgpt-short-video-editor and walks through transcript, cuts and preview. |
| "Add subtitles in the style of this Reel" | Loads the editor skill, studies the reference short and applies its caption style. |
| "Transcribe this clip with timecodes" | Uses ElevenLabs Scribe v2 to produce a timecoded transcript. |
| "Export my approved cut at 1080x1920" | Renders the final and verifies cut points, representative frames and full decode. |
| "Fix my half-installed video-use checkout" | Loads the setup skill, backs up the changes and repairs the checkout. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jaycheng1103/chatgpt-video-editing-skills/main/skills/chatgpt-short-video-editor/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/jaycheng1103/chatgpt-video-editing-skills/main/skills/chatgpt-video-editing-setup/SKILL.md | head -8
```

After installing, ask the setup skill to check the environment (it changes nothing on the first pass) before any edit. The README is Traditional Chinese; the two SKILL.md files are English.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| chatgpt-short-video-editor | Pass | Pass | Warn |
| chatgpt-video-editing-setup | Fail | Pass | Fail |

The sample covers 2 of 2 indexed listings, with 3 Pass, 1 Warn and 2 Fail across the three scanners. chatgpt-video-editing-setup carries Fail on both Gen Agent Trust Hub and Snyk, and chatgpt-short-video-editor carries a Warn on Snyk. The setup skill runs install scripts and writes an API key file, which is the highest-risk surface, so read its security-and-verification reference before use.

## Limitations

- Snapshot data, verified 2027-01-01: 966 combined installs across 2 indexed listings; 672 GitHub stars; MIT; last pushed 2026-11-24. Counts drift over time.
- The setup skill carries Fail verdicts on Gen Agent Trust Hub and Snyk; it runs install scripts and writes an API key file, so review its security reference first.
- macOS or Linux only; local rendering needs Node.js 22 or newer for HyperFrames.
- ElevenLabs transcription uses your account credits; free-tier monthly quota is limited, and a local Whisper fallback is lower-accuracy.
- The README is written in Traditional Chinese and uses the Jaycheng1103 casing for install commands; the skills.sh source is lowercase jaycheng1103.
- The repository is a community, non-official project unaffiliated with OpenAI, HyperFrames, ElevenLabs, FFmpeg or Adobe.

## Related

- [Auto-Editor Skills - Video & Audio Editing Setup](/hermes/skills/catalog/auto-editor-setup)
- [CapCut CLI - Agent-Driven Video Editing Setup](/hermes/skills/catalog/capcut-cli-setup)
- [MakeMyClip Editor - Agent Video Editing Setup](/hermes/skills/catalog/makemyclip-editor-setup)
- [Claude Video Editing Skills - Local Video Editor Setup](/hermes/skills/catalog/viprasol-tech-claude-video-editing-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with the setup skill and approve the single install pass; it backs up any half-finished video-use checkout before repairing it.
- Keep the original footage untouched: everything the editor produces lands in edit/ next to the source.
- Never paste the ElevenLabs key into chat; the setup skill writes a protected key file for you.
- Approve the 720p preview before the 1080x1920 final render, and treat the render as done only after decode checks pass.
- Use the setup skill for anything missing (FFmpeg, font, video-use, credentials) and the editor skill only for the cut.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
