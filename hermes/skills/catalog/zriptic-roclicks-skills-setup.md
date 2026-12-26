---
title: "RoClicks Skills - Roblox Game Development Setup"
description: "zriptic/roclicks-skills: 0.8K combined installs across 6 listings; Claude Code skills and the meshlab toolkit for making Roblox games."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/zriptic-roclicks-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "roblox", "game development", "luau", "vfx"]
---

# RoClicks Skills - Setup Guide

**Source:** [zriptic/roclicks-skills](https://www.skills.sh/zriptic/roclicks-skills) via skills.sh - 0.8K combined installs across 6 indexed listings; first seen Dec 26, 2026 (morning sweep)
**GitHub:** 39 stars, MIT license, `main` branch, last pushed 2026-10-15, one skill per top-level folder (`<skill>/SKILL.md` with references, scripts and templates) plus the meshlab Luau toolkit, 138 files.
**Category:** Roblox game development (UI, VFX, stud building, trailers, music and the full game pipeline)
**Quality Tier:** 🟡 Yellow. 6 of 6 sampled skills, 3 scanners each: 14 Pass, 4 Warn, 0 Fail.

zriptic/roclicks-skills packages the Claude Code skills and the meshlab toolkit behind roclicks.gg: the same skills used to make the games in the showcase, cleaned up so they work in any project. Six skills cover the whole pipeline, from idea to launch (roblox-game-pipeline) through UI, VFX, stud-style building, trailers and a locally generated soundtrack. Each skill is a folder of instructions, scripts and templates that teaches an agent one job.

The meshlab toolkit models stud-style meshes as Luau: models run under Lune, Blender renders them lit like Studio, and the agent fixes the code from the picture. roblox-vfx is adapted from Roqer's roblox-animation-vfx skill and keeps its MIT licence in a separate file.

## Installation

The README installs a skill by copying its folder into the skills directory, so the skill sits at `~/.claude/skills/<name>/SKILL.md`:

```bash
git clone https://github.com/zriptic/roclicks-skills
cp -r roclicks-skills/roblox-vfx ~/.claude/skills/
```

`npx skills add zriptic/roclicks-skills` is the skills.sh listing command; the README carries none. Each skill's SKILL.md lists its own requirements (Studio MCP server, Blender, ffmpeg and so on). Run meshlab from the repo root:

```bash
lune run meshlab/run Barrel
```

Then render the OBJ to a lit PNG with `blender -b -P meshlab/render.py`, passing the OBJ path, PNG path, `hero` mode and a scale.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| roblox-vfx | 159 | Build Roblox VFX (hits, slashes, explosions, projectiles, auras, camera shake) from layered ParticleEmitters with custom textures and flipbooks. |
| studify | 158 | Stud-style Roblox building: studded maps, houses and props with a pastel palette, tree/hill/water recipes and screenshot checks. |
| roblox-ui-maker | 132 | Make Roblox game UI end to end: design screens in HTML/CSS, then build a real ScreenGui in Studio with ready-made Luau modules. |
| roblox-trailer | 113 | Make gameplay trailers end to end: a Luau driver plays shots, a camera rig adds moves, and ffmpeg cuts a 30s thumbnail and a vertical edit. |
| roblox-game-score | 104 | Generate a custom soundtrack locally with claude-music (ACE-Step): themes, combat music, layers and stingers, mastered and wired in Studio. |
| roblox-game-pipeline | 96 | The conductor: runs a game from concept through economy sim, world, models, UI, VFX, audio, QA, launch and live updates. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

Roblox is a popular target for game-builders, but Studio work is fiddly: UI must be built as a real ScreenGui, VFX need tuned ParticleEmitters, and gameplay capture needs a human-looking camera. These skills package that craft as task-scoped instructions with Luau templates and scripts, so a Hermes agent produces Studio-ready assets instead of generic code.

The pipeline skill is the notable piece: it orchestrates concept, economy sim, world, models, systems, UI, VFX, audio, QA and launch, with a gate the developer approves at each phase. The trailer and score skills extend the loop into marketing and audio, both generated locally with no cloud account. For builders, the suite means one agent can take a game from idea to a launchable, promoted product.

## Usage

| You say | What happens |
|---|---|
| "Make a stud-style map for my tycoon game" | Loads studify, reads the style reference and builds studded models checked against reference images. |
| "Build the shop UI for my game" | Loads roblox-ui-maker, designs the screens in HTML, gets approval, then exports a real ScreenGui. |
| "Add a slash and explosion effect to my sword" | Loads roblox-vfx and emits layered particles with flipbooks, timed frame by frame. |
| "Make a trailer for my game" | Loads roblox-trailer, drives a playtest with a camera rig and cuts a 30s thumbnail and a vertical edit. |
| "Write a custom soundtrack" | Loads roblox-game-score and generates, masters and wires looping themes and stingers into Studio. |
| "I want to build a whole game" | Loads roblox-game-pipeline and walks phase by phase, asking for approval at each gate. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/zriptic/roclicks-skills/main/roblox-vfx/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/zriptic/roclicks-skills/main/studify/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| roblox-vfx | Pass | Pass | Warn |
| studify | Pass | Pass | Pass |
| roblox-ui-maker | Warn | Pass | Pass |
| roblox-trailer | Pass | Pass | Pass |
| roblox-game-score | Pass | Pass | Pass |
| roblox-game-pipeline | Pass | Warn | Warn |

The sample covers all 6 indexed listings, with 14 Pass, 4 Warn and 0 Fail across the three scanners. The Warn cells land in roblox-vfx (Snyk), roblox-ui-maker (Gen Agent Trust Hub) and roblox-game-pipeline (Socket and Snyk). No scanner reported a Fail.

## Limitations

- Snapshot data, verified 2026-12-26: 762 combined installs across 6 indexed listings; 39 GitHub stars; MIT; last pushed 2026-10-15. Counts drift over time.
- The trailer skill is macOS only: it records the Studio viewport with the macOS screencapture tool.
- Skills assume the Roblox Studio MCP server is available, and several need Blender, ffmpeg or Lune installed.
- roblox-vfx is adapted from Roqer's roblox-animation-vfx skill and keeps its MIT licence in a separate LICENSE-ROQER-SKILLS.txt file.
- The README documents a manual clone-and-copy install, not a package-manager command.

## Related

- [Roblox AI Skills - 18 Game Development Skills Setup](/hermes/skills/catalog/syphodev-roblox-ai-skills-setup)
- [Roblox Skills - Game Building for AI Agents Setup](/hermes/skills/catalog/rodesignerai-roblox-skills-setup)
- [Roblox Skills - Luau Game Development Agent Skills Setup](/hermes/skills/catalog/flatbedj-roblox-skills-setup)
- [Novel to Game - Agent Skills for Story-Driven Games](/hermes/skills/catalog/novel-to-game-setup)
[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Clone once and copy only the skills your current game needs; each folder is self-contained.
- Approve the pipeline skill's gate at each phase so work never runs past a design decision.
- Keep the Studio MCP server connected; the VFX, UI and trailer skills all drive Studio through it.
- Use studify's gallery reference images as ground truth before building, so the result matches the stud look.
- Run the trailer skill on a Mac, since recording relies on the macOS screencapture tool.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
