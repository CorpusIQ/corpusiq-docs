---
title: "LLM Video Maker - Prompt to MP4 Setup"
description: "goldlegendw80/llm-video-maker: 0.5K combined installs across 2 listings; prompt-driven MP4 generation for social clips and explainers."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/goldlegendw80-llm-video-maker-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "video", "motion graphics", "social media"]
---

# LLM Video Maker - Setup Guide

**Source:** [goldlegendw80/llm-video-maker](https://www.skills.sh/goldlegendw80/llm-video-maker) via skills.sh - 0.5K combined installs across 2 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 43 stars, MIT license, `main` branch, last pushed 2026-06-17, two skills at `skills/make-video/SKILL.md` and `skills/edit-video/SKILL.md` (25 files).
**Category:** Video generation / motion graphics
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 3 Pass, 3 Warn, 0 Fail.

LLM Video Maker turns a single prompt into a finished MP4. It is a prompt-driven, Remotion-style video generator built on the HyperFrames engine, with two skills: make-video runs brief, research, design, storyboard, assets, compose, validate and render, and edit-video re-renders one chapter of an existing video without redoing the whole thing. It targets TikTok, Reels and Shorts (9:16), YouTube (16:9), square (1:1) and custom sizes, with AI voiceover, word-synced captions, music and real assets.

The pipeline pulls real media from Playwright screen recordings, Pexels and Pixabay stock, Giphy and Tenor GIFs, simple-icons logos and Iconify icons, and renders deterministically from an HTML/GSAP composition. Voiceover uses a local Kokoro TTS model with no API key, and every asset is vendored locally with its license so nothing hits the network at render time.

## Installation

```bash
npx skills add GoldLegendW80/llm-video-maker
```

Then ask the agent:

```text
/make-video "30s square promo for my app - funny, high energy, French voiceover"
```

The skill sets up its own tools on the first run (the HyperFrames engine, companion skills and assets). It needs Node 22+, FFmpeg and Google Chrome on the machine first; it checks these via `npx hyperframes@0.6.91 doctor` and stops early if one is missing.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| make-video | 258 | Turn a prompt or brief into a rendered MP4 with voiceover, captions, music and assets. |
| edit-video | 233 | Edit one chapter or scene of an existing video, then re-render and re-verify. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Video is the format agents are worst at producing: it needs a storyboard, timed captions, licensed assets and a real render, not a text description. LLM Video Maker compresses all of that into a deterministic HTML/GSAP pipeline the agent can actually drive, and the split between make-video and edit-video is the right shape: full generation is one path, targeted re-render is another, so an iteration never rebuilds the whole film. The local Kokoro TTS and the vendored-license asset stage are worth studying too: no API key for narration and no network access at render time makes the output reproducible and reviewable. For a Hermes agent producing social clips or demo videos, this is a working path from one line to an MP4.

## Usage

| You say | What happens |
|---|---|
| "/make-video 30s square promo for my app" | Generates a 1:1 promo with captions and voiceover into projects/<id>/. |
| "/edit-video <id> <chapter> make the intro punchier" | Re-renders only the intro chapter. |
| "Turn this codebase into a product video" | Analyzes the code into facts and builds a feature video. |
| "Record my app and make a demo" | Uses Playwright to drive Chrome and record a real demo. |
| "Make a TikTok about the World Cup" | Produces a 9:16 vertical with word-synced captions and TTS. |

## Verification

Confirm the skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/GoldLegendW80/llm-video-maker/main/skills/make-video/SKILL.md | head -12
```

Before the first render, run `npx hyperframes@0.6.91 doctor` to confirm Node 22+, FFmpeg and Chrome are present; the skill stops early if one is missing.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| make-video | Pass | Warn | Warn |
| edit-video | Pass | Pass | Warn |

The sample covers 2 of 2 indexed listings. Both pass the Gen Agent Trust Hub; make-video carries a Socket Warn and both carry a Snyk Warn. The pipeline pulls media from third-party services and runs Node scripts from the repo, so review the fetch-assets and capture-demo scripts and keep rights clearance and compliance on yourself, as the README states.

## Limitations

- Snapshot data, verified 2026-12-19: 491 combined installs across 2 indexed listings; 43 GitHub stars; MIT license; last pushed 2026-06-17. Counts drift over time.
- The skill cannot install its three system prerequisites; Node 22+, FFmpeg and Google Chrome must be on the machine first.
- The first run downloads the HyperFrames engine into node_modules and companion skills into .agents/skills/, plus a roughly 80 MB Kokoro voice model on first voiceover use.
- Richer assets need free API keys (Pexels, Pixabay, Giphy, Tenor, Freesound, OpenAI); without them it falls back to built-in icons and logos.
- Rights clearance and legal disclaimers for generated content are on you, not the pipeline.

## Related

- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [OpenMotion - Open-Source Motion Graphics Studio Setup](/hermes/skills/catalog/nexu-io-openmotion-setup)
- [Agent Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/digitalsamba-agent-video-toolkit-setup)
- [ngrok Agent Skills - Tunnels, Traffic and Webhooks](/hermes/skills/catalog/ngrok-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep outputs in projects/<id>/, which holds the MP4 and every intermediate file so runs are resumable.
- Use /edit-video for one-chapter fixes instead of re-rendering the whole film.
- Skip voiceover entirely (music and captions only) to avoid the one-time Kokoro model download.
- Set PEXELS_API_KEY and IMAGE_GEN=openai to upgrade placeholders to real media and AI images.
- Give the skill a brief.json for repeatable renders; the only required fields are id, platform, story and source.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
