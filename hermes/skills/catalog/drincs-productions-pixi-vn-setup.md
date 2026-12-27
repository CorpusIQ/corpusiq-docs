---
title: "PixiVN Skills - Visual Novel Game Dev Setup"
description: "drincs-productions/pixi-vn: 1.8K combined installs across 14 listings; agent skills for building visual novels with the PixiJS game engine."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/drincs-productions-pixi-vn-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "visual novel", "game engine", "pixijs", "story-driven games"]
---

# PixiVN Skills - Setup Guide

**Source:** [drincs-productions/pixi-vn](https://www.skills.sh/drincs-productions/pixi-vn) via skills.sh - 1.8K combined installs across 14 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 166 stars, LGPL-2.1 license, `main` branch, last pushed 2026-12-24, one skill per folder under `skills/` (SKILL.md plus reference files), 362 files.
**Category:** Visual novel and story-driven game development (PixiJS engine, narration, characters, canvas, save and load)
**Quality Tier:** 🟠 Orange. 14 of 14 sampled skills, 3 scanners each: 39 Pass, 2 Warn, 1 Fail.

Pixi'VN is a story-driven game engine built on JavaScript/TypeScript and PixiJS, with animated characters through Rigby2D, Spine 2D and Live2D. It puts a strong emphasis on AI-assisted development: an agent can start a game, learn the project through the Agent Skills, and test it by launching it in a browser while driving it from the outside.

The repo ships a set of agent skills that teach AI coding assistants how to use each part of the engine correctly. The tree holds 13 skill folders, while skills.sh indexes 14 listings because the `pixi-vn` index skill and the `pixi-vn-getting-started` listing both resolve to the same `skills/getting-started` folder.

## Installation

Scaffold a new project from a template, or add the skills to an agent:

```bash
npm create pixi-vn@latest
npx skills@latest add DRincs-Productions/pixi-vn@latest --skill '*' --agent universal -g -y
```

Swap `--agent universal` for `codex` or `claude-code` to target a specific harness. To add Pixi'VN to an existing JavaScript project instead of scaffolding a new one, run `npm install @drincs/pixi-vn`. Prerequisites are Node.js 20.19.0 or higher, or Bun.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pixi-vn-ui | 136 | Mount HTML/PixiJS UI layers over the canvas, screen navigation, theming and connecting UI to storage. |
| pixi-vn-history | 136 | Go back, rewind and read the narration backlog. |
| pixi-vn-characters | 136 | Define and register characters. |
| pixi-vn-storage | 135 | Game variables, flags and stored classes. |
| pixi-vn-sound | 135 | Music, sound effects and audio channels. |
| pixi-vn-saves | 135 | Export/restore game state and persist save files. |
| pixi-vn-narration | 135 | Labels, dialogue and choices. |
| pixi-vn-migration | 135 | Upgrade an existing project to the current version. |
| pixi-vn-canvas | 135 | Images, sprites, text, video, transitions and effects. |
| pixi-vn-assets | 135 | Local vs online assets, the manifest/bundle/alias system and loading strategy. |
| pixi-vn-minigames | 134 | Minigames on their own PixiJS layer via the useMinigame lifecycle hook. |
| pixi-vn-testing | 133 | Drive and inspect a running game from an AI agent or script via Game.testing for automated play-testing. |
| pixi-vn | 113 | Index and entry point of the skill set: the skill map, installing the package and initializing Game. |
| pixi-vn-getting-started | 22 | Getting-started listing that points to the same skills/getting-started folder as the pixi-vn index. |

No indexed listings fall below the threshold; all 14 appear above.

## Why This Matters for Hermes Agents

Visual novels look simple but carry real engine complexity: narration state, character registration, canvas layering, save compatibility and asset loading all have to agree. These skills encode that knowledge per subsystem, so a Hermes agent loads only the part a task needs and follows the engine's conventions instead of reinventing them. The index skill routes the agent through a skill map, and its setup.md covers wiring Game.init, the Vite plugin and Game.worker.

The testing skill is the standout for builder workflows: it exposes Game.testing so an agent can launch the game in a browser and keep driving it while it plays, which turns manual play-testing into a scripted loop. That closes the gap between "wrote the scene" and "verified the scene runs".

## Usage

| You say | What happens |
|---|---|
| "Start a new visual novel project" | Loads pixi-vn and walks through npm create pixi-vn@latest, Game.init and the skill map. |
| "Add dialogue with choices to my scene" | Loads pixi-vn-narration and writes labels, dialogue and choice menus. |
| "Register my characters and emotions" | Loads pixi-vn-characters and defines and registers the cast. |
| "Add music and sound effects" | Loads pixi-vn-sound and wires up audio channels. |
| "Persist the player's save file" | Loads pixi-vn-saves and exports/restores game state. |
| "Test my game automatically" | Loads pixi-vn-testing and drives the running game through Game.testing. |
| "Upgrade my project to the latest version" | Loads pixi-vn-migration and applies the version upgrade steps. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/drincs-productions/pixi-vn/main/skills/getting-started/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/drincs-productions/pixi-vn/main/skills/ui/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pixi-vn-ui | Pass | Pass | Warn |
| pixi-vn-history | Pass | Pass | Pass |
| pixi-vn-characters | Pass | Pass | Pass |
| pixi-vn-storage | Pass | Pass | Pass |
| pixi-vn-sound | Pass | Pass | Pass |
| pixi-vn-saves | Pass | Pass | Pass |
| pixi-vn-narration | Pass | Pass | Pass |
| pixi-vn-migration | Pass | Pass | Pass |
| pixi-vn-canvas | Pass | Pass | Pass |
| pixi-vn-assets | Pass | Pass | Pass |
| pixi-vn-minigames | Pass | Pass | Pass |
| pixi-vn-testing | Pass | Pass | Warn |
| pixi-vn | Pass | Pass | Fail |
| pixi-vn-getting-started | Pass | Pass | Pass |

All 14 indexed listings are sampled, with 39 Pass, 2 Warn and 1 Fail across the three scanners. The single Fail cell is pixi-vn (Snyk), and the two Warn cells are pixi-vn-ui and pixi-vn-testing (both Snyk).

## Limitations

- Snapshot data, verified 2026-12-26: 1,755 combined installs across 14 indexed listings; 166 GitHub stars; LGPL-2.1; last pushed 2026-12-24. Counts drift over time.
- skills.sh indexes 14 listings while the tree holds 13 skill folders; the pixi-vn and pixi-vn-getting-started listings both resolve to the skills/getting-started folder, whose SKILL.md is named pixi-vn.
- The install command uses the DRincs-Productions casing; the skills.sh source and URL use lowercase drincs-productions.
- The repository carries no per-skill frontmatter descriptions; Use For cells are drawn from the README available-skills list and the getting-started SKILL.md.
- Pixi'VN requires Node.js 20.19.0 or higher (or Bun), and distribution targets differ by platform.

## Related

- [Phaser 4 GameDev Skills - Game Dev Setup](/hermes/skills/catalog/phaser4-gamedev-setup)
- [OpenGame Skills - Browser Game Dev Suite Setup](/hermes/skills/catalog/opengamehq-opengame-setup)
- [Drawcall Skills - Three.js Game Development Setup](/hermes/skills/catalog/drawcall-ai-game-skills-setup)
- [Novel to Game - Agent Skills for Story-Driven Games](/hermes/skills/catalog/novel-to-game-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start every Pixi'VN task from the index skill; it routes to the right skill through the skill map.
- Read the project's own AGENTS.md/README first; generated projects are already wired up, so do not re-scaffold.
- Several tasks need more than one skill; a new scene usually wants narration plus characters plus canvas.
- Use Game.testing for automated play-testing instead of clicking through the game by hand.
- Keep the engine up to date with pixi-vn-migration before making large changes.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
