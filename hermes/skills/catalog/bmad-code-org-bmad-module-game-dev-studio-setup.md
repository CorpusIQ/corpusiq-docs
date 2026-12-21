---
title: "BMad Game Dev Studio - Game Development Skills Setup"
description: "bmad-code-org/bmad-module-game-dev-studio: 5.1K combined installs across 33 listings; structured game dev workflows from research through production."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bmad-code-org-bmad-module-game-dev-studio-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "game development", "workflow", "godot", "unity"]
---

# BMad Game Dev Studio - Setup Guide

**Source:** [bmad-code-org/bmad-module-game-dev-studio](https://www.skills.sh/bmad-code-org/bmad-module-game-dev-studio) via skills.sh - 5.1K combined installs across 33 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 302 stars, MIT license (README; GitHub license field reports NOASSERTION), `main` branch, last pushed 2026-12-06, one SKILL.md per role under `src/agents/` and per workflow under `src/workflows/` (323 files).
**Category:** Game development workflows
**Quality Tier:** 🟠 Orange. 20 of 33 sampled skills, 3 scanners each: 49 Pass, 10 Warn, 1 Fail.

BMad Game Dev Studio (BMGD) adapts the BMad Method framework to game development. Built by game industry veterans, it guides an agent through product research, technical design, narrative design, and a full epic-driven production cycle, with first-class support for Unity, Unreal, Godot and Roblox and 21 supported game types. The suite splits work into named roles (game designer, architect, developer, solo dev, tech writer) plus a larger set of single-purpose workflow skills.

BMGD is a planning and orchestration layer, not an asset generator: it does not create art, animations, music or a full game from scratch. It works alongside coding agents such as Claude Code, Cursor and GitHub Copilot, offering a quick flow (`/bmgd-quick-dev`) for prototyping and a full production path (`/bmad-help`) for larger projects.

## Installation

The README installs BMGD as a module of BMad Method rather than through skills.sh:

```bash
npx bmad-method install
```

Select Game Dev Studio from the module list; the README notes you can skip the main BMM module if you only use Game Dev Studio. The skills.sh listing command is:

```bash
npx skills add bmad-code-org/bmad-module-game-dev-studio
```

After install, run from the project root: `/bmad-help` for guided help, `/bmgd-quick-dev` to jump into prototyping, `/bmgd-gdd` for a Game Design Document, and `/bmgd-narrative` for the story.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| gds-gdd | 171 | Create, update or validate a game's Game Design Document, the primary design artifact. |
| gds-create-narrative | 170 | Build narrative documentation with story structure, characters, dialogue and world-building. |
| gds-brainstorm-game | 168 | Facilitate game brainstorming sessions with game-specific techniques. |
| gds-create-game-brief | 161 | Produce, edit or validate a game brief before detailed design. |
| gds-agent-game-designer | 161 | The game designer role for creative vision, GDD creation and narrative design. |
| gds-playtest-plan | 160 | Create structured playtesting plans for user feedback. |
| gds-game-architecture | 160 | Design scale-adaptive game architecture with engine systems and networking. |
| gds-ux | 159 | Plan game UX, UI and HUD design specifications. |
| gds-agent-game-architect | 154 | The game systems architect for technical architecture and engine design. |
| gds-test-design | 153 | Create comprehensive game test scenarios. |
| gds-performance-test | 153 | Design a game performance testing strategy. |
| gds-domain-research | 153 | Conduct game domain and industry research. |
| gds-agent-game-dev | 153 | The consolidated developer for story execution, code, review, QA and sprints. |
| gds-test-framework | 152 | Initialize a game test framework for Unity, Unreal or Godot. |
| gds-sprint-planning | 152 | Generate sprint status tracking from epics. |
| gds-e2e-scaffold | 152 | Scaffold end-to-end testing infrastructure. |
| gds-generate-project-context | 152 | Create an optimized project-context.md for agent consistency. |

The remaining 16 indexed listings range from 149 to 151 installs.

## Why This Matters for Hermes Agents

Game development produces the same artifacts as any software project, but with heavier design and QA weight: a game design document, a narrative bible, engine architecture, playtest plans and a long production tail. BMGD turns each of those into a named, invocable workflow, so an agent does not have to reconstruct a design-to-ship process from scratch for every new prototype.

The engine coverage is the standout. gds-game-architecture ships engine-specific knowledge for Godot, Unity, Unreal, Phaser and Roblox, and gds-test-framework initializes testing per engine. That means a builder can hand the agent a genre and a target engine and get back a plan that already respects the platform's conventions.

The agent roles matter for delegation. gds-agent-game-architect, gds-agent-game-designer and gds-agent-game-dev each wrap a persona with its own customize.toml, so a multi-agent setup can split architecture, design and implementation the way a studio would.

## Usage

| You say | What happens |
|---|---|
| "Plan a tactical sci-fi RPG" | `/bmad-help` opens the guided path and recommends genre-specific workflows. |
| "Write the GDD for my roguelike" | gds-gdd creates or validates a Game Design Document with mechanics, progression and epics. |
| "Brainstorm game ideas" | gds-brainstorm-game runs a structured ideation session. |
| "Set up testing for my Godot project" | gds-test-framework initializes a Godot test framework. |
| "Research the mobile puzzle market" | gds-domain-research produces a domain and competitive landscape report. |
| "Check our sprint status" | gds-sprint-planning or gds-sprint-status summarizes epics and surfaces risks. |
| "Generate project context for this repo" | gds-generate-project-context writes an optimized project-context.md. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/bmad-code-org/bmad-module-game-dev-studio/main/src/agents/gds-agent-game-architect/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/bmad-code-org/bmad-module-game-dev-studio/main/src/workflows/2-design/gds-gdd/SKILL.md | head -12
```

After install, confirm the module is available through `npx bmad-method install` and that the slash commands (`/bmad-help`, `/bmgd-quick-dev`) resolve in the agent.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| gds-gdd | Pass | Pass | Pass |
| gds-create-narrative | Pass | Pass | Pass |
| gds-brainstorm-game | Fail | Pass | Pass |
| gds-create-game-brief | Pass | Warn | Warn |
| gds-agent-game-designer | Warn | Warn | Pass |
| gds-playtest-plan | Warn | Pass | Pass |
| gds-game-architecture | Pass | Pass | Pass |
| gds-ux | Pass | Pass | Pass |
| gds-agent-game-architect | Warn | Warn | Pass |
| gds-test-design | Pass | Pass | Pass |
| gds-performance-test | Pass | Pass | Pass |
| gds-domain-research | Pass | Pass | Warn |
| gds-agent-game-dev | Pass | Pass | Pass |
| gds-test-framework | Pass | Pass | Pass |
| gds-sprint-planning | Pass | Pass | Pass |
| gds-e2e-scaffold | Pass | Pass | Pass |
| gds-generate-project-context | Pass | Pass | Pass |
| gds-test-review | Pass | Pass | Pass |
| gds-test-automate | Pass | Warn | Pass |
| gds-sprint-status | Warn | Pass | Pass |

The sample covers 20 of 33 indexed listings. One sampled skill carries a Fail (gds-brainstorm-game on the Gen Agent Trust Hub), and 10 cells are Warn; the rest pass all three scanners. gds-create-game-brief and gds-agent-game-architect each carry two Warn cells.

## Limitations

- Snapshot data, verified 2026-12-21: 5,090 combined installs across 33 indexed listings; 302 GitHub stars; MIT license; last pushed 2026-12-06. Counts drift over time.
- GitHub reports NOASSERTION for the license while the README and the in-tree LICENSE declare MIT; treat the repository as MIT-licensed but note the SPDX mismatch.
- BMGD does not generate art assets, animations, music or a full game implementation; it plans and orchestrates, leaving those to other tools.
- The four agent-role skills each ship a customize.toml and a persona; some of their conventions are tuned for the BMad Method ecosystem rather than a generic Hermes setup.
- The install index is larger than a typical single-purpose repo (33 listings), and several workflows share supporting assets under `src/workflows/`, so review a workflow's steps folder before trusting its default behavior.

## Related

- [BMAD Planning and Orchestrator - Claude Code Plugin](/hermes/skills/catalog/aj-geddes-claude-code-bmad-skills-setup)
- [Claude Code Game Studios - Game Dev Agent Suite Setup](/hermes/skills/catalog/donchitos-game-studios-setup)
- [Alan Skills - Plan, Test and Review PRs](/hermes/skills/catalog/alan-skills-setup)
- [BMad Test Architecture - Enterprise QA Skills Setup](/hermes/skills/catalog/bmad-test-architecture-enterprise-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use `/bmgd-quick-dev` to skip planning for prototypes and `/bmad-help` for full production; pick the path before starting.
- Game Dev Studio runs on its own, so you can skip the main BMM module if you only need the game workflows.
- The 21 game types under `src/workflows/2-design/gds-gdd/assets/game-types/` drive genre-specific planning; name your genre early.
- The `docs/how-to/` folder holds engine setup guides for Godot, Unity and Unreal; read them before scaffolding.
- Keep the `.claude-plugin/marketplace.json` in mind if you distribute the skills through a plugin marketplace.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
