---
title: "Motion Design Skills - Five Animation Styles Setup"
description: "phantomtonyt/motion-design-skills: 1.4K combined installs across 5 listings; five animation styles that describe an idea and render an MP4."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/phantomtonyt-motion-design-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "animation", "motion design", "video"]
---

# Motion Design Skills - Setup Guide

**Source:** [phantomtonyt/motion-design-skills](https://www.skills.sh/phantomtonyt/motion-design-skills) via skills.sh - 1.4K combined installs across 5 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 41 stars, MIT license, `main` branch, last pushed 2026-10-15, flat `<skill-name>/SKILL.md` layout at the repo root with 17 files.
**Category:** Motion design and animation video generation
**Quality Tier:** 🟢 Green. 5 of 5 sampled skills, 3 scanners each: 15 Pass, 0 Warn, 0 Fail.

Motion Design Skills is a set of five animation styles packaged as Claude skills: a 3D toy character, kinetic typography, a hand-drawn cartoon, animated system diagrams and data story charts. Pick a look, describe an idea, and the skill builds the video in code and renders an MP4 at 9:16, 16:9 or 1:1. Every example in the repo is the same 15-second story ("A tiny robot learns to fly") made from one SKILL.md each, so the styles are directly comparable.

Each skill is one self-contained `SKILL.md` that works when copied into a skills folder and also when pasted straight into a chat. The styles run on HyperFrames plus SVG, GSAP or Three.js, with rendering in a local headless browser and no GPU required.

## Installation

The README carries no `npx skills add` line. Clone the repo, then copy the skill folders into your skills directory:

```bash
git clone https://github.com/phantomtonyt/motion-design-skills.git
cp -r motion-design-skills/3d-toy-character motion-design-skills/kinetic-typography motion-design-skills/hand-drawn-cartoon motion-design-skills/system-diagram-animation motion-design-skills/data-story-charts ~/.claude/skills/
```

Or copy the folders into `.claude/skills/` inside one project. Without Claude Code, open a `SKILL.md`, paste its text into the chat and describe the video. The skills.sh listing command for the collection is `npx skills add phantomtonyt/motion-design-skills`.

Requirements: Node.js 22+, FFmpeg, and HyperFrames run through `npx` with nothing to install. Check the setup with `npx hyperframes doctor`. Blender is optional for the high-end 3D route.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| hand-drawn-cartoon | 405 | Storybook cartoon videos with boiling ink outlines, paper grain and crayon hatching, built in SVG plus GSAP. |
| 3d-toy-character | 350 | Cute 3D toy-style character videos with soft materials, studio lighting and squash-and-stretch acting. |
| kinetic-typography | 319 | Typography videos where big words slam, stack and stretch in time with a voiceover or music beat. |
| data-story-charts | 298 | Data-story videos where an animated chart carries the argument, with lines that draw and counters that tick. |
| system-diagram-animation | 49 | Animated system and architecture diagrams that build node by node, with data packets travelling along edges. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Each skill packages a full production discipline, not just a prompt: a brief, a beat list, motion rules, style rules with reasons, a move vocabulary, and an explicit avoid-and-failure-modes section. That structure lets an agent produce a postable render on the first pass instead of iterating through test renders.

The skills also carry a scored self-critique loop and per-beat snapshot validation, so the agent reviews its own render against the brief before handing it over. For a Hermes agent producing video, that is the same verify-before-claiming discipline that good code workflows enforce.

The engine split is practical: three styles run on SVG plus GSAP, one adds Three.js for 3D, and all share HyperFrames for rendering. An agent can pick the cheapest engine that matches the requested look instead of paying for a 3D pipeline on a text-only video.

## Usage

| You say | What happens |
|---|---|
| "Make a 15-second vertical video explaining how a CDN works" | Loads the system-diagram style and renders a node-by-node explainer MP4. |
| "A kinetic type ad for my coffee brand, punchy" | Loads kinetic-typography to slam words on the beat and render a 9:16 or 16:9 ad. |
| "Turn this dataset into a short narrated video" | Loads data-story-charts to animate the chart and tick the counters. |
| "A cute robot character reacting to my UI" | Loads 3d-toy-character for a soft vinyl-toy render with squash-and-stretch. |
| "A storybook explainer about how plants grow" | Loads hand-drawn-cartoon for a doodly, less-corporate look. |
| "How does OAuth login work, 20 seconds, vertical" | Loads system-diagram-animation to build the flow node by node. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/phantomtonyt/motion-design-skills/main/kinetic-typography/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/phantomtonyt/motion-design-skills/main/3d-toy-character/SKILL.md | head -12
```

After installing, confirm the folders appear under `~/.claude/skills/`, then run `npx hyperframes doctor` to confirm the rendering dependency is healthy.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| hand-drawn-cartoon | Pass | Pass | Pass |
| 3d-toy-character | Pass | Pass | Pass |
| kinetic-typography | Pass | Pass | Pass |
| data-story-charts | Pass | Pass | Pass |
| system-diagram-animation | Pass | Pass | Pass |

The sample covers all 5 indexed listings and every verdict is Pass across all three scanners, with no Warn or Fail. Rendering runs locally in a headless browser, so the main runtime concern is the HyperFrames, FFmpeg and Node dependency chain rather than the skill files themselves.

## Limitations

- Snapshot data, verified 2026-12-22: 1,421 combined installs across 5 indexed listings; 41 GitHub stars; MIT license; last pushed 2026-10-15. Counts drift over time.
- The skills assume a local toolchain: Node.js 22+, FFmpeg and HyperFrames via `npx`, with Blender optional for the high-end 3D route.
- Skills live at the repo root rather than under a `skills/` directory, so the copy commands differ from the usual `skills/` convention.
- The referenced look-alikes (flat-vector-explainer, claymation-look, character-pose-system) are named as "not for" pointers but are not part of this repo.
- The example videos are the same 15-second story across all five styles, so they demonstrate the look but not a broad production corpus.

## Related

- [Claude Animation Skills - 16 Motion Styles Setup](/hermes/skills/catalog/claude-animation-skills-setup)
- [Eraser Diagram Skills - Architecture Diagrams for Agents](/hermes/skills/catalog/eraserlabs-eraser-io-setup)
- [Data Animation Skills - Charts That Move](/hermes/skills/catalog/iart-data-animation-skills-setup)
- [KV0906 CC Skills - Design and Diagram Agent Suite Setup](/hermes/skills/catalog/kv0906-cc-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Match the engine to the look: SVG plus GSAP for flat and text styles, Three.js only for the 3D character.
- Run `npx hyperframes doctor` before the first render so a missing FFmpeg or Node does not fail mid-run.
- Paste a `SKILL.md` into a plain chat when you are not in Claude Code; the skill text works standalone.
- Let the skill's self-critique loop review the render against the brief before you post it.
- Set your brand colours and characters as overrides; the skills make your defaults win over the template.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
