---
title: "Explainroo - Local Explainer Video and Demo Setup"
description: "vincentsch/explainroo: 940 combined installs across 1 listing; local voice, Whisper timing, and canvas renderer for explainer videos."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vincentsch-explainroo-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "video generation", "explainer video", "product demo"]
---

# Explainroo - Setup Guide

**Source:** [vincentsch/explainroo](https://www.skills.sh/vincentsch/explainroo) via skills.sh - 0.9K combined installs across 1 indexed listing; first seen Dec 15, 2026 (evening sweep)
**GitHub:** 1,670 stars, MIT license, `main` branch, last pushed 2026-11-30, the skill at `skills/explainroo/SKILL.md` plus `.claude-plugin/` and `.codex-plugin/` marketplace manifests.
**Category:** Local explainer video and product demo generation
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

`vincentsch/explainroo` is a free, open-source explainer-video tool that an agent runs end to end on the local machine. A Kokoro voice model reads a script aloud, Whisper times each word, and a canvas renderer driven by Chrome draws the frames, then ffmpeg assembles a narrated MP4 with subtitles, chapters and a cover image. No account or API key is required for the core path.

The agent authors two files: `script.md` holds the narration and `scenes.js` draws the pictures in JavaScript, each drawing able to appear on a specific word. explainroo ships seven looks, four video formats, 54 Kokoro voices across several languages, and a product-demo mode that rebuilds an app's screens from its code or website with a pointer that clicks through them.

## Installation

The README's install route is a one-command doctor:

```bash
npx --yes explainroo doctor --fetch
```

This checks the machine and downloads what the free voice needs once: its npm runtime plus the voice and timing models (about 860 MB together). You need Node.js 20.11 or newer, ffmpeg, and Chrome or Chromium. No clone is required.

Keep it as a plugin or skill so the agent knows the tool without being told:

```text
Claude Code: /plugin marketplace add vincentsch/explainroo, then /plugin install explainroo@explainroo
Codex: codex plugin marketplace add vincentsch/explainroo, then codex plugin add explainroo@explainroo
skills.sh: npx skills add vincentsch/explainroo
```

To change the code, clone instead: `git clone https://github.com/vincentsch/explainroo.git`, then `npm install` and `node bin/explainroo.js doctor --fetch`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| explainroo | 940 | Make an explainer video (MP4) with a local voice-over, no API key needed, for explainers, how-tos, walkthroughs and shorts. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The explainroo skill is unusual among catalog entries because it wraps a real local rendering pipeline rather than a prompt. The agent writes a script and scene code, then explainroo produces the voice, timing, frames and MP4 on the machine, which means no upload of the user's content to a video service during the free path.

For a Hermes agent, that local pipeline solves a real gap: agents cannot watch a video, so explainroo hands back proxies the agent can check instead. It saves scene stills and a contact sheet of frames, then a layout check flags text that is cut off or overlaps and a speech check finds words the voice got wrong. The result is a video an agent can verify without eyes.

The product-demo mode extends the same idea to software: the agent rebuilds screens from code or a live site and a pointer clicks through them, so a walkthrough video can be produced and checked the same way.

## Usage

| You say | What happens |
|---|---|
| "Make a 60 second explainer about how HTTPS works" | The agent runs `npx --yes explainroo docs`, writes script.md and scenes.js, and renders an MP4. |
| "Check my video for cut-off text" | `explainroo check` flags text too small or overlapping, plus black frames and silence. |
| "Make a product demo of our app" | `explainroo capture` saves the live site's screens, colors and wording, then a pointer clicks through the screens. |
| "Cut my recording by its words" | `explainroo cut talk.mp4 --apply` edits the recording at the word level into talk.cut.mp4. |
| "Add explainroo as a Claude Code plugin" | `/plugin marketplace add vincentsch/explainroo` then `/plugin install explainroo@explainroo`. |

## Verification

Probe the skill and README before installing. Both return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/vincentsch/explainroo/main/skills/explainroo/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/vincentsch/explainroo/main/README.md | head -30
```

The skill lives at `skills/explainroo/SKILL.md` with `.claude-plugin/` and `.codex-plugin/` marketplace manifests alongside. The doctor step confirms the machine has Node.js, ffmpeg and Chrome or Chromium before the first render.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| explainroo | Pass | Pass | Warn |

The sample covers 1 of 1 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 940 combined installs across 1 indexed listing; 1,670 GitHub stars; MIT; last pushed 2026-11-30. Counts drift over time.
- Rendering is local but heavy: the first run downloads about 860 MB of runtime plus voice and timing models, and needs ffmpeg and Chrome or Chromium.
- Some commands do leave the machine: `connect`, paid voices, `image` and `clip` via OpenRouter, and `publish` through YouTube, Buffer or Blotato. The README lists each command and what it sends.
- Kokoro has no German voice, so German narration needs a paid voice (ElevenLabs or Cartesia) or the user's own recording.
- The hosted `share` service is not running yet, so `share` currently sends nothing and makes no link.

## Related

- [Explainer Video Skills - Script to Render Setup](/hermes/skills/catalog/explainer-video-skills-setup)
- [Motion Graphics Skills - B-roll and Explainer Video](/hermes/skills/catalog/barty-motion-graphics-setup)
- [Remotion Motion Graphics Skill - Agent Video Setup](/hermes/skills/catalog/remotion-motion-graphics-skill-setup)
- [Video Shotcraft - Cinematic Product Video Skill Setup](/hermes/skills/catalog/video-shotcraft-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `npx --yes explainroo doctor --fetch` once, then let the agent drive `npx --yes explainroo docs` for each new video.
- Keep the watermark on: it is how new users find explainroo, and it is one line in video.json to remove if you must.
- Use `explainroo check` and the frame sheet after every render, since the agent cannot watch the output itself.
- Start product demos from `explainroo capture` so the live site's real colors, fonts and wording are used.
- Watch the changelog: the free voice install was fixed for Linux in 0.6.2 after ONNX Runtime's GitHub downloads disappeared.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
