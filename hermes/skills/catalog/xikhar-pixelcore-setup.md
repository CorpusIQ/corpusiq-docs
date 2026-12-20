---
title: "Pixelcore - Pixel Art Game and Animation Skill Setup"
description: "xikhar/pixelcore: 2.7K combined installs across 1 listing; build lit, layered pixel-art games, films, loops and stills on a bundled WebGL2 engine."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/xikhar-pixelcore-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "pixel art", "game", "animation", "webgl"]
---

# Pixelcore - Setup Guide

**Source:** [xikhar/pixelcore](https://www.skills.sh/xikhar/pixelcore) via skills.sh - 2.7K combined installs across 1 indexed listing; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 3,294 stars, MIT license, `main` branch, last pushed 2026-12-19, one skill at `skills/pixelcore/SKILL.md` with a bundled WebGL2 engine, reference files and Node scripts (261 files).
**Category:** Pixel art / game and animation generation
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Pixelcore is an Agent Skill for making lit, layered, living pixel art: games, films and seamless loops, stills, posters, UI screens and animated characters, for any subject, from whatever you bring (words alone, a photo, a painting, pixel art, a sketch, a screenshot of your own game, a clip), at any frame size and aspect.

Nothing is drawn from sprite sheets. Every frame is composed from general primitives - depth planes; surfaces with a shape, form and material; light operators; motion operators - and a bundled zero-dependency WebGL2 engine computes the light so it is never painted in. The skill teaches the method and ships headless Node tools for planning from a reference, capturing, recording and checking the work.

## Installation

```bash
npx skills add xikhar/pixelcore            # into the current project
npx skills add xikhar/pixelcore -g         # for your user, every project
```

Manual install: copy `skills/pixelcore/` to `~/.claude/skills/pixelcore/` (Claude Code) or your agent's skills folder (for example `.agents/skills/pixelcore/`). To view work you need any browser with WebGL2; to run the scripts you need Node.js 22+ (plus Chrome or Chromium), and ffmpeg is optional for MP4 and GIF output.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pixelcore | 2,691 | Build pixel-art scenes, games, films and seamless loops, stills, posters, UI screens and animated characters on a bundled zero-dependency WebGL2 engine. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Pixel art requests are usually treated as image generation, which produces a flat picture that cannot be edited or extended. Pixelcore instead composes every frame from primitives and computed light, so a Hermes agent can change one surface, relight a scene, or swap a character's walk cycle without redrawing the whole image.

The engine is zero-dependency WebGL2 plus Web Audio, so there is nothing to install and no sprite sheets to source; the subject, palette, layout and size always come from the prompt. The skill ships a clocked process with look rounds and measurable checks, which is a transferable pattern for any long-running visual task that needs to converge instead of drift.

For builders, the repo is also a strong reference for how to package a skill: one SKILL.md entry point, one topic per reference file, first pages per deliverable, and a self-test script that checks a machine end to end.

## Usage

| You say | What happens |
|---|---|
| "A 480x270 side-scrolling platformer screen: a hillside lumber camp at noon with hard shadows, one controllable character, and a single HTML file I can share." | Names the game deliverable, plans one row per visible thing, then builds surfaces, light and motion into a playable level. |
| "A 6-second seamless pixel loop of a cable-car station at dusk, its cars moving and its lamps coming on. Give me an MP4 and a GIF." | Runs a budget clock, builds the loop with movers, and records MP4 and GIF outputs. |
| "A 270x480 pixel-art poster of a quarry lift in fog at night, lit by its work lamps." | Composes a still with layered light operators and snaps it to a palette. |
| "Design a small fox-like wanderer in pixel art: a sheet with front, three-quarter, side and back views, plus idle and walk loops as GIFs." | Produces a character sheet with body-plan views and animated loops. |
| "Here is a photo of my street. Build a still of it at dawn in pixel art." | Uses the photo to steer the plan, then builds the still from primitives. |
| "Here is a screenshot of my game (256x224, top-down). Add a boiler room in exactly this style." | Matches the source's style and composes the new room on the same grid. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/xikhar/pixelcore/main/skills/pixelcore/SKILL.md | head -12
```

After install, check the machine with the bundled self-test, then list what one deliverable reads:

```bash
node skills/pixelcore/scripts/selftest.mjs
node skills/pixelcore/scripts/ref.mjs --route still
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pixelcore | Pass | Pass | Pass |

The single sampled listing passes all three scanners (Gen Agent Trust Hub, Socket and Snyk). The engine is local, dependency-free JavaScript that renders in your browser, but still review the scripts before running them on untrusted input.

## Limitations

- Snapshot data, verified 2026-12-20: 2,691 combined installs across 1 indexed listing; 3,294 GitHub stars; MIT license; last pushed 2026-12-19. Counts drift over time.
- The engine computes 2D pixel art only; the skill explicitly is not for vector, 3D or photoreal work.
- Running the scripts needs Node.js 22+ and Chrome or Chromium; without ffmpeg, `record` falls back to PNG frames instead of MP4/GIF.
- The full engine and gallery make the repo large (261 files); the installed skill copies the whole folder.
- A project made with an earlier version keeps its own copy of the engine until you replace the project's engine/ folder, so upgrades do not silently change existing work.

## Related

- [KV0906 CC Skills - Design and Diagram Agent Suite Setup](/hermes/skills/catalog/kv0906-cc-skills-setup)
- [Novel to Game - Agent Skills for Story-Driven Games](/hermes/skills/catalog/novel-to-game-setup)
- [ara.so OpenClaw Config - Agent Operations Setup](/hermes/skills/catalog/adisinghstudent-ara-so-setup)
- [Agent Architect - Agent System Design Setup](/hermes/skills/catalog/agent-architect-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Say what matters up front (subject, mood, palette, size, length, time budget); the agent reads only what the deliverable needs via `ref.mjs --route <kind>`.
- At about 80% of the budget the skill says CAPTURE NOW; capture once and hand over through `round.mjs --handover` rather than iterating past the clock.
- Set `CHROME=/path/to/chrome` if the headless driver does not find your browser automatically.
- Use `record --pix-fmt yuv444p` for full colour per pixel when the MP4 matters.
- Keep a photo, sketch or screenshot handy: it steers layout, palette or style more precisely than words alone.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
