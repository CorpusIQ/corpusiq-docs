---
title: "Claude Game Skills - Game Feel and Assets Setup"
description: "xyloforge/claude-game-skills: 0.1K combined installs across 2 listings; game-feel and asset-pipeline skills for polished web games."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/xyloforge-claude-game-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "game development", "game feel", "threejs", "godot"]
---

# Claude Game Skills - Setup Guide

**Source:** [xyloforge/claude-game-skills](https://www.skills.sh/xyloforge/claude-game-skills) via skills.sh - 0.1K combined installs across 2 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 13 stars, MIT license, `main` branch, last pushed 2026-12-17, two skills under `skills/<name>/SKILL.md` with genre guides and scripts, 37 files.
**Category:** Web game development (game feel, camera, sound, animation, UI, mobile performance and asset pipeline)
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 1 Warn, 1 Fail.

xyloforge/claude-game-skills ships two skills that push an AI from a working prototype to a finished game, in a browser, Godot, Unity or any engine. The README's framing is blunt: every rule in these skills is something an AI left out of a game and a person had to ask for.

game-detail-bar is the attention-to-detail quality bar across presentation, camera, feedback, sound, animation, scoring, UI and performance, with per-genre guides layered on top. game-asset-pipeline handles getting art, sound and music made and processed, from sprite-sheet prompts to a free sound-effect search tool and measuring a reference game from a screen recording.

## Installation

In Claude Code, add the marketplace and install the plugin:

```text
/plugin marketplace add Xyloforge/claude-game-skills
/plugin install game-skills@xyloforge-game-skills
```

Or from a shell:

```sh
claude plugin marketplace add Xyloforge/claude-game-skills
claude plugin install game-skills@xyloforge-game-skills
```

The plugin tracks the repository's commits, so enable auto-update in the plugin menu or run `claude plugin marketplace update xyloforge-game-skills` by hand. The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add xyloforge/claude-game-skills`.

The skills themselves are plain Markdown and need nothing; the bundled scripts need Node 18+ with Playwright for phone performance and sound-effect search, and Python 3 with Pillow, NumPy and ffmpeg for asset processing.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| game-detail-bar | 81 | The quality bar for any game: camera, feedback, sound, animation, balance, UI, mobile and performance. |
| game-asset-pipeline | 67 | Get game art, sound and music made and processed: sprite sheets, SFX search, reference measurement and music prompts. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

The skills are general by design, which is what makes them portable: no rule names a particular title, its code or its files. Rules that hold for every game live in the SKILL.md, and rules that only make sense for one kind of game live in a genre guide the agent reads when the game fits, so a puzzle or card game still gets every core rule without dragging in irrelevant genre content.

The detail bar also names the concrete performance patterns that make games slow on phones (full-resolution canvases, repainting static layers, per-frame blur, no culling) and what to write instead. For an agent building browser games, those specifics are the difference between "runs" and "runs on a phone".

The asset pipeline is where most agentic game builds stall: getting sprites, effects and sound that actually fit. It ships a free sound-effect search tool across no-credit sites, a sheet cutter, and a method to measure a reference game from a recording, which grounds an otherwise hand-wavy step in concrete tools.

## Usage

| You say | What happens |
|---|---|
| "Review my game against the detail bar" | Loads game-detail-bar and walks the quality checklist, ending with a done list. |
| "I need sprites and sound for my roguelite" | Loads game-asset-pipeline for sprite-sheet prompts, a sheet cutter and SFX search. |
| "Why is my game slow on phones?" | Runs phone_perf.mjs to report frame times and canvas calls, and flags the slow patterns. |
| "Match this reference game's feel" | Loads the pipeline's measurement tool to separate frames, music and effects from a recording. |
| "Add game feel to my platformer" | Applies the side-view platforming genre guide on top of the core rules. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/xyloforge/claude-game-skills/main/skills/game-detail-bar/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/xyloforge/claude-game-skills/main/skills/game-asset-pipeline/SKILL.md | head -8
```

After installing, confirm both skills appear in your agent's skills directory and read a SKILL.md frontmatter for the trigger wording. The plugin also exposes them as `/game-skills:game-detail-bar` and `/game-skills:game-asset-pipeline`.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| game-detail-bar | Pass | Pass | Warn |
| game-asset-pipeline | Pass | Pass | Fail |

The sample covers both indexed listings, with 4 Pass, 1 Warn and 1 Fail across the three scanners. The Warn cell is Socket on game-detail-bar; the Fail cell is Snyk on game-asset-pipeline.

## Limitations

- Snapshot data, verified 2027-01-01: 148 combined installs across 2 indexed listings; 13 GitHub stars; MIT; last pushed 2026-12-17. Counts drift over time.
- The bundled scripts have a real dependency footprint: Node 18+ with Playwright (and Chrome for the SFX tool), plus Python 3 with Pillow, NumPy and ffmpeg for asset processing.
- The reference-game measurement path pulls in demucs, librosa, soundfile and scenedetect in their own venv, about 2 GB.
- Genre guides exist only for genres that have shipped a real game; others get the core rules only.
- The skills target a finished standard, so they are heavier than a quick prototype generator.

## Related

- [Drawcall Skills - Three.js Game Development Setup](/hermes/skills/catalog/drawcall-ai-game-skills-setup)
- [Agentic Gamedev Skills - Mini-Game and Godot Workflows](/hermes/skills/catalog/abagames-agentic-gamedev-skills-setup)
- [Pbzona Godot Skills - Godot 4 and Game Design Setup](/hermes/skills/catalog/pbzona-godot-skills-setup)
- [Jammyfu Open Game Skills - Game Dev Agent Skill Suite](/hermes/skills/catalog/jammyfu-open-game-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load both skills; the detail bar reviews what the asset pipeline produces.
- Run phone_perf.mjs early so performance fixes land during the build, not after.
- Keep contributions general: a rule that holds for every game goes in SKILL.md, genre-specific rules go in a genre guide.
- Install only the scripts you need, and budget for the 2 GB reference-measurement venv before using it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
