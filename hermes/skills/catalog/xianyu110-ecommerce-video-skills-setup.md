---
title: "Ecommerce Video Skills - Agent Short-Video Setup"
description: "xianyu110/ecommerce-video-skills: 1.5K combined installs across 13 listings; skills that turn product photos into 9:16 ecommerce videos with local ffmpeg."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/xianyu110-ecommerce-video-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "ecommerce", "video generation", "ffmpeg"]
---

# Ecommerce Video Skills - Setup Guide

**Source:** [xianyu110/ecommerce-video-skills](https://www.skills.sh/xianyu110/ecommerce-video-skills) via skills.sh - 1.5K combined installs across 13 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 202 stars, MIT license, `main` branch, last pushed 2026-12-23, one skill per directory under `skills/` with each skill shipping its own `scripts/`, 67 files.
**Category:** ecommerce short-video production (hooks, storyboards, voice-over, ffmpeg render, platform export)
**Quality Tier:** 🟠 Orange. 13 of 13 sampled skills, 3 scanners each: 37 Pass, 1 Warn, 1 Fail.

xianyu110/ecommerce-video-skills is a Chinese-first suite of 13 ecommerce short-video skills that take a product from a few photos to a finished 9:16 video. Unlike prompt-only collections, it ships a working local pipeline: a storyboard.json rendered by edge-tts voice-over and ffmpeg into an MP4 with captions, transitions, ducked BGM and loudness normalization, with no API key required.

The skills cover the whole funnel: hook scripts, selling-point storyboards, model-agnostic image-to-video prompts, subtitle and text effects, platform-specific export, live-stream clipping, unboxing and comparison reviews, multilingual dubbing and cover/title A/B tests. Image-to-video models are optional; every shot has a local Ken Burns fallback, and the skills do not invent any model's prices or parameters.

## Installation

```bash
npx skills add xianyu110/ecommerce-video-skills
```

For Claude Code, use the plugin route: `/plugin marketplace add xianyu110/ecommerce-video-skills`. Manual install: clone the repo, then `cp -r skills/* ~/.claude/skills/` (or `~/.codex/skills/` for Codex, `.cursor/skills/` for Cursor), and `pip install -r requirements.txt` (pillow, numpy, edge-tts). The render pipeline also needs ffmpeg with libass installed separately. Each skill folder carries its own scripts and is independent, so copy only the ones you need.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| hook-3s-script | 139 | Write the first 3 seconds (line, visual, caption) across hook types with a compliance self-check. |
| selling-point-storyboard | 138 | Break selling points into a shot-by-shot storyboard and output a renderable storyboard.json. |
| ai-voiceover-edge-tts | 131 | Generate per-line voice-over with free edge-tts, trimming silence and caching takes. |
| ffmpeg-auto-assemble | 125 | Render storyboard.json into a voiced, subtitled 9:16 MP4 locally with ffmpeg. |
| viral-remake | 122 | Break down a viral product video into structure and beats, then map it to your product. |
| image-to-video-shots | 118 | Turn product photos into image-to-video prompts with a product-identity lock. |
| subtitles-and-text-effects | 115 | Generate ASS/SRT subtitles and text effects that clear platform UI safe zones. |
| platform-spec-export | 114 | Export one master video to each platform's aspect ratio and encoding spec. |
| multi-model-shot-prompts | 113 | Adapt one shot list into prompts for any video model without inventing prices or params. |
| cover-title-ab | 110 | Generate multiple covers and titles, then export A/B test sheets and a record. |
| live-stream-clips | 109 | Find highlights in a livestream and batch-export vertical clips. |
| unboxing-comparison-review | 104 | Structure unboxing and comparison review videos with fair-test rules. |
| multilingual-dubbing | 103 | Localize a product video into multiple languages and render each version. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

This is one of the few ecommerce video suites whose output is a real rendered file, not a prompt suggestion. A Hermes agent can take a storyboard.json all the way to a finished MP4 locally with ffmpeg and edge-tts, which makes it genuinely useful for a builder who wants automation without paying for a cloud video service.

The product-identity lock is the practical differentiator: image-to-video prompts lock shape, colour and logo first, so the generated footage does not drift away from the product being sold. The suite is also honest about models, refusing to invent prices or parameter limits and giving every shot a local fallback.

The pipeline decomposes cleanly, so a Hermes agent can use one skill (hooks, storyboards, subtitles) without the rest, or chain the full flow from hook to export and A/B test. Platform spec export and the safe-zone aware subtitles handle the fiddly per-platform details that otherwise come back as rework.

## Usage

| You say | What happens |
|---|---|
| "Remake this Douyin hit for my product" | Loads viral-remake, breaks the video into beats and outputs a storyboard.json. |
| "Write 8 opening hooks for this thermos" | Loads hook-3s-script and returns variants with a compliance self-check. |
| "Turn my product photos into a 15-second video" | Runs the pipeline from storyboard to a rendered 9:16 MP4 locally. |
| "Export this for Douyin and TikTok Shop" | Loads platform-spec-export and re-encodes to each platform's spec. |
| "Dub this video into English and Indonesian" | Loads multilingual-dubbing and renders each language version. |
| "Clip 8 highlights from this 3-hour stream" | Loads live-stream-clips and batch-exports vertical slices. |
| "Make a cover A/B test" | Loads cover-title-ab and generates cover variants with a test record. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/xianyu110/ecommerce-video-skills/main/skills/hook-3s-script/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/xianyu110/ecommerce-video-skills/main/skills/ffmpeg-auto-assemble/SKILL.md | head -12
```

After installing, verify the local pipeline with the bundled example: `python scripts/assemble.py examples/aura-bottle/storyboard.json -o out/aura.mp4`, then confirm the output MP4 is 1080x1920.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| hook-3s-script | Pass | Pass | Pass |
| selling-point-storyboard | Pass | Pass | Pass |
| ai-voiceover-edge-tts | Pass | Pass | Pass |
| ffmpeg-auto-assemble | Pass | Pass | Fail |
| viral-remake | Pass | Pass | Warn |
| image-to-video-shots | Pass | Pass | Pass |
| subtitles-and-text-effects | Pass | Pass | Pass |
| platform-spec-export | Pass | Pass | Pass |
| multi-model-shot-prompts | Pass | Pass | Pass |
| cover-title-ab | Pass | Pass | Pass |
| live-stream-clips | Pass | Pass | Pass |
| unboxing-comparison-review | Pass | Pass | Pass |
| multilingual-dubbing | Pass | Pass | Pass |

The sample covers all 13 indexed listings. One listing carries a Snyk Fail (ffmpeg-auto-assemble) and one carries a Snyk Warn (viral-remake); everything else passes. The render pipeline runs locally with ffmpeg and edge-tts, and the README flags edge-tts as an LGPL-3.0 dependency, so re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 1,541 combined installs across 13 indexed listings; 202 GitHub stars; MIT license; last pushed 2026-12-23. Counts drift over time.
- The skills are Chinese-first with English included; most SKILL.md descriptions and docs are bilingual, so non-Chinese speakers may hit mixed-language content.
- ffmpeg-auto-assemble carries a Snyk Fail; the pipeline requires a local ffmpeg (with libass) and edge-tts (LGPL-3.0), which the user installs separately.
- The final render is local Python plus ffmpeg; image-to-video models are optional and only needed when you want generated footage rather than the Ken Burns fallback.
- Platform export specs change over time; the README directs you to check each platform's official rules before uploading.

## Related

- [Video Agent Skills - Video Production for Agents](/hermes/skills/catalog/video-agent-skills-setup)
- [Council Skills - Multi-Model Code Review and Build Setup](/hermes/skills/catalog/chaseai-yt-council-setup)
- [ARIS Skills - Autonomous ML Research Setup](/hermes/skills/catalog/auto-claude-code-research-in-sleep-setup)
- [Auto-Editor Skills - Video & Audio Editing Setup](/hermes/skills/catalog/auto-editor-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install ffmpeg with libass first; the render pipeline is the value, and it fails without it.
- Run the aura-bottle example (`python scripts/assemble.py examples/aura-bottle/storyboard.json -o out/aura.mp4`) to verify the pipeline before your own product.
- Keep one storyboard.json per video; every downstream skill (voice, subtitles, export, dubbing) consumes it.
- Use multi-model-shot-prompts only when you actually have an image-to-video model; otherwise the local Ken Burns fallback covers every shot.
- Pass `--lang en` with a listed voice to render an English version from the same storyboard.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
