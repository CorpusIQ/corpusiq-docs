---
title: "ChanJing FrameVideo Skills - HTML Video Compositions Setup"
description: "chanjing-ai/framevideo: 3.7K combined installs across 20 listings; FrameVideo skills for HTML video compositions, animation and voiceover."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/chanjing-ai-framevideo-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "video", "html animation", "framevideo"]
---

# ChanJing FrameVideo - Setup Guide

**Source:** [chanjing-ai/framevideo](https://www.skills.sh/chanjing-ai/framevideo) via skills.sh - 3.7K combined installs across 20 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-07-24, one skill per top-level folder under `skills/` (SKILL.md plus references, palettes, scripts and assets), 122 files.
**Category:** HTML video composition and animation (FrameVideo authoring, captions, voiceovers, Chanjing digital humans, and adapter patterns for GSAP, Lottie, Anime.js, Three.js, Tailwind, WebGPU and WAAPI)
**Quality Tier:** 🟡 Yellow. 20 of 20 sampled skills, 3 scanners each: 47 Pass, 13 Warn, 0 Fail.

FrameVideo is an HTML-based video composition editor from chanjing-ai. The suite covers composition authoring (framevideo), the CLI dev loop (framevideo-cli), asset preprocessing (framevideo-media), SSML voiceover authoring, registry blocks and components, and visual QA. A second family of skills documents deterministic adapter patterns for GSAP, Lottie, Anime.js, Three.js, Tailwind, TypeGPU and the Web Animations API, so an agent uses the correct seek-safe idiom for each library instead of guessing.

Chanjing-specific skills add OAuth, digital-human synthesis and website-to-video capture. The 20 indexed listings range from 52 to 209 installs, and each skill ships as a top-level folder under `skills/` with its own references and assets. The repository carries no LICENSE file, so treat the source as all-rights-reserved until the publisher states terms.

## Installation

The repository README was not captured for this guide, so no install command from the README is documented here. The skills.sh listing command installs the suite:

```bash
npx skills add chanjing-ai/framevideo
```

Each skill is a top-level folder under `skills/`, so you can also copy a single folder into the agent's skills directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| framevideo-voiceover-ssml | 209 | Build narration from subtitles or AI analysis and author SSML voice scripts with phoneme, break and number markup. |
| chanjing-digital-human | 203 | Chanjing platform integration: OAuth-aware digital-human synthesis, voice selection, AI image and video assets, and BGM and SFX downloads. |
| framevideo-media | 202 | Asset preprocessing: text-to-speech narration, Chanjing BGM and SFX, Whisper transcription and u2net background removal. |
| website-to-framevideo | 201 | Capture a website and turn it into a FrameVideo video (promos, product tours, social ads) from a pasted URL. |
| css-animations | 201 | CSS keyframe and animation adapter patterns that FrameVideo can seek deterministically during preview and render. |
| framevideo | 200 | Author HTML video compositions, title cards, overlays, captions, audio-reactive visuals and scene transitions. |
| framevideo-cli | 200 | The `npx framevideo` dev loop: scaffold, lint, inspect, preview, render and environment troubleshooting. |
| animejs | 200 | Anime.js adapter patterns for seek-driven, deterministic animations inside FrameVideo compositions. |
| lottie | 199 | Lottie and dotLottie adapter patterns for embedding JSON and .lottie animations deterministically. |
| contribute-catalog | 199 | Author a new registry block or component and ship it upstream as a PR to the framevideo repository. |
| framevideo-registry | 198 | Install and wire registry blocks and components with `framevideo add` and `framevideo.json`. |
| gsap | 198 | GSAP reference: gsap.to/from/fromTo, easing, stagger, timelines and performance patterns for compositions. |
| typegpu | 197 | TypeGPU and raw WebGPU adapter patterns for GPU-rendered layers that respond to fv-seek events. |
| tailwind | 197 | Tailwind CSS v4.2 browser-runtime patterns for projects scaffolded with `framevideo init --tailwind`. |
| waapi | 197 | Web Animations API adapter patterns for element.animate() motion that renders deterministically. |
| three | 197 | Three.js and WebGL adapter patterns for deterministic scenes, AnimationMixer timelines and shader visuals. |

The remaining 4 indexed listings range from 52 to 153 installs.

## Why This Matters for Hermes Agents

HTML-based composition is a pragmatic middle path for video: no native render farm, deterministic seeking, and every frame reproducible from code. The adapter-pattern skills are the real asset here, because they teach an agent the correct deterministic idiom for GSAP, Lottie, Anime.js, WAAPI, Three.js, TypeGPU and Tailwind rather than letting it invent one per project. The CLI and visual QA skills close the loop: scaffold, lint, render, then check the result for text overlap, clipping, low contrast and unsafe title placement. For builders who need generated media, the Chanjing skills extend the same compositions to digital-human synthesis and OAuth-gated assets. The low star count and missing LICENSE file are the main caveats before adopting this suite.

## Usage

| You say | What happens |
|---|---|
| "Turn this URL into a promo video" | Loads website-to-framevideo and walks capture through script, storyboard, voiceover and validation steps. |
| "Add synced captions to my video" | Loads framevideo and adds caption and subtitle overlays synced to audio, plus text highlighting. |
| "Generate a Chinese voiceover with SSML" | Loads framevideo-voiceover-ssml and authors a phoneme- and break-marked SSML script before TTS. |
| "Install a caption style from the registry" | Loads framevideo-registry and runs `framevideo add`, wiring the block into index.html. |
| "Check my composition for clipped text" | Loads framevideo-visual-qa and reviews overlap, contrast and safe placement. |
| "Scaffold and render my composition" | Loads framevideo-cli and runs `npx framevideo` for init, lint, preview and render. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/chanjing-ai/framevideo/main/skills/framevideo/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/chanjing-ai/framevideo/main/skills/framevideo-cli/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| framevideo-voiceover-ssml | Pass | Pass | Warn |
| chanjing-digital-human | Pass | Pass | Pass |
| framevideo-media | Pass | Pass | Pass |
| website-to-framevideo | Pass | Pass | Warn |
| css-animations | Pass | Pass | Pass |
| framevideo | Warn | Pass | Warn |
| framevideo-cli | Pass | Pass | Pass |
| animejs | Pass | Pass | Warn |
| lottie | Pass | Pass | Warn |
| contribute-catalog | Pass | Pass | Warn |
| framevideo-registry | Pass | Pass | Warn |
| gsap | Pass | Pass | Warn |
| typegpu | Pass | Pass | Pass |
| tailwind | Pass | Pass | Pass |
| waapi | Pass | Pass | Pass |
| three | Pass | Pass | Warn |
| framevideo-visual-qa | Pass | Pass | Pass |
| framevideo-ai-production | Pass | Pass | Pass |
| chanjing-auth | Pass | Warn | Pass |
| remotion-to-framevideo | Pass | Warn | Warn |

The sample covers all 20 indexed listings, with 47 Pass, 13 Warn and 0 Fail across the three scanners. The only Gen Agent Trust Hub Warn is framevideo; the Socket and Snyk Warn cells are spread across the voiceover, adapter-pattern and Chanjing-auth skills, and there are no Fail verdicts at all.

## Limitations

- Snapshot data, verified 2027-01-01: 3,681 combined installs across 20 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-07-24. Counts drift over time.
- The repository README was not captured for this guide, so install commands beyond the skills.sh listing are not documented here.
- The repository ships no LICENSE file, so treat the source as all-rights-reserved until the publisher states terms.
- Several skills assume the Chanjing platform (auth, digital humans, AI image and video assets) and need a Chanjing account or credentials for those features.
- The repository has 0 stars, so treat it as lightly maintained community code.

## Related

- [HyperFrames - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/hyperframes-setup)
- [Editframe Skills - Programmatic Video Editing Suite Setup](/hermes/skills/catalog/editframe-skills-setup)
- [Remotion Motion Graphics Skill - Agent Video Setup](/hermes/skills/catalog/remotion-motion-graphics-skill-setup)
- [ChatGPT Video Editing Skills - Short-Form Editor Setup](/hermes/skills/catalog/jaycheng1103-chatgpt-video-editing-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load framevideo-visual-qa after any composition edit; it catches overlap, contrast and unsafe title placement before render.
- Keep the Chanjing skills (auth, digital human) installed only when a job needs generated assets; the composition and adapter skills run without an account.
- Use `npx framevideo doctor` when the build or render environment misbehaves.
- Install one adapter skill at a time; a shorter skill list loads faster and routes more reliably.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
