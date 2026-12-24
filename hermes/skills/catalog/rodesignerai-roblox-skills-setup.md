---
title: "Roblox Skills - Game Building for AI Agents Setup"
description: "rodesignerai/roblox-skills: 2.6K combined installs across 27 listings; agent skills for building Roblox games from UI and effects to release."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rodesignerai-roblox-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "roblox", "game development", "luau"]
---

# Roblox Skills - Setup Guide

**Source:** [rodesignerai/roblox-skills](https://www.skills.sh/rodesignerai/roblox-skills) via skills.sh - 2.6K combined installs across 27 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 39 stars, MIT license, `main` branch, last pushed 2026-12-22, skills under `plugins/roblox-skills/skills/<name>/SKILL.md` plus a `design/` data pack, 212 files.
**Category:** Roblox game development for AI agents (Luau, UI, effects, release)
**Quality Tier:** 🟠 Orange. 20 of 27 sampled skills, 3 scanners each: 41 Pass, 6 Warn, 13 Fail.

rodesignerai/roblox-skills is a suite of agent skills for building Roblox games with Claude Code or Codex, made and tested by RoDesigner and shipped with what they learned building test games. The 27 listings cover the whole path from planning interview to release: game UI, effects, audio, character motion, combat, data saves, market research, and a staged game pipeline.

The skills are organized as one Claude Code plugin, `roblox-skills`, whose skill folders live under `plugins/roblox-skills/skills/`. They are instruction layers plus small Luau and Python helper scripts; skills only load their full text when a task needs them, so keeping every skill installed costs little.

## Installation

The README carries no `npx skills add` line; it installs through the Claude Code plugin system or by manual copy. The skills.sh listing command is `npx skills add rodesignerai/roblox-skills`. In Claude Code:

```
/plugin marketplace add RoDesignerAI/roblox-skills
/plugin install roblox-skills@roblox-skills
```

Without the plugin system, copy `plugins/roblox-skills/skills/*` into `~/.claude/skills/`. Use one way, not both, or every skill appears twice. In Codex, clone the repo and copy the folders into `~/.agents/skills/` or a project's `.agents/skills/`, then restart Codex:

```bash
git clone https://github.com/RoDesignerAI/roblox-skills
mkdir -p ~/.agents/skills
cp -R roblox-skills/plugins/roblox-skills/skills/* ~/.agents/skills/
```

To update, run `claude plugin marketplace update roblox-skills` and then `claude plugin update roblox-skills@roblox-skills`, and start a new session.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| roblox-blender-export | 126 | Make Roblox meshes in Blender and get them into Studio at the right scale and axis. |
| roblox-cinematics | 119 | Add intros, boss reveals and unlock moments with shot lists and skip rules. |
| roblox-ui-mobile | 115 | Build and test phone-first Roblox UI with the right Device Simulator presets. |
| roblox-ui-layout | 115 | Place and size HUDs, buttons and panels for phone, tablet, desktop and console. |
| roblox-fun-effects | 114 | Decide what an effect should reward and how big it gets: rarities, reveals, auras. |
| roblox-ui-typography | 111 | Pick fonts and set text for any genre, including readability on phones. |
| roblox-pitfalls | 107 | Field notes for Roblox failures: publish 409, bad meshes, clipping cameras. |
| roblox-character-motion | 107 | Build custom character animations with contact-first solving and baking. |
| roblox-ui-genre-studs | 104 | Build the chunky stud look of simulator and tycoon UI without uploaded images. |
| roblox-combat-tools | 98 | Add melee, guns, hit detection, damage and server validation to combat. |
| roblox-engine-2026 | 95 | Write current-engine Luau: task library, Parallel Luau, streaming, remotes. |
| roblox-audio | 95 | Add and fix sound: effects, music, mix, ducking, Creator Store sourcing. |
| roblox-dev-workflow | 94 | Run a Roblox build from idea to live ops across nine phases. |
| roblox-bots-npcs | 93 | Add NPCs, enemies, allies and bot fill for empty servers. |
| roblox-ui-genre-scifi | 91 | Build sci-fi and shooter UI without uploads: cut-corner panels, hazard stripes. |
| roblox-project-intake | 91 | Start a game with a tool check, an interview, and a written project brief. |

The remaining 11 indexed listings range from 74 to 90 installs.

## Why This Matters for Hermes Agents

Roblox development is full of platform-specific failure modes that a general coding agent does not know: publish error 409, Studio-versus-live asset loading, the old engine APIs, and the exact Luau rules that changed across engine versions. This suite encodes those lessons as skills an agent loads only when the task matches, so a Hermes agent building a Roblox game gets platform-correct guidance instead of guessing.

The suite is genuinely end-to-end: intake and market research up front, a staged pipeline in the middle, and release automation and launch benchmarks at the end. A builder can point a Hermes agent at a vague "make me a Roblox game" and the skills carry it through a tool check, a brief, a style board, and a build loop.

The design data in the `design/` directory is versioned JSON with a provenance tag per value, so the UI tokens, fonts and effect tiers are not prose opinions but a machine-readable design pack a builder can consume directly.

## Usage

| You say | What happens |
|---|---|
| "I'm making a Roblox game, what do you think of a gym tycoon?" | Loads roblox-game-pipeline and roblox-market-research to judge the idea. |
| "Add an intro cutscene to my game" | Loads roblox-cinematics and produces a shot list with skip and restore rules. |
| "My HUD buttons sit under the thumbstick" | Loads roblox-ui-layout and applies reserved zones and safe insets. |
| "Add an enemy with pathfinding" | Loads roblox-bots-npcs and sets up state machines and server cost limits. |
| "My mesh imports white and inside out" | Loads roblox-blender-export and fixes scale, pivot and palette colors. |
| "Publish keeps failing with error 409" | Loads roblox-pitfalls and applies the known fixes. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/rodesignerai/roblox-skills/main/plugins/roblox-skills/skills/roblox-game-pipeline/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/rodesignerai/roblox-skills/main/plugins/roblox-skills/skills/roblox-blender-export/SKILL.md | head -12
```

After installing, run `claude plugin list` and confirm `roblox-skills@roblox-skills` shows as enabled, then restart Claude Code so new skills load.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| roblox-blender-export | Pass | Pass | Fail |
| roblox-cinematics | Pass | Pass | Fail |
| roblox-ui-mobile | Pass | Pass | Fail |
| roblox-ui-layout | Pass | Pass | Fail |
| roblox-fun-effects | Pass | Pass | Fail |
| roblox-ui-typography | Pass | Pass | Pass |
| roblox-pitfalls | Pass | Pass | Fail |
| roblox-character-motion | Pass | Pass | Fail |
| roblox-ui-genre-studs | Pass | Pass | Fail |
| roblox-combat-tools | Pass | Pass | Warn |
| roblox-engine-2026 | Pass | Pass | Warn |
| roblox-audio | Pass | Pass | Fail |
| roblox-dev-workflow | Pass | Pass | Fail |
| roblox-bots-npcs | Pass | Pass | Warn |
| roblox-ui-genre-scifi | Pass | Pass | Warn |
| roblox-project-intake | Pass | Pass | Warn |
| roblox-feel-audio-vfx | Pass | Pass | Fail |
| roblox-data-saves | Pass | Pass | Warn |
| roblox-store-art-pack | Pass | Pass | Fail |
| roblox-studio-ai-tools | Pass | Pass | Fail |

The sample covers 20 of 27 indexed listings. Every skill passes Gen Agent Trust Hub and Socket; the flags are Snyk-only, with 13 Fail and 6 Warn. These are prompt-and-script skills over Roblox Studio, so the risk is low, but the Snyk findings recur across nearly the whole suite.

## Limitations

- Snapshot data, verified 2026-12-23: 2,553 combined installs across 27 indexed listings; 39 GitHub stars; MIT; last pushed 2026-12-22. Counts drift over time.
- The suite is built and tested in Claude Code; Codex setup works but a few workflow notes still name Claude Code tools.
- Market numbers in roblox-market-research come live from a script and carry their own expiry date, so treat any baked-in snapshot as stale.
- Some effects and UI skills depend on Luau helper scripts that need Studio to run.

## Related

- [Roblox Game Dev Skills - Claude Code Suite Setup](/hermes/skills/catalog/roblox-game-skills-setup)
- [Claude Code Game Studios - Game Dev Agent Suite Setup](/hermes/skills/catalog/donchitos-game-studios-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Music Production Skills - Songwriting, Lyrics and Release](/hermes/skills/catalog/claude-ai-music-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Mention "Roblox" in the first message, or the agent may load a generic brainstorming skill instead.
- Start with roblox-project-intake for the tool check and brief, then roblox-game-pipeline for the staged build.
- Use one install method only: a manual copy plus the plugin gives every skill twice.
- Call a skill by name (for example `/roblox-project-intake`) if it does not start on its own.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
