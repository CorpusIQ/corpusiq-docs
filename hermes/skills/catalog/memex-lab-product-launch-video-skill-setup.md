---
title: "Product Launch Video Skill - Remotion Launch Film Setup"
description: "memex-lab/product-launch-video-skill: 0.4K combined installs across 2 listings; a Remotion skill for cinematic product launch videos and Gemini TTS."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/memex-lab-product-launch-video-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "remotion", "product launch", "video", "tts"]
---

# Product Launch Video Skill - Setup Guide

**Source:** [memex-lab/product-launch-video-skill](https://www.skills.sh/memex-lab/product-launch-video-skill) via skills.sh - 0.4K combined installs across 2 indexed listings; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 33 stars, MIT license, `main` branch, last pushed 2026-06-01, two skill folders (skills/product-launch-video and skills/gemini-tts), 7 files.
**Category:** Cinematic product launch video generation with Remotion
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 1 Warn, 1 Fail.

Product Launch Video Skill helps an agent turn a rough product brief, screenshots, demo recordings, photos or brand assets into a storyboarded, art-directed Remotion launch video. It is built for work that needs more than animated slides: stronger concepting, sharper pacing, deliberate motion, generated assets, voiceover direction and final render review.

The main skill, product-launch-video, drives the full production workflow. gemini-tts is an optional reference workflow for Gemini TTS narration that you can replace with ElevenLabs, OpenAI TTS, local TTS or any other audio pipeline. Both skills are published by Memex Lab.

## Installation

```bash
npx skills add memex-lab/product-launch-video-skill --skill product-launch-video
```

Install the recommended Remotion companion skill:

```bash
npx skills add remotion-dev/skills --skill remotion-best-practices
```

Install the optional Gemini TTS reference skill:

```bash
npx skills add memex-lab/product-launch-video-skill --skill gemini-tts
```

gemini-tts needs Node.js 18+, ffmpeg, @google/genai, internet access and a GEMINI_API_KEY.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| product-launch-video | 343 | Plan and build a storyboarded, art-directed Remotion launch video from a product brief. |
| gemini-tts | 88 | Generate narration with Gemini TTS: 70+ languages, style and emotion control, 30 prebuilt voices. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Launch videos are high-stakes marketing output, and the failure modes are specific: slides that animate but do not feel cinematic, pacing that drags, typography that clashes, and voiceover that does not land on the beat. This skill encodes the production discipline that separates a real launch film from a deck on wheels.

The workflow forces decisions in the right order: understand the product and audience, choose a visual direction before writing code, then write storyboard.json as the production blueprint and only add generated images, video inserts and audio when they strengthen the story. That order prevents the common trap of rendering early and concepting late.

The final review stage covers pacing, typography, scene variety, audio sync and render quality before delivery, and the optional gemini-tts reference gives an agent a working narration path without locking it into one vendor.

## Usage

| You say | What happens |
|---|---|
| "Create a launch video for our product" | Loads product-launch-video and runs the full brief-to-render workflow. |
| "Make a 45-second launch video for our headphones" | Loads product-launch-video and sizes the storyboard to the duration and audience. |
| "Generate a voiceover for this script" | Loads gemini-tts and produces narration with style and emotion control. |
| "Storyboard my launch before you render anything" | Loads product-launch-video and writes storyboard.json as the blueprint first. |
| "Review the render pacing and audio sync" | Loads product-launch-video and checks pacing, typography and sync before delivery. |

## Verification

Confirm the two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/memex-lab/product-launch-video-skill/main/skills/product-launch-video/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/memex-lab/product-launch-video-skill/main/skills/gemini-tts/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| product-launch-video | Pass | Pass | Pass |
| gemini-tts | Fail | Pass | Warn |

The sample shows 4 Pass, 1 Warn and 1 Fail across the two listings. gemini-tts carries the Fail (Gen Agent Trust Hub) and the Warn (Snyk), while product-launch-video passes all three. gemini-tts calls an external TTS API with your GEMINI_API_KEY, so review it before use.

## Limitations

- Snapshot data, verified 2026-12-29: 431 combined installs across 2 indexed listings; 33 GitHub stars; MIT; last pushed 2026-06-01. Counts drift over time.
- Final quality depends on the tools available to the agent environment: Remotion for rendering, plus image, video and audio generation.
- gemini-tts needs Node.js 18+, ffmpeg, @google/genai, internet access and a GEMINI_API_KEY.
- gemini-tts carries a Gen Agent Trust Hub Fail verdict, so treat the optional narration path with extra care.
- The repository was last pushed 2026-06-01, so it is a small, slower-moving project.

## Related

- [SaaS Product Demo Video - Remotion Skill Setup](/hermes/skills/catalog/noamdorr-saas-product-demo-video-setup)
- [Create Promo Video - Remotion Skill Setup](/hermes/skills/catalog/alentodorov-create-promo-video-setup)
- [Remotion Motion Graphics Skill - Agent Video Setup](/hermes/skills/catalog/remotion-motion-graphics-skill-setup)
- [Remotion Motion Graphics - Video Graphics Skill Setup](/hermes/skills/catalog/fernandokaraka-remotion-motion-graphics-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install remotion-best-practices alongside for stronger Remotion implementation guidance.
- Write storyboard.json as the production blueprint before generating any assets.
- Choose a visual direction before writing code; concepting after render is rework.
- Swap gemini-tts for ElevenLabs or local TTS if you already have an audio pipeline.
- Review pacing, typography, scene variety and audio sync before delivery, not after.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
