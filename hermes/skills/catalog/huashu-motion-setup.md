---
title: "Huashu Motion - Launch Film Production Setup"
description: "alchaincyf/huashu-motion: 3.6K combined installs across 1 indexed listing, launch film and motion graphics production for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/huashu-motion-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "motion graphics", "video production", "launch film"]
---

# Huashu Motion - Setup Guide

**Source:** [alchaincyf/huashu-motion](https://www.skills.sh/alchaincyf/huashu-motion) via skills.sh - 3.6K combined installs across 1 indexed listing

**GitHub:** [alchaincyf/huashu-motion](https://github.com/alchaincyf/huashu-motion), 3,430 stars, MIT license, branch main, last pushed 2026-11-23, not archived. The single skill ships as skills/huashu-motion/SKILL.md with a bundled om CLI, a browser studio, a runtime and 12 starter templates.

**Category:** Video production - motion graphics, launch films and explainers as editable code

**Quality Tier:** 🟠 Orange. 1 of 1 skills sampled: 2 Pass, 0 Warn, 1 Fail verdicts across the three scanners.

huashu-motion turns a coding agent into a launch-film director: the agent reads your product, proposes three directions, writes the whole film as code, composes its own score, and opens an editor in your browser where you click a frame and type the change you want. It draws every frame with GSAP, Canvas, Three.js and SVG rather than calling a video model, so a film is a single index.html file that renders deterministically from its code.

The method behind it is the real asset: director rules measured from 21 real launch films and 142 high-engagement motion films, organised into 20 motion languages, plus a rhythm-sheet rule that a hook must land within 3 seconds and a burst must land mid-film. All music and sound is generated locally with no paid API calls, and the bundled om CLI handles capture, scoring, checking, QA, rendering and sharing.

## Installation

```bash
npx skills add alchaincyf/huashu-motion
```

Or ask the agent: "Install the huashu-motion skill and run the demo". To run from a clone instead, link skills/huashu-motion into the agent's skills folder so its bin/om uses the CLI from the clone.

Requirements: Node 22+, a Chrome, Chromium or Edge browser, and FFmpeg. Run om doctor to see what is missing. Optional extras: om samples build downloads roughly 55 MB of CC0 and CC-BY instrument samples, and Kokoro narration needs uv and Python 3.12 on first use. Tested on macOS only; Codex's sandbox blocks the local preview and browser until approved.

## What It Provides

skills.sh publishes per-skill install counts for the single indexed listing.

| Skill | Installs | Use For |
|---|---|---|
| huashu-motion | 3,583 | Motion graphics, launch films and explainers as editable code; point at frames to change them |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

This is a reference implementation of how to hand an agent a creative workflow as executable method rather than prompting advice. The skill carries its own director rules, colour logic and rhythm constraints, so the agent does not guess at pacing or style: it reads the product, picks a motion language, writes a score before the picture, and checks its own output with om check and om qa before showing it. Because a film is just code, every frame is reproducible and editable, which fits the way Hermes agents like to work: review the intermediate artifact, point at a single frame, and have only that part change. The preference and lesson loop keeps your notes and past decisions on the machine, so successive films improve without any cloud round-trip. It is also a strong example of grounding a generative task in measured data instead of vibes, since the motion languages were derived from 21 real launch films and 142 high-engagement films.

## Usage

| You say | What happens |
|---|---|
| "Make a 30-second launch film for my product, site is xxx.com" | The agent reads the product, shows three directions as key frames, writes a rhythm sheet, builds the film, scores it, and opens the editor |
| "Turn data/funnel.csv into a 30-second explainer on why signups doubled" | A data story: axes, then data, then one annotation, with numbers as editable fields |
| "Add narration from my recording voice.m4a" | Word-level alignment, motion lands on the word, subtitles appear, music ducks under the voice |
| "Make it vertical" | A 1080x1920 copy, with the re-layout waiting in the inbox |
| "Export a GIF" | MP4, MOV with alpha, WebM, GIF, or a share page with a player and the source |

## Verification

After install, confirm the skill registered:

```bash
npx skills list
```

Review the SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/alchaincyf/huashu-motion/main/skills/huashu-motion/SKILL.md
```

Check what the environment is missing:

```bash
om doctor
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| huashu-motion | Pass | Pass | Fail |

The single sampled skill returns Pass from Gen Agent Trust Hub and Socket, and Fail from Snyk. Re-check the security page on skills.sh before production use.

## Limitations

- Snapshot data, verified 2026-12-02: 3,583 combined installs across 1 indexed listing; 3,430 GitHub stars; MIT license; last pushed 2026-11-23. Counts drift over time.
- The single sampled skill carries a Snyk Fail verdict alongside Pass from the other two scanners.
- It needs Node 22+, Chrome (or Chromium or Edge) and FFmpeg on the machine, and it has only been tested on macOS.
- It does not generate people or live footage; every frame is drawn in code, so real footage must be supplied for it to compose and package.
- It cannot hear: the agent checks music through the score, the energy curve and a spectrogram, and the final listen is still the user's.

## Related

- [Video Shotcraft - Cinematic Product Video Skill Setup](/hermes/skills/catalog/video-shotcraft-setup)
- [Remotion Motion Graphics Skill - Agent Video Setup](/hermes/skills/catalog/remotion-motion-graphics-skill-setup)
- [Video Spec Builder - Shot List to Render Setup](/hermes/skills/catalog/video-spec-builder-setup)
- [FFmpeg Skill - Local Video Editing for Agents Setup](/hermes/skills/catalog/ffmpeg-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the whole skill and let the director rules drive the first draft; they encode the fixes for the common launch-film problems of weak openings, slide-like pacing and flat rhythm.
- Point at the frame (press C) instead of describing the whole film; the comment carries the time, scene and source location so only that part changes.
- Run om qa --sheet before delivery to tile the film into a contact sheet and catch dead stretches and single-frame pops.
- Leave the "Made with huashu-motion" credit on short films, or ask the agent to switch it off if you do not want it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
