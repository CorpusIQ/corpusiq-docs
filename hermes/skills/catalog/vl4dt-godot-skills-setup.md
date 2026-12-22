---
title: "Godot Skills - Godot 4.x Game Development Setup"
description: "vl4dt/godot-skills: 2.3K combined installs across 22 listings; Godot 4.x game development skills covering GDScript, C#, physics, UI and more."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vl4dt-godot-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "godot", "game development", "gdscript"]
---

# Godot Skills - Setup Guide

**Source:** [vl4dt/godot-skills](https://www.skills.sh/vl4dt/godot-skills) via skills.sh - 2.3K combined installs across 22 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 52 stars, MIT license, `main` branch, last pushed 2026-08-25, 22 skill directories under `skills/` plus a `docs/skill-template/`, an optional MCP bridge and example projects (164 files).
**Category:** Game development / Godot 4.x
**Quality Tier:** 🟠 Orange. 20 of 22 sampled skills, 3 scanners each: 59 Pass, 0 Warn, 1 Fail.

Godot Skills is a distributable open-source package of Godot 4.x game development skills for AI coding agents, with full Godot 4.7 feature coverage. It ships as an npm package (`@vl4dt/godot-skills`) and follows the Agent Skills Open Standard, so it works with pi-agent, Claude Code, Codex CLI and 30+ other agents.

Each skill covers one slice of the engine: GDScript patterns, C# Mono patterns, physics, animation, UI, audio, networking, state management, save systems, shaders and VFX, performance and debugging. The headless-workflow skill is the standout for coding agents, documenting a full loop that validates GDScript with `--check-only`, imports projects, runs gdUnit4 tests, safely hand-edits text scenes and exports Android or iOS builds from the CLI without opening the editor.

An optional Phase 2 MCP bridge gives live editor integration: when the Godot editor runs with the bridge plugin enabled, skills can query scene trees, run scenes and inspect debugger output. Without the editor, every skill degrades gracefully to static knowledge.

## Installation

The README's primary installer is pi-agent; the skills.sh listing command is:

```bash
npx skills add vl4dt/godot-skills
```

The README's own install commands are:

```bash
pi install npm:@vl4dt/godot-skills
pi install git:github.com/vl4dt/godot-skills@v0.1.0
```

For agents that read a skills directory directly, copy the `skills/` folder into place:

```bash
cp -r /path/to/godot-skills/skills ~/.claude/skills/
cp -r /path/to/godot-skills/skills ~/.codex/skills/
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| godot-shaders-vfx | 122 | Custom rendering effects with Godot Shader Language, particle systems and post-processing. |
| godot-headless-workflow | 122 | Build and validate Godot games as a coding agent without opening the editor: headless checks, gdUnit4 tests, CLI exports. |
| godot-performance | 121 | Profile and optimize Godot projects: memory, instancing, LOD, draw calls and mobile-specific tuning. |
| godot-gdscript-patterns | 117 | Write and review idiomatic GDScript: node composition, typed signals, singletons and event buses. |
| godot-debugging | 115 | Debug Godot games with print vs push_error, the debugger panel and export troubleshooting. |
| godot-physics | 109 | Collision layers, rigid body dynamics, character controllers and area triggers. |
| godot-ui | 102 | Build menus, HUDs and inventory screens with Control nodes, containers and themes. |
| godot-project-setup | 102 | Scaffold a new Godot project with folder structure, export presets and GDScript or C# init. |
| godot-audio | 102 | AudioStreamPlayer hierarchy, bus mixing, spatial audio and dynamic music. |
| godot-state-management | 101 | Enum states, finite state machines and behavior trees for characters and game flow. |
| godot-code-review | 101 | Review Godot projects for pitfalls, performance issues, memory leaks and anti-patterns. |
| godot-save-systems | 100 | Resource-based saves, JSON vs binary serialization and migration strategies. |
| godot-architecture | 100 | ECS-like composition, scene organization and signal-based dependency injection. |
| godot-47-migration | 99 | Migrate an existing Godot 4.x project to 4.7, including HDR, Steam Frame and breaking changes. |
| godot-input | 98 | Input maps, action polling vs events, gamepad support and remapping UI. |
| godot-brainstorming | 98 | Architecture decisions across genres: scene organization, state machines and network architecture. |

The remaining 6 indexed listings range from 92 to 97 installs.

## Why This Matters for Hermes Agents

Game development is full of engine-specific traps that generic coding agents get wrong: a signal typed loosely, a node freed while still referenced, an export preset that silently drops a platform. These skills encode that domain knowledge as narrow, trigger-scoped instructions an agent can load on demand.

The headless-workflow skill is the most directly relevant for an agent operating in a terminal. It turns "edit GDScript, open the editor, eyeball the result" into a CI-friendly loop with `--check-only` validation, gdUnit4 tests and CLI exports, which is exactly the kind of closed loop an agent can run without a human at the editor.

Because the package follows the Agent Skills Open Standard and ships agent-specific extensions in `agents/` subdirectories, the same skills carry over to Hermes and any other SKILL.md-capable agent with minimal adaptation.

## Usage

| You say | What happens |
|---|---|
| "Scaffold a new Godot 4.7 project" | Uses godot-project-setup to lay out folders, export presets and engine init. |
| "Add a shader and particles to this scene" | Uses godot-shaders-vfx for GSL shaders and GPUParticles setup. |
| "Why does my scene crash on load?" | Uses godot-debugging to triage the error and trace the failing node. |
| "Set up character states for this platformer" | Uses godot-state-management to build a finite state machine. |
| "Migrate this project to Godot 4.7" | Uses godot-47-migration to step through breaking changes. |
| "Export Android and iOS builds from CI" | Uses godot-headless-workflow for the CLI export pipeline and mobile checklist. |

## Verification

Confirm a sample SKILL.md exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/vl4dt/godot-skills/main/skills/godot-shaders-vfx/SKILL.md | head -12
```

Each skill directory holds a SKILL.md plus `agents/claude-code.yaml` and `agents/openai.yaml` extension files; the `docs/skill-template/` directory documents the expected structure.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| godot-shaders-vfx | Pass | Pass | Pass |
| godot-headless-workflow | Pass | Pass | Fail |
| godot-performance | Pass | Pass | Pass |
| godot-gdscript-patterns | Pass | Pass | Pass |
| godot-debugging | Pass | Pass | Pass |
| godot-physics | Pass | Pass | Pass |
| godot-ui | Pass | Pass | Pass |
| godot-project-setup | Pass | Pass | Pass |
| godot-audio | Pass | Pass | Pass |
| godot-state-management | Pass | Pass | Pass |
| godot-code-review | Pass | Pass | Pass |
| godot-save-systems | Pass | Pass | Pass |
| godot-architecture | Pass | Pass | Pass |
| godot-47-migration | Pass | Pass | Pass |
| godot-input | Pass | Pass | Pass |
| godot-brainstorming | Pass | Pass | Pass |
| godot-animation | Pass | Pass | Pass |
| godot-networking | Pass | Pass | Pass |
| godot-inventory-economy | Pass | Pass | Pass |
| godot-i18n | Pass | Pass | Pass |

The sample covers 20 of 22 indexed listings. Nineteen of the sampled skills pass all three scanners; godot-headless-workflow carries a single Snyk Fail. The other two listings, godot-dialog-systems and godot-csharp-patterns, carry no verdicts in this snapshot.

## Limitations

- Snapshot data, verified 2026-12-22: 2,277 combined installs across 22 indexed listings; 52 GitHub stars; MIT license; last pushed 2026-08-25. Counts drift over time.
- The MCP bridge is optional and requires a running Godot 4.7+ editor with the bridge plugin; without it, skill MCP calls return error code -32000 and skills fall back to static knowledge.
- godot-headless-workflow carries a Snyk Fail verdict; review its references before running its export pipeline.
- Two of 22 indexed listings were not sampled by the scanners.
- The package is oriented toward pi-agent installs; other agents copy the `skills/` directory manually.

## Related

- [CC Godot - Game Development Plugin for Agents](/hermes/skills/catalog/cc-godot-setup)
- [GSD Core - Spec-Driven Development Workflow Skills](/hermes/skills/catalog/gsd-core-setup)
- [Khasky Agent Skills - Code Review and Debug Suite Setup](/hermes/skills/catalog/khasky-awesome-agent-skills-setup)
- [Roblox Game Dev Skills - Claude Code Suite Setup](/hermes/skills/catalog/roblox-game-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use godot-headless-workflow with `--check-only` and gdUnit4 in CI so every GDScript change is validated without opening the editor.
- Read the skill's `agents/` extension files when targeting a specific harness; they tune the same SKILL.md for Claude Code or OpenAI agents.
- Only enable the MCP bridge when you need live editor introspection; the Phase 1 skills work fine without it.
- Start with godot-project-setup on a greenfield project, then godot-architecture before the codebase grows.
- Follow `docs/adr/` for the package's own design decisions, including progressive disclosure and naming conventions.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
