---
title: "Three.js Cinematic Skill - Real-Time Scene Setup"
description: "michaelheina/threejs-cinematic-skill-for-agents: 0.2K combined installs across 1 listing; turns a reference image into a cinematic three.js scene."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/michaelheina-threejs-cinematic-skill-for-agents-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "three.js", "real-time graphics", "shaders"]
---

# Three.js Cinematic Skill - Setup Guide

**Source:** [michaelheina/threejs-cinematic-skill-for-agents](https://www.skills.sh/michaelheina/threejs-cinematic-skill-for-agents) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 496 stars, MIT license, `main` branch, last pushed 2026-12-10, one skill at `skills/threejs-cinematic-scenes/` (SKILL.md plus references) with two full example projects, 102 files.
**Category:** Real-time graphics (three.js cinematic scenes, trailers, post processing, shaders, offline 4K render)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

This skill turns a reference image into a cinematic real-time three.js scene or trailer, built and tuned across two production trailers (Last Autumn on Earth and Last Harbor). It packages the film-lens post chain, golden-hour atmosphere, volumetric clouds, weathered materials, camera language, shots cut to music, and a frame-by-frame offline 4K render. The README is explicit that every number was tuned on real productions over many review rounds with a director, so an agent should start from those values rather than three.js defaults.

The single indexed listing carries 173 installs. Two full example projects ship with the skill as runnable reference implementations, not just documentation.

## Installation

The README installs the skill by cloning and copying for Claude Code:

```bash
git clone https://github.com/michaelheina/threejs-cinematic-skill-for-agents
cp -r threejs-cinematic-skill-for-agents/skills/threejs-cinematic-scenes ~/.claude/skills/
```

For Codex, Cursor and other agents, copy the folder into the project and add one line to AGENTS.md pointing at the SKILL.md. The README carries no `npx skills add` command; the skills.sh listing command is `npx skills add michaelheina/threejs-cinematic-skill-for-agents`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| threejs-cinematic-scenes | 173 | Turn a reference image into a cinematic real-time three.js scene or trailer with a film-lens post chain and offline 4K render. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Real-time three.js scenes that look like a game are the default; scenes that look filmed are the exception. This skill packages the difference as a set of tuned defaults (film-lens post chain, golden-hour atmosphere, measured color matching against the reference) so an agent does not reinvent them. For a Hermes agent the value is a complete loop: read the reference, block the world, render check frames after every step, optionally repaint frames with image models, and finish with an offline 4K render. The two shipped examples are runnable, so the agent can inspect working code instead of relying on prose.

## Usage

| You say | What happens |
|---|---|
| "Recreate this image as a cinematic scene" | Loads threejs-cinematic-scenes and produces one HTML page with the film post chain from the start. |
| "Turn this concept art into a trailer" | Loads the skill and builds shots cut to music, then renders offline in 4K. |
| "Audit my three.js scene for the game look" | Loads the skill's look-dev audit and fixes what reads as a game engine rather than a lens. |
| "Match my scene to the reference by measurement" | Loads the skill and matches zone means, luminance and saturation against the reference. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/michaelheina/threejs-cinematic-skill-for-agents/main/skills/threejs-cinematic-scenes/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| threejs-cinematic-scenes | Pass | Pass | Fail |

The single sampled skill carries Pass on Gen Agent Trust Hub and Socket with a Fail from Snyk, so review its dependencies before production use.

## Limitations

- Snapshot data, verified 2027-01-01: 173 combined installs across 1 indexed listing; 496 GitHub stars; MIT; last pushed 2026-12-10. Counts drift over time.
- Real-time trailers need a GPU; offline 4K rendering is compute-heavy and uses ffmpeg for encoding.
- The two example projects bundle audio files and reference third-party techniques credited in the code.
- The single sampled skill carries a Snyk Fail verdict, so check its dependency pages before relying on it.

## Related

- [Drawcall Skills - Three.js Game Development Setup](/hermes/skills/catalog/drawcall-ai-game-skills-setup)
- [Rossark Motion Skill - SVG to 60fps Animation Setup](/hermes/skills/catalog/rossark0-rossark-motion-skill-setup)
- [Animate - Procedural Animation in Code Setup](/hermes/skills/catalog/cth9191-animate-setup)
- [Animation Skills - 3D Particles and Isometric Icons Setup](/hermes/skills/catalog/kelvinkn17-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start from the skill's tuned values, not three.js defaults; the README is explicit on this.
- Render check frames after every step and compare against the reference side by side.
- Tell the agent up front: aspect ratio, still vs camera move vs trailer, length, music, and target hardware.
- Run the look-dev audit when a scene reads as a game engine.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
