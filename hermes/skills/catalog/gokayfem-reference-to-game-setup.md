---
title: "Reference to Game - Visual-Identity Game Builder Setup"
description: "gokayfem/reference-to-game: 0.1K combined installs across 1 listing; build playable games from references while preserving style, colors and identity."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gokayfem-reference-to-game-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "game development", "three.js", "visual identity"]
---

# Reference to Game - Setup Guide

**Source:** [gokayfem/reference-to-game](https://www.skills.sh/gokayfem/reference-to-game) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 489 stars, MIT license, `main` branch, last pushed 2026-12-30, one skill at `skills/reference-to-game/` with references, a CLI and runtime helpers, 448 files.
**Category:** Reference-guided game development (visual identity preservation, Three.js games, fal asset workflows)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

reference-to-game is an input-agnostic skill and toolkit for coding agents that turns images, videos, sheets, sketches, models, audio, links or a written brief into a playable game while preserving the reference's visual identity. It treats style, colors, shapes, materials, camera, motion and UI as explicit requirements that are locked before gameplay scope grows. The default implementation profile is Three.js, TypeScript and Vite, with support for 2D, layered 2.5D and full 3D.

The repository ships four worked example games with runnable source, a Python CLI (r2g.py) for case management and media inspection, optional fal.ai asset generation workflows, and a test suite that runs without paid API calls. It is maintained by Gokay Aydogan at fal.ai and licensed MIT.

## Installation

```bash
claude plugin marketplace add gokayfem/reference-to-game
claude plugin install reference-to-game@reference-to-game
```

For agents that support the skills CLI:

```bash
npx skills add gokayfem/reference-to-game
```

The CLI requires Python 3.10+, with Pillow for image tools and ffmpeg/ffprobe for audio and video inspection:

```bash
python3 -m pip install -r skills/reference-to-game/scripts/requirements.txt
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| reference-to-game | 121 | Build or refine a playable game from images, videos, sheets, sketches, models, audio, links or a brief while preserving the visual identity. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A game can compile and run smoothly while looking nothing like its reference, and a text prompt like "colorful" does not pin the accent colors, character proportions or shadow softness that make a specific game recognizable. This skill makes those decisions concrete and treats visual identity and playability as separate requirements, so a Hermes agent cannot pass one while failing the other.

The workflow is evidence-driven: it inspects before implementing, locks style before expanding scope, and delivers source-bound reviews, reference comparisons and rule tests rather than a screenshot. The optional fal adapter persists intent before a billable request and deduplicates identical jobs, which matters when an agent is spending budget autonomously. For builders without a fal key, the example games run locally on static assets.

## Usage

| You say | What happens |
|---|---|
| "Make a Three.js game from this image" | Runs the reference-to-game workflow and preserves the style and colors from the image. |
| "Turn this sketch into a small exploration game" | Extracts appearance from the sketch and authors the missing mechanics explicitly. |
| "Keep the rules but swap the art style" | Replaces the visual direction while preserving gameplay, then shows comparisons. |
| "Start a portable case from these files" | Runs r2g.py init to copy, hash and record the references into a case folder. |
| "Generate the sprites for this style" | Uses the optional fal workflow to plan and submit asset jobs with a reserved budget. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/gokayfem/reference-to-game/main/skills/reference-to-game/SKILL.md | head -8
```

The repository's own verification runs the toolkit and runtime tests without paid API calls, documented as unittest and node test suites.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| reference-to-game | Pass | Pass | Warn |

The single sampled skill passes Gen Agent Trust Hub and Socket with one Warn in Snyk; there are no Fail cells.

## Limitations

- Snapshot data, verified 2026-12-30: 121 combined installs across 1 indexed listing; 489 GitHub stars; MIT; last pushed 2026-12-30. Counts drift over time.
- The single indexed listing means the security sample is one skill.
- fal asset generation is optional but billable; the adapter's budget reserve is not a server-side spending cap.
- Reference media and generated assets in the examples have separate reuse terms in CREDITS.md.
- The four example games predate the packaged skill and are worked examples, not a controlled benchmark.

## Related

- [Drawcall Skills - Three.js Game Development Setup](/hermes/skills/catalog/drawcall-ai-game-skills-setup)
- [Agentic Gamedev Skills - Mini-Game and Godot Workflows](/hermes/skills/catalog/abagames-agentic-gamedev-skills-setup)
- [Yuki001 Game Dev Skills - Agent Game Development Setup](/hermes/skills/catalog/yuki001-game-dev-skills-setup)
- [Godot Skills - Godot 4.x Game Development Setup](/hermes/skills/catalog/vl4dt-godot-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Lock the visual style on a small scene and compare it to the reference before multiplying assets and levels.
- Approve a still or a comparison before a fal job; the adapter reserves an estimated budget but is not a spending cap.
- Run the example games first (petal-pals is the smallest) to see the intended workflow end to end.
- Keep original references untouched; the init step copies and hashes them without modifying them.
- Read docs/SCOPE.md for the exact boundaries of what the CLI decodes versus what the agent must judge.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
