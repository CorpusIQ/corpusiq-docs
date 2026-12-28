---
title: "fcsouza Agent Skills - Game Dev and Agent Toolkit Setup"
description: "fcsouza/agent-skills: 3.5K combined installs across 80 listings; game design, engineering and narrative skills plus agent tooling for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/fcsouza-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "game development", "godot", "game design", "coding agent"]
---

# fcsouza Agent Skills - Setup Guide

**Source:** [fcsouza/agent-skills](https://www.skills.sh/fcsouza/agent-skills) via skills.sh - 3.5K combined installs across 80 indexed listings; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 30 stars, MIT license, `main` branch, last pushed 2026-12-27, flat `skills/<name>/SKILL.md` layout (workflow commands under `skills/game-dev-commands/<name>/`), 781 files.
**Category:** Game development (design, art, engineering, narrative, infrastructure) plus standalone coding-agent skills.
**Quality Tier:** 🟡 Yellow. 20 of 80 sampled skills, 3 scanners each: 52 Pass, 8 Warn, 0 Fail.

fcsouza/agent-skills is a production-grade skill catalog for AI coding agents, built by Fabricio Cavalcante for OpenClaw, Claude Code and similar agents. The indexed listings split between a large game-development suite (design, art and assets, engineering, narrative and infrastructure) and standalone skills such as Asaas payments, the Claude Agent SDK, database performance tuning, Foundry VTT and Nano Banana 3 image generation.

The game-dev suite centers on an index skill that routes a task to the right topic skill, plus eight workflow commands (game-architect through game-playtest) that carry a project from MVP plan to shipped component. The repo also ships the fstack plugin, four skills that make an agent's work checkable: encode-corrections, runtime-verification, formal-verification and bombadil. Note that skills.sh still indexes the v1.x listing names with design-, engineering-, narrative- and infrastructure- prefixes, which the 2.0 tree renamed or dropped.

## Installation

Install individual skills with the skills CLI (the README uses `bunx`; the skills.sh listing form is `npx skills add fcsouza/agent-skills`, which the README does not carry):

```bash
bunx skills add fcsouza/agent-skills --skill game-design-fundamentals
bunx skills add fcsouza/agent-skills --skill game-dev --skill betterauth-integration --skill postgres-game-schema
bunx skills add fcsouza/agent-skills --list
```

As a Claude Code plugin:

```
/plugin marketplace add fcsouza/agent-skills
/plugin install game-dev@fcsouza-agent-skills
/plugin install fstack@fcsouza-agent-skills
/plugin install standalone-skills@fcsouza-agent-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| game-balance | 130 | Checks economy, difficulty, progression and rewards for imbalances against the MVP plan. |
| design-game-design-fundamentals | 126 | v1.x listing name for game-design-fundamentals: design loop, core loops, difficulty and reward tuning. |
| design-ui-ux-game | 118 | v1.x listing name for ui-ux-game: HUD, menus, onboarding and accessibility. |
| design-game-economy-design | 102 | v1.x listing name for game-economy-design: currencies, faucets and sinks, loot tables, exploit review. |
| game-architect | 79 | Interviews you, then writes an MVP plan with starter project files. |
| design-quest-mission-design | 79 | v1.x listing name for quest-mission-design: quests, objectives and quest trees. |
| design-skill-progression-trees | 75 | v1.x listing name for skill-progression-trees: skill trees, talent trees and unlock graphs. |
| design-level-design | 75 | v1.x listing name for level-design: levels, environments and difficulty curves. |
| game-review | 74 | Audits game code read-only for server authority, auth, payments and scope drift. |
| react-animations | 72 | Motion for React: CSS or Motion, exit animations, reduced motion and game HUD effects. |
| narrative-worldbuilding | 70 | v1.x listing name for worldbuilding: lore, factions, geography and world bibles. |
| game-lore | 69 | Adds or updates one world lore entry and keeps it consistent. |
| game-economy-design | 68 | Currencies, faucets and sinks, loot tables and exploit review. |
| game-quest | 67 | Designs one quest from objective tree to registry entry. |
| narrative-story-structure-game | 66 | v1.x listing name for story-structure-game: branching narratives, player agency and story arcs. |
| game-expand | 64 | Adds a feature to an existing MVP plan with a scoped interview. |

The remaining 64 indexed listings range from 14 to 61 installs.

## Why This Matters for Hermes Agents

Game development is a broad surface, and most of the failure modes are well known: an unbalanced economy, a backend that trusts the client, a payment flow that misses a webhook, a level that spikes in difficulty. This catalog packages those lessons as small, task-scoped skills an agent picks per job, with boilerplate and templates already written for TypeScript and common engines like Godot, Unity, Phaser and PixiJS.

The fstack plugin is the stand-out for builders who hand work to agents: encode-corrections turns every correction into a check that fails next time, runtime-verification generates a project skill that runs the real app and keeps evidence, and formal-verification reaches the races and retries that tests cannot. That is a discipline for trusting agent output, not just a library of game features.

For a Hermes agent, the practical value is the index skill: asking for a game feature routes to the right topic skill and states the project conventions, so the agent does not improvise a schema or a queue pattern from memory.

## Usage

| You say | What happens |
|---|---|
| "Build me a matchmaking system" | game-dev routes to matchmaking-system, which provides lobby and matchmaker boilerplate. |
| "Interview me and plan a new game" | game-architect interviews you and writes an MVP plan with starter files. |
| "Check my game's economy for imbalance" | game-balance reports imbalances by severity across economy, difficulty and rewards. |
| "Turn my corrections into checks" | encode-corrections turns each correction into a check that fails next time. |
| "Add a clan system to my game plan" | game-expand scopes the feature against the MVP plan and slots it into the build order. |
| "Audit my game code before I commit" | game-review runs a read-only audit for server authority, auth, payments and scope drift. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/fcsouza/agent-skills/main/skills/game-design-fundamentals/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/fcsouza/agent-skills/main/skills/game-dev-commands/game-architect/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| game-balance | Pass | Pass | Pass |
| design-game-design-fundamentals | Pass | Pass | Pass |
| design-ui-ux-game | Pass | Pass | Pass |
| design-game-economy-design | Pass | Pass | Pass |
| game-architect | Warn | Pass | Warn |
| design-quest-mission-design | Pass | Pass | Pass |
| design-skill-progression-trees | Pass | Pass | Pass |
| design-level-design | Pass | Pass | Pass |
| game-review | Pass | Pass | Warn |
| react-animations | Pass | Pass | Warn |
| narrative-worldbuilding | Pass | Pass | Pass |
| game-lore | Pass | Pass | Warn |
| game-economy-design | Pass | Pass | Pass |
| game-quest | Pass | Pass | Warn |
| narrative-story-structure-game | Pass | Pass | Pass |
| game-expand | Pass | Pass | Pass |
| game-build | Pass | Warn | Warn |
| narrative-quest-narrative-coherence | Pass | Pass | Pass |
| game-design-fundamentals | Pass | Pass | Pass |
| narrative-character-design-narrative | Pass | Pass | Pass |

The sample covers 20 of 80 indexed listings, with 52 Pass, 8 Warn and 0 Fail across the three scanners. The eight Warn cells sit in game-architect (Gen Agent Trust Hub and Snyk), game-build (Socket and Snyk), and game-review, react-animations, game-lore and game-quest (Snyk each). The other 60 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-27: 3,450 combined installs across 80 indexed listings; 30 GitHub stars; MIT; last pushed 2026-12-27. Counts drift over time.
- Only 20 of the 80 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The install index still carries v1.x prefixed names (design-, engineering-, narrative-, infrastructure-) that the 2.0 tree renamed or removed; the README's upgrade notes map the old names to the current ones.
- The workflow commands and fstack skills run as Claude Code slash commands (/game-dev:<name> and /fstack:<name>), which only apply inside Claude Code.
- The eight workflow commands live under skills/game-dev-commands/ rather than skills/, a layout quirk to note before reading files manually.

## Related

- [Game Design Skills Bundle - Design Audit Suite Setup](/hermes/skills/catalog/stanestane-game-design-skills-bundle-setup)
- [Agentic Gamedev Skills - Mini-Game and Godot Workflows](/hermes/skills/catalog/abagames-agentic-gamedev-skills-setup)
- [Three.js Skills - WebGL Design and Game Development Setup](/hermes/skills/catalog/softwareinfocus-threejs-skills-setup)
- [OpenGame Skills - Browser Game Dev Suite Setup](/hermes/skills/catalog/opengamehq-opengame-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the game-dev index skill plus only the topic skills a job needs; a short skill list loads faster and routes more reliably.
- Start a project with game-architect so the MVP plan exists before game-build or game-balance can act on it.
- Adopt one fstack skill at a time, starting with encode-corrections; they chain but work independently.
- Run game-review read-only before committing game code; it checks server authority, auth, payments and scope drift.
- When upgrading from 1.x, use the README's removal command to clear prefixed skill names before reinstalling.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
