---
title: "Pbzona Godot Skills - Godot 4 and Game Design Setup"
description: "pbzona/godot-skills: 3.1K combined installs across 15 listings; agent skills for Godot 4 development and engine-agnostic game design."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pbzona-godot-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "godot", "game design", "gdscript"]
---

# Pbzona Godot Skills - Setup Guide

**Source:** [pbzona/godot-skills](https://www.skills.sh/pbzona/godot-skills) via skills.sh - 3.1K combined installs across 15 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 5 stars, MIT license, `main` branch, last pushed 2026-07-21, one skill per folder under `skills/` with `SKILL.md` and a `references/` subfolder, 66 files.
**Category:** Godot 4 game development and engine-agnostic game design
**Quality Tier:** 🟢 Green. 15 of 15 sampled skills, 3 scanners each: 45 Pass, 0 Warn, 0 Fail.

pbzona/godot-skills is a focused catalog of agent skills for Godot 4 development and engine-agnostic game design. It splits into two halves: eleven Godot development skills that cover nodes, scenes, gameplay, UI, architecture, math, mobile and desktop exports, and four design skills that cover mechanics, systems, balance and vocabulary. Every skill pairs a `SKILL.md` with a `references/` folder of deep-dive notes, so the agent can pull the exact technique only when a job needs it.

The suite is deliberately layered. Request-scoped skills like godot-2d-gameplay or godot-ui answer a specific implementation question, while godot-game-architecture and game-systems-design set the boundaries that keep the smaller skills from drifting apart. The installer is the standard Vercel skills CLI, and the README carries clear list, single-skill, and all-skills variants.

## Installation

Install every skill with the skills CLI, or list and pick:

```bash
npx skills add pbzona/godot-skills
npx skills add pbzona/godot-skills --list
```

Install one skill globally for OpenCode, or every skill for all detected agents:

```bash
npx skills add pbzona/godot-skills --skill godot-fundamentals --agent opencode --global --yes
npx skills add pbzona/godot-skills --all
```

Run a skill without installing it:

```bash
npx skills use pbzona/godot-skills@godot-fundamentals | claude
```

The repository is a GitHub skill source, not an npm package; `npx` only runs the installer.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| godot-fundamentals | 254 | Godot 4.x nodes, scenes, resources, Input Map, project setup and editor workflow for foundational projects. |
| godot-game-architecture | 249 | Authoritative state, data ownership, managers, autoloads, scene flow and save/load boundaries. |
| game-balance | 241 | Numerical balance for weapons, units, encounters, progression, loot, difficulty and economies using targets, curves and simulation. |
| godot-ui | 238 | Responsive Control interfaces with anchors, containers, themes, focus navigation and accessibility. |
| godot-programming-patterns | 230 | SOLID design, typed signals, command objects, undo/redo and object pooling in GDScript. |
| game-systems-design | 227 | Models games as interacting parts, state, relationships, feedback and core/meta loops for cross-system architecture. |
| game-mechanics-design | 223 | Selects and prototypes player-facing mechanics for choices, challenge, progression, quests, combat and rewards. |
| godot-3d-gameplay | 213 | 3D controllers, third-person cameras, SpringArm3D, environments, lights and shadows. |
| godot-2d-gameplay | 211 | 2D movement, physics, tilemaps, animation, hitboxes, projectiles, health and game feel. |
| gamedev-math | 190 | Game math in typed GDScript: vectors, transforms, steering, projection, raycasts and shader math. |
| godot-mobile | 186 | Mobile games for Android and iOS: viewport scaling, safe areas, touch, lifecycle and signed exports. |
| godot-procedural-generation | 179 | Deterministic procedural generation with seeded RNG, roguelike rooms, dungeon graphs and validation. |
| godot-navigation-ai | 178 | Pathfinding and movement AI with NavigationRegion2D, avoidance, RTS selection and chase states. |
| game-design-vocabulary | 166 | Precise language for analyzing and critiquing games: actions, entities, rules, scenes, resistance and pacing. |
| godot-desktop-apps | 147 | Non-game desktop tools with feature architecture, forms, validation, persistence and desktop exports. |

No indexed listings fall below the table cutoff; all 15 appear above.

## Why This Matters for Hermes Agents

Godot 4 moves fast, and an agent that writes GDScript from memory drifts from the current API the moment a request goes past a toy example. These skills pin the 4.x way of doing things: typed GDScript, CharacterBody2D/3D controllers, TileMapLayer worlds, NavigationRegion2D, and the Input Map, each with the exact node and call an agent should reach for.

The design half matters just as much for builders who ship actual games. game-balance, game-systems-design, game-mechanics-design and game-design-vocabulary give a shared vocabulary and measurable targets, so tuning and critiquing are grounded in models and spreadsheets rather than vibes. Each design skill explicitly defers to its siblings, which keeps a Hermes agent from doing a balance pass when it was asked to pick mechanics.

For a builder, the payoff is an agent that composes scene trees, sets up state ownership and save boundaries, and debugs spatial math with confidence, while staying inside the boundaries the architecture and design skills set.

## Usage

| You say | What happens |
|---|---|
| "Set up a new Godot 4 project" | Loads godot-fundamentals and walks nodes, scenes, resources and the Input Map. |
| "Give my platformer jump and dash game feel" | Loads godot-2d-gameplay and applies movement, hitboxes and combat feedback. |
| "Wire up a third-person camera" | Loads godot-3d-gameplay and configures the controller, SpringArm3D and environment. |
| "Balance my weapon damage and drop rates" | Loads game-balance and tunes values with curves, probability and telemetry targets. |
| "Generate a roguelike dungeon from a seed" | Loads godot-procedural-generation and builds seeded rooms with validation. |
| "Refactor my tightly coupled GDScript" | Loads godot-programming-patterns and applies SOLID, signals and object pooling. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/pbzona/godot-skills/main/skills/godot-fundamentals/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/pbzona/godot-skills/main/skills/godot-2d-gameplay/SKILL.md | head -8
```

After installing, confirm the skill landed in the agent's skills directory and read its `SKILL.md` frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| godot-fundamentals | Pass | Pass | Pass |
| godot-game-architecture | Pass | Pass | Pass |
| game-balance | Pass | Pass | Pass |
| godot-ui | Pass | Pass | Pass |
| godot-programming-patterns | Pass | Pass | Pass |
| game-systems-design | Pass | Pass | Pass |
| game-mechanics-design | Pass | Pass | Pass |
| godot-3d-gameplay | Pass | Pass | Pass |
| godot-2d-gameplay | Pass | Pass | Pass |
| gamedev-math | Pass | Pass | Pass |
| godot-mobile | Pass | Pass | Pass |
| godot-procedural-generation | Pass | Pass | Pass |
| godot-navigation-ai | Pass | Pass | Pass |
| game-design-vocabulary | Pass | Pass | Pass |
| godot-desktop-apps | Pass | Pass | Pass |

All 15 sampled skills cleared all three scanners (45 Pass, 0 Warn, 0 Fail). These are prose-and-reference skills with no bundled executable code, which is consistent with the clean verdicts, but re-check before production use.

## Limitations

- Snapshot data, verified 2027-01-01: 3,132 combined installs across 15 indexed listings; 5 GitHub stars; MIT; last pushed 2026-07-21. Counts drift over time.
- The repository has not seen a push since mid-2026, so Godot 4.x API coverage may lag newer point releases.
- Skills are documentation and GDScript guidance, not executable tools; they do not bundle a game engine or assets.
- Design skills defer to each other by design, so a single skill rarely answers a whole design question alone.

## Related

- [Godot Skills - Godot 4.x Game Development Setup](/hermes/skills/catalog/vl4dt-godot-skills-setup)
- [CC Godot - Game Development Plugin for Agents](/hermes/skills/catalog/cc-godot-setup)
- [Agentic Gamedev Skills - Mini-Game and Godot Workflows](/hermes/skills/catalog/abagames-agentic-gamedev-skills-setup)
- [Godot 4 Skills - AI Coding Assistant Setup](/hermes/skills/catalog/ziva-sh-godot-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill with `--skill <name>` instead of `--all`; a short skill list loads faster.
- Pair a design skill with its matching development skill, such as game-balance with godot-2d-gameplay.
- Use `npx skills use pbzona/godot-skills@<skill>` to try a skill without a permanent install.
- Ask for the task, not the skill name, and let the agent route to the right reference folder.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
