---
title: "Talking Head Skills - AI Presenter Film Setup"
description: "iart-ai/talking-head-skills: 1.5K combined installs across 1 indexed listing; generates talking-head films from photos, a voice and a script."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/talking-head-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-09"
tags: ["hermes skill", "agent skill", "skill setup", "video", "avatar", "talking head"]
---

# Talking Head Skills - Setup Guide

**Source:** [iart-ai/talking-head-skills](https://www.skills.sh/iart-ai/talking-head-skills) via skills.sh - 1.5K combined installs across 1 indexed listing; first seen December 9, 2026 (Dec 9 morning sweep)

**GitHub:** [iart-ai/talking-head-skills](https://github.com/iart-ai/talking-head-skills), 2 stars, MIT license, branch main, last pushed 2026-11-11, not archived. The talking-head skill lives under skills/talking-head/ with a references/workflow.md, scripts/ (core, pipeline, prepare-person, providers, render, talking-head), templates/visuals.mjs, an examples/one-idea/ walkthrough and a test/ suite.

**Category:** Talking-head film generation from photos, a voice and a script.

**Quality Tier:** 🟢 Green. 3 Pass, 0 Warn, 0 Fail across 1 sampled skill; the single listing passes all three auditors.

talking-head-skills makes a video with your face, your voice and your words. Give the agent your own photos and a voice recording, or a self-recorded video, and it produces AI talking-head shots from a new script using fal MiniMax H3 for the on-camera performance and ElevenLabs for the voice, then composites narration and editable motion graphics and renders an MP4 locally.

It is a single listing with 1,536 installs. The workflow is clone the voice once, plan which lines need a face, generate each line, transcribe the returned video to check the words, then draw and render. A single self-recorded video can supply both the photos and the voice sample, and the prepare-person script extracts face frames and audio locally with no API calls.

## Installation

```bash
npx skills add iart-ai/talking-head-skills
```

Or use it as a Claude Code plugin:

```text
/plugin marketplace add iart-ai/talking-head-skills
/plugin install talking-head-skills
```

You need a FAL_KEY with credits (MiniMax H3), an ELEVENLABS_API_KEY with voice-cloning access, 1-9 photos of the same person (or a self-recorded video), a clean voice recording or an existing voice ID, and Node.js 22+ with pnpm and FFmpeg/ffprobe.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| talking-head | 1,536 | Create AI talking-head films from photos and a voice, or from a self-recorded video, with narration and editable motion graphics. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

This skill folds the full presenter-video pipeline, clone, plan, speak and film, check the words, draw and render, into one deterministic workflow an agent can drive from the CLI. What makes it notable is the verification layer: it transcribes the generated shots and diffs them against the script, emits a verification.json of word differences, and a render-report.json of outstanding transcript flags, so the agent reviews likeness and lip sync instead of trusting the model. Editable visuals.mjs artwork means changing graphics and re-rendering does not call a model or cost money, and re-running the same generate command resumes completed work instead of paying for the same take twice. For an agent that must produce presenter videos, avatars or scripted on-camera clips, it turns an opaque model call into a reviewable, resumable build.

## Usage

| You say | What happens |
|---|---|
| Use portrait.jpg and my voice recording to make a short introduction | It clones the voice, plans the film, generates on-camera lines and renders an MP4. |
| Here is me.mov, make an AI version of me delivering this script | prepare-person extracts face frames and audio, then it generates and renders the new script. |
| Explain the steps with motion graphics and bring me back for the close | It composites editable Canvas artwork over the speaking shots and interleaves on-camera closes. |
| Reuse my existing ElevenLabs voice ID | It skips cloning and uses the provided voice ID for synthesis. |
| Add graphics to this existing recording without new speech | It uses a recording-editing workflow rather than generating new on-camera footage. |
| Resume my interrupted render | Re-running the same generate command reuses completed audio and video instead of resubmitting. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/iart-ai/talking-head-skills/main/skills/talking-head/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/iart-ai/talking-head-skills
```

The SKILL.md and the skills.sh source page both resolve (both return 200).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-09) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| talking-head | Pass | Pass | Pass |

The single sampled listing passes all three auditors. 1 of 1 listings sampled. Photos and reference speech are uploaded to fal, and voice samples and text are sent to ElevenLabs; the included .gitignore excludes inputs/, runs/, .env and voice.json.

## Limitations

- Snapshot data, verified 2026-12-09: 1,536 combined installs across 1 indexed listing; 2 GitHub stars; MIT license; last pushed 2026-11-11. Counts drift over time.
- Early release: the sample verifies the real TTS to H3 to transcription to render path, but voice-clone creation and recovery are covered by mocked-provider tests.
- H3 does not guarantee exact audio reproduction or frame-perfect lip sync; review likeness, delivery and joins before sharing.
- Paid calls bill fal and ElevenLabs accounts; the MIT license covers the repo code, not free model inference.
- You must have permission to use the likeness and voice; provider terms and uploaded assets retain their own terms.

## Related

- [Motionmaxxing - Motion Graphics Polish for AI Video](/hermes/skills/catalog/tejashmakwana-motionmaxxing-setup)
- [Video Shotcraft - Cinematic Product Video Skill Setup](/hermes/skills/catalog/video-shotcraft-setup)
- [Ecliptic AI Skills - Beat-Synced Video Editing Setup](/hermes/skills/catalog/ecliptic-ai-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run generate with --dry-run first for local validation only; it uploads nothing and makes no paid API calls.
- Set --max-video-seconds to cap H3 output seconds, the real cost driver, rather than trying to budget dollars.
- Extract a self-recorded video with prepare-person first; it samples frames and audio locally with no API keys.
- Re-run the same generate command with the same output folder to resume instead of paying for the same take again.
- Review verification.json and render-report.json before publishing; likeness and lip sync are your call, not the model's.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
