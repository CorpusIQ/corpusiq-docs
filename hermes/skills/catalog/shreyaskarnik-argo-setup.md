---
title: "Argo - Playwright Product Demo Videos Setup"
description: "shreyaskarnik/argo: 0.2K combined installs across 1 listing; turn Playwright scripts into polished product demo videos with AI voiceover and overlays."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/shreyaskarnik-argo-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "product demos", "playwright", "screen recording", "voiceover"]
---

# Argo - Setup Guide

**Source:** [shreyaskarnik/argo](https://www.skills.sh/shreyaskarnik/argo) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 275 stars, MIT license, `main` branch, last pushed 2026-12-17, skill at `skills/argo-guide/SKILL.md` alongside the `@argo-video/cli` TypeScript source, 319 files.
**Category:** Product demo videos and screen recording (Playwright scripts with AI voiceover)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Argo turns Playwright demo scripts into polished product demo videos. You write a demo script and a scenes manifest, run one command, and get an MP4 with animated overlays and AI narration, aligned scene by scene. TTS runs locally with Kokoro by default (no API key), with optional cloud engines for OpenAI, ElevenLabs, Gemini and Sarvam.

The `argo-guide` skill teaches an agent the whole workflow: write demo scripts and scene manifests, place overlay cues, and run the record, TTS and export pipeline without manual guidance. It fires on mentions of Argo, demo videos, screen recordings with narration, `*.demo.ts` and `*.scenes.json` files, or an `argo.config.js` in the project.

## Installation

Install the CLI and a TTS engine (Kokoro is local and free):

```bash
npm i -D @argo-video/cli
npm i kokoro-js@1
npx argo init
```

The skill itself installs as a Claude Code plugin; `npx skills add shreyaskarnik/argo` is the skills.sh listing command and the README carries no `npx skills` line:

```text
/plugin marketplace add shreyaskarnik/argo
```

Run the full pipeline with `npx argo pipeline <demo>`, and `npx argo doctor` any time to check the environment (ffmpeg, Playwright, config).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| argo-guide | 198 | Turn Playwright demo scripts into polished product demo videos with AI voiceover and animated overlays. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Product demos are a natural agent task and a natural agent failure: a recording that jumps around without narration, an overlay that covers the very button being clicked, voice that ends mid-sentence. Argo pins the craft into a pipeline a Hermes agent can actually run, so "record a demo of my app" becomes a demo script, a scenes manifest and a rendered MP4 with chapter markers and subtitles.

The narration-first design is the key idea. A script calls `narration.mark()` at each scene, the recorded timestamp drives where the TTS clip lands, and the picture is cut to the words. That inversion means the voice leads and the visuals follow, which is what makes an explanation watchable.

For builders, the trust model is worth reading: `argo add` downloads third-party blocks whose scripts run inside the recorded page, and blocks load from public CDNs without integrity checks. The README says to review installed items like any dependency, which is a signal to gate registry pulls in a production agent.

## Usage

| You say | What happens |
|---|---|
| "Record a demo of my app" | Loads argo-guide, writes a demo script and scenes manifest, and runs the pipeline to an MP4. |
| "Add a voiceover to this recording" | Generates aligned narration clips and mixes them into the video. |
| "Convert this Playwright test to a demo" | Runs `argo init --from` to turn the test into a demo script. |
| "Add a lower third for the speaker" | Places an overlay cue with the lower-third block and a fade-in motion. |
| "Export this as vertical for TikTok" | Exports a 9:16 variant with a blur-fill background. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/shreyaskarnik/argo/main/skills/argo-guide/SKILL.md | head -8
```

After installing, run `npx argo doctor` to confirm ffmpeg, Playwright and the config are in place before recording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| argo-guide | Pass | Pass | Pass |

The single sampled skill passes all three scanners with no Warn or Fail cells. Note the skill is an instruction guide: the runtime risk sits in the `@argo-video/cli` package and in any blocks installed via `argo add`, which the README flags as third-party code to review before use.

## Limitations

- Snapshot data, verified 2026-12-28: 198 combined installs across 1 indexed listing; 275 GitHub stars; MIT; last pushed 2026-12-17. Counts drift over time.
- Rendering requires Node.js 20+, Playwright 1.59+ and a system ffmpeg install.
- `argo add` downloads third-party blocks whose scripts run inside the recorded page and load from public CDNs without integrity checks; review installed items before committing them.
- Component relative asset URLs resolve against the recorded app rather than `blocksDir`, so some installed components fall back to default fonts and assets.
- Voice cloning and some engines need extra setup (mlx-audio, API keys); Kokoro alone is about 410 MB of ONNX runtime.

## Related

- [Product Film - Remotion Product Video Skill Setup](/hermes/skills/catalog/rieranthony-product-film-skill-setup)
- [BB Video - Code-Made Explainer and Promo Skill Setup](/hermes/skills/catalog/bubblebrainbb-bb-video-setup)
- [Explainroo - Local Explainer Video and Demo Setup](/hermes/skills/catalog/vincentsch-explainroo-setup)
- [ScreenCI - Tutorial Videos From One Prompt Setup](/hermes/skills/catalog/screenci-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let narration lead: call `narration.mark()` before changing content so scene transitions fade between old and new visuals.
- Use `deviceScaleFactor: 2` for retina-quality recordings, downscaled with lanczos on export.
- Run `npx argo doctor` before the first pipeline run to catch a missing engine or ffmpeg early.
- Review `argo add` items as git-tracked dependencies; the diff shows exactly what a registry pull delivered.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
