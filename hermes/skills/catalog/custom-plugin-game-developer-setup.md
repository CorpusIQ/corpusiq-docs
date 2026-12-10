---
title: "Game Developer Plugin - 21 Game Dev Skills Setup"
description: "pluginagentmarketplace/custom-plugin-game-developer: 6.0K combined installs across 21 indexed listings; game developer roadmap plugin."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/custom-plugin-game-developer-setup/"
robots: "index,follow"
last_updated: "2026-12-09"
tags: ["hermes skill", "agent skill", "skill setup", "game development", "claude code plugin"]
---

# Game Developer Plugin - Setup Guide

**Source:** [pluginagentmarketplace/custom-plugin-game-developer](https://www.skills.sh/pluginagentmarketplace/custom-plugin-game-developer) via skills.sh - 6.0K combined installs across 21 indexed listings; surfaced in the December 9, 2026 sweep

**GitHub:** [pluginagentmarketplace/custom-plugin-game-developer](https://github.com/pluginagentmarketplace/custom-plugin-game-developer), 63 stars, NOASSERTION license (the README states a custom license), branch main, last pushed 2026-01-05, not archived. A Claude Code plugin with a skills/ directory of 21 skills, each carrying its own assets, references, and scripts, plus agents/, commands/, hooks/, and .claude-plugin/ metadata.

**Category:** Game developer roadmap plugin with engine-specific patterns and optimization.

**Quality Tier:** 🟡 Yellow. 30 Pass, 0 Warn, 0 Fail across 10 sampled skills; every sampled listing passes all three auditors.

custom-plugin-game-developer is a Claude Code plugin for game developers: specialized agents, 21 skills, 4 slash commands, and hooks, all in the marketplace format. Each skill follows a Golden Format with a SKILL.md, an assets config, a references guide, and a helper script. The skills span design theory, level design, mechanics, engines, audio, rendering, shaders, networking, monetization, and shipping.

The collection is structured as a roadmap, so an agent can pull one discipline at a time: game-design-theory for why games are fun, level-design for pacing and space, gameplay-mechanics for interactions and feedback loops, and so on. The engine-specific skills cover Unity, Unreal Engine, and Godot.

## Installation

From the marketplace:

```bash
/plugin marketplace add pluginagentmarketplace/custom-plugin-game-developer
/plugin install custom-plugin-game-developer@pluginagentmarketplace-game-developer
```

Local:

```bash
git clone https://github.com/pluginagentmarketplace/custom-plugin-game-developer.git
cd custom-plugin-game-developer
/plugin load .
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| game-design-theory | 3,005 | Design theory: MDA framework, player psychology, balance, and progression systems. |
| level-design | 602 | Level pacing, difficulty progression, environmental storytelling, and spatial design. |
| gameplay-mechanics | 327 | Core mechanics implementation, system interactions, and feedback loops. |
| daw-music | 224 | Digital audio workstation use, composition, and interactive game music. |
| game-engines | 212 | Unity, Unreal Engine, and Godot workflows, architecture, and production practices. |

The remaining 16 indexed listings range from 72 to 194 installs.

## Why This Matters for Hermes Agents

The plugin is a roadmap-shaped collection: design theory, level design, mechanics, engines, audio, rendering, shaders, networking, monetization, and shipping each get their own skill, so an agent can pull one topic at a time. Each skill ships a helper script next to its reference guide, which gives agents a concrete tool rather than only prose. The engine-specific skills span Unity, Unreal, and Godot, which matters for agents that need per-engine workflow differences instead of generic advice. The specialized agents split expertise by discipline, so a game design task routes differently from a rendering task. For an agent builder, the per-skill asset and script layout is a clean template for shipping runnable guidance. The custom license is the main thing to check before reuse.

## Usage

| You say | What happens |
|---|---|
| Teach me why games are fun | game-design-theory loads MDA framework, player psychology, and balance principles. |
| Design a level for my platformer | level-design loads pacing, difficulty, and environmental storytelling guidance. |
| Implement a mechanic | gameplay-mechanics loads system interaction and feedback loop patterns. |
| Write some game music | daw-music loads DAW composition and interactive music guidance. |
| Help me choose an engine | game-engines loads Unity, Unreal, and Godot workflow and architecture guidance. |
| Optimize my shaders | shader-techniques loads advanced shader and rendering optimization guidance. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/pluginagentmarketplace/custom-plugin-game-developer/main/skills/game-design-theory/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/pluginagentmarketplace/custom-plugin-game-developer/main/skills/level-design/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/pluginagentmarketplace/custom-plugin-game-developer
```

Both SKILL.md paths and the skills.sh source page resolve (all three return 200).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-09) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| game-design-theory | Pass | Pass | Pass |
| level-design | Pass | Pass | Pass |
| gameplay-mechanics | Pass | Pass | Pass |
| daw-music | Pass | Pass | Pass |
| game-engines | Pass | Pass | Pass |
| particle-systems | Pass | Pass | Pass |
| shader-techniques | Pass | Pass | Pass |
| programming-architecture | Pass | Pass | Pass |
| graphics-rendering | Pass | Pass | Pass |
| game-tools-workflows | Pass | Pass | Pass |

All 10 sampled listings pass all three auditors. 10 of 21 listings sampled.

## Limitations

- Snapshot data, verified 2026-12-09: 5,999 combined installs across 21 indexed listings; 63 GitHub stars; NOASSERTION license; last pushed 2026-01-05. Counts drift over time.
- GitHub reports the license as NOASSERTION; the README states a custom license and the repo carries a LICENSE file, so confirm the terms before reuse.
- The table above shows only the 5 listings at or above 200 installs; the other 16 indexed listings range from 72 to 194 installs and are not shown.
- Security verdicts are sampled on 10 of 21 listings; re-check the security pages on skills.sh before production use.

## Related

- [GodotPrompter - Godot 4.x Agent Skills Framework](/hermes/skills/catalog/jame581-godotprompter-setup)
- [Unity Agent Plugin - Official Game Dev Skills Setup](/hermes/skills/catalog/unity-technologies-unity-agent-plugin-setup)
- [OpenGame - Game Shipping Skills for Agents Setup](/hermes/skills/catalog/opengame-setup)
- [Agent Sprite Forge - 2D Game Art Generation Setup](/hermes/skills/catalog/agent-sprite-forge-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install from the marketplace for the full set of agents, skills, and commands in one go.
- Each skill carries a helper script, so run the script when you want the tooling, not just the reference prose.
- Start with game-design-theory and game-engines to anchor the roadmap, then pull discipline skills as needed.
- The engine-specific skills differ by engine, so name your engine up front to route to the right guidance.
- Review the custom license terms before shipping anything built on these skills.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
