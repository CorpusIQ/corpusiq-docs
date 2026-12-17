---
title: "Remotion Ads - Instagram Reels and Carousel Ad Setup"
description: "maartenlouis/remotion-ads: 0.4K combined installs across 1 listing; Remotion video ads and explainers with ElevenLabs voiceover and captions."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/maartenlouis-remotion-ads-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "remotion", "video ads", "elevenlabs"]
---

# Remotion Ads - Setup Guide

**Source:** [maartenlouis/remotion-ads](https://www.skills.sh/maartenlouis/remotion-ads) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 76 stars, MIT license, `main` branch, last pushed 2026-05-06, a single SKILL.md at the repo root with references/ and scripts/ trees.
**Category:** Remotion video ads / Instagram Reels
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

maartenlouis/remotion-ads is a Claude Code skill for producing video ads and explainer videos with Remotion, ElevenLabs voiceover and animated word-by-word captions. It covers four formats: Instagram Reels at 9:16 (1080x1920, 15-60s), an Ohneis beat-driven reel variant (15-45s), website explainers at 16:9 (1920x1080, 60-160s) and static carousels at 4:5 (1080x1350, 5-10 slides).

The skill is scene-driven: a JSON spec describes scenes, `scripts/generate.js` produces per-scene MP3s with word-level caption timestamps, and a Remotion composition renders the final video. A URL-to-video workflow extracts scenes directly from a web page.

## Installation

Install as a Claude Code skill, or add the folder to your project:

```bash
claude skill install remotion-ads
```

Inside your Remotion project, install the prerequisites:

```bash
npm install remotion @remotion/cli @remotion/bundler @remotion/google-fonts
```

Add captions support and canvas (optional):

```bash
npx remotion add @remotion/captions
npm install canvas
```

Set API keys in a `.env.local` file: `ELEVENLABS_API_KEY` for voiceover and `GEMINI_API_KEY` (optional) for AI icon generation.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| remotion-ads | 400 | Create Instagram Reels, carousels and explainer videos with Remotion, ElevenLabs voiceover and animated word-by-word captions. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Video ads are tedious to produce by hand because the format rules (aspect ratio, duration, scene count, safe zones) vary per platform. This skill encodes those rules and reduces production to a scene JSON plus a render step, which fits how an agent works: write structured input, run a deterministic script, emit an artifact.

For Hermes agents the value is a repeatable pipeline. ElevenLabs voiceover with word-level timestamps drives animated captions automatically, and the URL-to-scenes script turns a web page into a scene structure with source annotations for review. Brand config, copy frameworks, transitions and pronunciation dictionaries live as reference docs the agent can load on demand.

## Usage

| You say | What happens |
|---|---|
| "Create a reel ad for this product" | Writes scene JSON and renders a 9:16 1080x1920 reel. |
| "Build a carousel from this content" | Produces a 4:5 1080x1350 carousel with 5-10 slides. |
| "Make an explainer video for this page" | Extracts scenes from the URL and renders a 16:9 explainer. |
| `node scripts/generate.js --scenes scenes.json --with-timestamps` | Generates ElevenLabs voiceover with word timestamps and captions JSON. |
| "Add word-by-word captions" | Renders animated captions via @remotion/captions. |

## Verification

Probe the skill before installing. The SKILL.md at the repo root returns 200 on the `main` branch and carries the `remotion-ads` name:

```bash
curl -fsSL https://raw.githubusercontent.com/maartenlouis/remotion-ads/main/SKILL.md | head -8
```

The repo also ships references/ docs (formats, voiceover, captions, carousels, paid ads, music) and scripts/ for voiceover, URL-to-scenes and Suno music generation.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| remotion-ads | Pass | Pass | Warn |

The sample covers 1 of 1 indexed listings. remotion-ads passes the Gen Agent Trust Hub and Socket, with a Warn on Snyk. The Snyk flag most often reflects the dependency surface of the Node scripts; re-check the skills.sh security page before production use.

## Limitations

- Snapshot data, verified 2026-12-16: 400 combined installs across 1 indexed listing; 76 GitHub stars; MIT license; last pushed 2026-05-06. Counts drift over time.
- Requires an existing Remotion project and Node tooling; the skill does not bootstrap one from scratch.
- ElevenLabs voiceover needs an API key; background music via Suno is a separate integration.
- Formats are constrained to the four presets (Reels, Ohneis Reels, explainers, carousels).
- Snyk verdict is Warn, so review the security page before production use.

## Related

- [Remotion Best Practices - Setup Guide](/hermes/skills/catalog/remotion-best-practices-setup)
- [Remotion Motion Graphics Skill - Agent Video Setup](/hermes/skills/catalog/remotion-motion-graphics-skill-setup)
- [iArt Ad Video Skills - Ad Creative and Launch Films Setup](/hermes/skills/catalog/iart-ad-video-skills-setup)
- [Ootto Content Skills - Instagram Reels Factory Setup](/hermes/skills/catalog/ootto-content-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Copy `references/brand-config-template.md` to `references/brand-config.md` first so colors, fonts and voice presets stay consistent across renders.
- Set up a pronunciation dictionary (`assets/dictionaries/template.pls`) for brand-specific terms before generating voiceover.
- Use `scripts/url-to-scenes.js --format reels` to draft a reel from a landing page, then review before generating audio.
- Regenerate a single scene with `--scene scene2` instead of re-rendering the whole voiceover.
- Validate timing with `node scripts/generate.js --validate public/audio/ad-example/` before the final render.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
