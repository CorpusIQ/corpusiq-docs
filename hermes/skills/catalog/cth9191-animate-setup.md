---
title: "Animate - Procedural Animation in Code Setup"
description: "cth9191/animate: 0.9K combined installs across 1 listing; procedural short-form animation in any style as single-file canvas videos rendered to MP4."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cth9191-animate-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "animation", "canvas", "motion graphics", "video"]
---

# Animate - Setup Guide

**Source:** [cth9191/animate](https://www.skills.sh/cth9191/animate) via skills.sh - 0.9K combined installs across 1 indexed listing; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 3,175 stars, MIT license, `main` branch, last pushed 2026-10-05, skill at `plugins/animate/skills/animate/SKILL.md` with `styles/`, `grammar/`, `kit/` and `tools/`, 114 files.
**Category:** Procedural animation and short-form video (canvas videos rendered to MP4)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

cth9191/animate makes short procedural animations entirely in code: one canvas, drawn and scored procedurally, deterministic frame by frame, rendered to MP4 with a headless browser and ffmpeg. It ships seven built-in styles (cut paper, crosshatch ink, riso print, sketchbook, manim-style math, pixel art, isometric line art) and can build an eighth look from the user's own references.

The skill is check-in driven: after intake it makes the user approve the story, the look and a storyboard before any animation runs, then proves the result with measured review checks (cuts on the beat grid, story arc loudness, narration pace). It supports the user's own music (beat-mapped), real product screenshots, and every format (9:16, 1:1, 4:5, 16:9) laid out per shape rather than cropped.

## Installation

The README installs as a Claude Code plugin; `npx skills add cth9191/animate` is the skills.sh listing command and the README carries no `npx skills` line. Requirements: Claude Code, Node 18+, Playwright with Chromium, and ffmpeg on your PATH.

```bash
npm i -g playwright && npx playwright install chromium
```

```text
/plugin marketplace add cth9191/animate
/plugin install animate@animate
```

Or copy the skill folder by hand: `plugins/animate/skills/animate/` to `~/.claude/skills/animate/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| animate | 880 | Make short procedural animations in any style as single-file canvas videos with a synthesized score, rendered to MP4. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Animation is expensive to get right and cheap to get wrong, and the failure modes are measurable: cuts off the beat, a loud payoff buried, text cut off at the edge. This skill packages the craft as a grammar and a measured review pass, so a Hermes agent produces a storyboard for approval before burning render time and then proves the output against named checks instead of eyeballing it.

The style-as-plug-in design is the reusable idea. Story grammar, timing, sound, renderer and tools stay constant while a style folder swaps in the drawing kit, which means a new look is a small, contained addition rather than a rewrite. A Hermes agent can match a brand by feeding reference stills and getting a measured palette, line weight and cut rhythm back.

Because each piece is deterministic code, the work is reproducible and reviewable: a frame-hash check confirms a kit change left a piece pixel-identical, and every style's demo builds the same way. That auditability is what lets an agent iterate on a video without drifting.

## Usage

| You say | What happens |
|---|---|
| "/animate a 45-second history of the bicycle, cut paper" | Walks intake, then approves story, look and storyboard before rendering the cut-paper piece. |
| "/animate how a hash map works, in the math style" | Builds a manim-style explainer with axes, graphs and color-coded variables. |
| "/animate a short about our API in the style of these screenshots" | Measures the reference look and draws matched frames for approval before animating. |
| "/animate a 20s launch reel cut to ./audio/song.mp3" | Beat-maps the track and cuts the piece on its big hits and drops. |
| "/animate a narrated 45s explainer of DNS, 16:9" | Writes the script, times the voice-over word by word, and renders at 16:9. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/cth9191/animate/main/plugins/animate/skills/animate/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md for the requirement list (Node 18+, Playwright Chromium, ffmpeg).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| animate | Pass | Pass | Fail |

The single sampled skill passes the Gen Agent Trust Hub and Socket but fails Snyk, so treat the one Fail cell as a caution flag and re-check the skills.sh page before production use. The repository bundles Node tooling (`tools/*.mjs`) and a headless-browser render path, which is where supply-chain scrutiny matters most.

## Limitations

- Snapshot data, verified 2026-12-28: 880 combined installs across 1 indexed listing; 3,175 GitHub stars; MIT; last pushed 2026-10-05. Counts drift over time.
- Rendering needs Node 18+, Playwright with Chromium and ffmpeg; voice-over timing additionally needs Python with faster-whisper.
- The Snyk verdict is a Fail, so review the bundled Node dependencies before relying on this in a locked-down environment.
- New styles from references follow a measured procedure but still require the user's thumbs-up on matched frames, so look-alike work is guided rather than automatic.
- A WebGL motion-design style is listed as coming, not yet shipped.

## Related

- [Motion Design Skills - Five Animation Styles Setup](/hermes/skills/catalog/phantomtonyt-motion-design-skills-setup)
- [Animation Skills - Code-Driven Motion Graphics Setup](/hermes/skills/catalog/hmzbo-animation-skills-setup)
- [Animation Skills - 3D Particles and Isometric Icons Setup](/hermes/skills/catalog/kelvinkn17-skills-setup)
- [iart JavaScript Animation Skills - Code-Drawn Motion](/hermes/skills/catalog/iart-javascript-animation-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Approve the storyboard before animating; the three check-ins exist so render time is spent only on an approved plan.
- Drive the tools directly with `node $SKILL/tools/build.mjs` and `review.mjs` when you want a single step instead of the full walkthrough.
- Give references (stills, a video, a web page) to get a brand-matched look instead of picking a built-in style.
- Run the review pass on every render; its measured checks catch cut-off text and a buried payoff that a screenshot misses.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
