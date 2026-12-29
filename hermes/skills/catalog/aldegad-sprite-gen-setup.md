---
title: "Sprite Gen - 2D Game Sprite Atlas Skill Setup"
description: "aldegad/sprite-gen: 0.3K combined installs across 1 listing; a Codex/Claude skill that turns one image into clean game sprite atlases and loops."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aldegad-sprite-gen-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "game sprites", "pixel art", "atlas"]
---

# Sprite Gen - Setup Guide

**Source:** [aldegad/sprite-gen](https://www.skills.sh/aldegad/sprite-gen) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 4,905 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-28, a single SKILL.md at the root with a Python CLI (`sprite_gen/` package), docs/ and tests/ folders, 767 files.
**Category:** 2D game art generation (sprite atlases, transparent motion loops, pixel art, recoloring, scene composition)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

sprite-gen is a Codex/Claude skill and a Python CLI that closes the gap between asking an image model for a "sprite sheet" and getting a game-ready asset. Give it one base image and it drives generation row by row, locks the character's identity, strips the chroma background to real alpha, extracts each pose as a clean transparent frame, and bakes a runtime atlas with a machine-readable `manifest.json.frame_layout`. The same still can go to a video model for seamless transparent loops per motion state.

The pipeline is component-row based: state rows, alpha cleanup, frame extraction and runtime atlases, with an optional curation webview for the last 10% generation never gets right. The component-row workflow is inspired by the Apache-2.0 licensed hatch-pet skill but targets generic game sprites.

## Installation

The README carries no `npx skills add` line; `npx skills add aldegad/sprite-gen` is the skills.sh listing command. Install it as a Python CLI (the venv is the only supported interpreter), or as a Codex skill:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e .
sprite-gen --help
```

```bash
python3 ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo aldegad/sprite-gen --path . --name sprite-gen
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| sprite-gen | 324 | Turn one base image into clean 2D game sprites and animation atlases with state rows, alpha cleanup, frame extraction and a runtime manifest. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Sprite generation is a classic failure mode for image models: faces change every frame, backgrounds refuse to key out, poses drift off-grid, and the PNG a game engine receives is useless. This skill encodes the fix as a repeatable pipeline, so an agent produces a transparent atlas with a manifest the engine can sample directly instead of a demo GIF.

The verification discipline matters to builders: the extractor unmixes chroma instead of peeling it, a runtime manifest records absolute frame rectangles and per-state fps, and per-state GIFs plus contact sheets let motion be judged as motion before anything ships. Generation calls run on your own credentials (a codex or grok subscription login first, an API key only without one), and a billed call says so on stderr before it leaves.

## Usage

| You say | What happens |
|---|---|
| "Make game sprites from this one drawing" | Loads sprite-gen and runs the atlas pipeline: prepare, gen-set, extract, compose-atlas. |
| "Turn this still into a walk loop" | Runs the video pipeline and returns a seamless transparent loop per state. |
| "Give me colorways of this sheet" | Runs recolor to bake deterministic variant sheets from a palette map. |
| "Cut this grid sheet into individual frames" | Runs slice-sheet to split a multi-figure sheet into per-cell cuts. |
| "Export for Aseprite" | Runs export-aseprite to emit Aseprite JSON for Phaser or Flame. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/aldegad/sprite-gen/main/SKILL.md | head -8
```

After installing, run `sprite-gen --help` to confirm the CLI is on the path and prints the command map.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| sprite-gen | Warn | Warn | Pass |

The single sampled listing carries two Warn findings (Gen Agent Trust Hub and Socket) and one Pass (Snyk). Review the skill's own credential and network behavior before production use, since generation calls run on external providers.

## Limitations

- Snapshot data, verified 2026-12-28: 324 combined installs across 1 indexed listing; 4,905 GitHub stars; Apache-2.0; last pushed 2026-12-28. Counts drift over time.
- Generation calls need your own codex or grok subscription login (or an API key); image and video providers bill per call.
- The quickstart requires a Python 3.11+ interpreter with a working venv and ensurepip; Python 3.10 is no longer supported.
- The video loop pipeline needs ffmpeg and img2webp, and walk or run loop repair needs RIFE installed once.
- The component-row workflow is inspired by the Apache-2.0 hatch-pet skill and targets generic game atlases, not pet packages.

## Related

- [Agent Sprite Forge - 2D Game Art Generation Setup](/hermes/skills/catalog/agent-sprite-forge-setup)
- [SpriteCook Skills - Pixel Art and Game Assets](/hermes/skills/catalog/spritecook-skills-setup)
- [Pixelcore - Pixel Art Game and Animation Skill Setup](/hermes/skills/catalog/xikhar-pixelcore-setup)
- [OpenGame Skills - Browser Game Dev Suite Setup](/hermes/skills/catalog/opengamehq-opengame-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Approve the still before a batch; generation bills per call and identity is locked at the first frame.
- Use `--facing right|left` consistently for side sprites, and review the still before any mirroring fix.
- Keep the venv as the only interpreter; the quickstart does not support system Python.
- Run curation before baking when the last 10% of frames need nudging.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
