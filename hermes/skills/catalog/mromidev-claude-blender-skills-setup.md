---
title: "Claude Blender Skills - Cinematic Animation Setup"
description: "mromidev/claude-blender-skills: 0.3K combined installs across 3 listings; realistic Blender animations with full workflows and production scripts."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mromidev-claude-blender-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "blender", "3d animation", "video production"]
---

# Claude Blender Skills - Setup Guide

**Source:** [mromidev/claude-blender-skills](https://www.skills.sh/mromidev/claude-blender-skills) via skills.sh - 0.3K combined installs across 3 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 419 stars, MIT license, `main` branch, last pushed 2026-10-25, 3 skills under `skills/<name>/SKILL.md` with notes, scripts, and tools (96 files).
**Category:** 3D animation / Blender / video production
**Quality Tier:** 🟠 Orange. 3 of 3 sampled skills, 3 scanners each: 3 Pass, 5 Warn, 1 Fail.

Claude Blender Skills by Mr omi (mromidev) are the complete workflows behind three YouTube videos, with the real scripts that made each shot. Each skill takes an idea through storyboard, build, lighting, animation, and an overnight render, with Claude driving an open Blender through a local bridge. blender-film is a night FPV drone shot, blender-forest an ultra-realistic forest built from a tutorial, and blender-car-film a 20-second snowy-night story film.

You do not need to watch the videos first: install a skill, tell Claude your idea, and it plans, builds, lights, animates, and renders in your own Blender. The bridge listens only on 127.0.0.1, and long renders run in background Blender from a saved file.

## Installation

The repo's README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add mromidev/claude-blender-skills
```

The README's own install paths are a clone into the skills directory:

```bash
git clone https://github.com/mromidev/claude-blender-skills.git
mkdir -p ~/.claude/skills
cp -r claude-blender-skills/skills/* ~/.claude/skills/
```

Restart Claude Code; the skills load when you ask for a cinematic shot, a realistic forest, or a short film. You can also zip one skill folder and upload it to a Claude app that accepts custom skills, or copy a SKILL.md into a chat with no install.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| blender-film | 112 | A 10-second night FPV drone shot: physics path, night lighting, sound from motion, and a clay build-up reveal. |
| blender-forest | 99 | An ultra-realistic forest environment with a car, built by following a tutorial: scatter, car rig, render benchmark. |
| blender-car-film | 99 | A 20-second snowy-night story film: real car model, Python-built set, snow particles, and a render speedup. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

These skills are the strongest argument in this sweep for shipping the real scripts, not just instructions. Each SKILL.md is backed by numbered Python scripts and shell tools that actually produced the shot, so an agent is not improvising a Blender workflow from general knowledge, it is replaying one that rendered. Hermes builders should take the same stance: bundle the working code that a skill describes.

The bridge design is clean and worth copying. Claude Code sends Python to a bridge running inside Blender, which executes it on Blender's main thread and returns output, errors, and test renders. That loop, a local socket on 127.0.0.1 with the agent watching every change happen live, is a template for any Hermes integration that drives a long-running local application.

The rules that make the shot look real also generalize: storyboard before building, motion from physics rather than hand-keyed curves, practical lights at night, tiny imperfections, and test-small-render-big after every step.

## Usage

| You say | What happens |
|---|---|
| "Make a cinematic Blender shot from my idea" | blender-film plans a storyboard, builds, lights, and renders a realistic shot. |
| "Recreate this tutorial's forest scene" | blender-forest follows the tutorial, checks assets, and builds the world in stages. |
| "Make a short car film on a snowy night" | blender-car-film builds the set in Python and renders the story. |
| "Night lighting for my city" | blender-film's lighting step uses practical lights and wet asphalt. |
| "Speed up my render" | blender-car-film's render step drops a 5-8 hour estimate to about 1 hour. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mromidev/claude-blender-skills/main/skills/blender-film/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/mromidev/claude-blender-skills/main/skills/blender-forest/SKILL.md | head -12
```

After installing, open Blender, run `tools/bridge.py` in the Scripting tab, and confirm it listens on 127.0.0.1:9876 before sending scripts.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| blender-film | Pass | Warn | Fail |
| blender-forest | Pass | Pass | Warn |
| blender-car-film | Warn | Warn | Warn |

The sample covers 3 of 3 indexed listings, with 3 Pass, 5 Warn, and 1 Fail across 9 verdict cells. blender-film carries a Snyk Fail and blender-car-film carries Warn on all three scanners. The scripts are plain Python, PowerShell, and shell, and the README tells you to read them first; the bridge is localhost-only, and scripts that call ElevenLabs read the key from an environment variable rather than storing it.

## Limitations

- Snapshot data, verified 2026-12-22: 310 combined installs across 3 indexed listings; 419 GitHub stars; MIT license; last pushed 2026-10-25. Counts drift over time.
- You need Blender 4.4 or newer, a GPU for Cycles, Python 3 and ffmpeg on PATH, plus numpy and scipy for the physics and sound steps.
- The `.ps1` and `.cmd` helpers are Windows-only; ask for the shell version on macOS or Linux.
- Asset names in the scripts come from the original scenes; tell Claude what you have and it adapts the scripts.
- The bridge only listens on 127.0.0.1 and stops when Blender closes; it is not a remote control channel.

## Related

- [Skill Stack - Context Engineering Skills Setup](/hermes/skills/catalog/skill-stack-setup)
- [Claude Video Editing Skills - Local Video Editor Setup](/hermes/skills/catalog/viprasol-tech-claude-video-editing-skills-setup)
- [AFA DTC Skills - Ecommerce Operator Setup](/hermes/skills/catalog/afa-dtc-skills-setup)
- [REA-Web Skills - Reverse Engineer Any Website Setup](/hermes/skills/catalog/atharvsinh-codez-rea-web-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Storyboard first and get approval before building; every later decision checks against it.
- Run tools/bridge.py in Blender's Scripting tab and keep it on 127.0.0.1 only.
- Benchmark the render first; denoising often halves the samples with no visible difference.
- Open downloaded .blend files with --disable-autoexec and audit them before use.
- Use real assets and recorded sounds; let downloaded models do the visual work.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
