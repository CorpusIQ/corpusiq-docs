---
title: "GodotPrompter - Godot 4.x Agent Skills Framework"
description: "jame581/godotprompter: 14.1K combined installs. Domain-specific skills for AI coding agents building Godot 4.x games in GDScript and C#."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jame581-godotprompter-setup/"
robots: "index,follow"
last_updated: "2026-11-30"
tags: ["hermes skill", "agent skill", "skill setup", "godot", "game development", "gdscript"]
---

# GodotPrompter - Setup Guide

**Source:** [jame581/godotprompter](https://www.skills.sh/jame581/godotprompter) via skills.sh - 14.1K combined installs across 68 indexed listings; first seen 2026-11-30 (Nov 30 evening sweep)

**GitHub:** [jame581/godotprompter](https://github.com/jame581/godotprompter), 1,009 stars, MIT license, branch master, last pushed 2026-11-29, not archived. Skills live in skills/<name>/SKILL.md at the repo root.

**Category:** Game Development - Godot 4.x agent skills (project setup, gameplay systems, rendering, multiplayer, third-party addons)

**Quality Tier:** 🔵 of 20 sampled skills, 17 pass all three scanners; save-load warns on Gen Agent Trust Hub, godot-testing warns on Snyk, and godot-project-setup fails Snyk.

GodotPrompter is an agentic skills framework for Godot 4.x game development, published under jame581 on skills.sh. It gives AI coding agents domain-specific expertise for GDScript and C# projects, and is built on top of the Superpowers plugin for Claude Code, which provides the underlying skill loading, brainstorming and workflow infrastructure.

The suite spans project setup, architecture, gameplay systems, input, physics, 2D and 3D systems, animation, shaders, audio, UI, multiplayer, web services, localization, procedural generation, XR, native extensions, multithreading and shipping, plus teaching and review skills. skills.sh indexes 68 listings: the README documents 59 skills, with the balance made up of two meta skills for authoring and releasing the framework and seven validator test fixtures.

## Installation

The recommended path is the Claude Code marketplace:

```bash
claude plugins marketplace add jame581/skillsmith
claude plugins install godot-prompter@skillsmith
```

Or install from a local clone:

```bash
git clone https://github.com/jame581/GodotPrompter.git
claude plugins marketplace add ./GodotPrompter
claude plugins install godot-prompter@godot-prompter-marketplace
```

Other supported hosts: Grok Build (`grok plugin install jame581/GodotPrompter --trust`), Antigravity CLI (`agy plugin install https://github.com/jame581/GodotPrompter`), GitHub Copilot CLI (`copilot plugin marketplace add jame581/skillsmith` then `copilot plugin install godot-prompter@skillsmith`), Cursor (`/add-plugin godot-prompter`), Codex (clone and symlink the skills directory) and OpenCode (add `godot-prompter` to the plugin list in opencode.json).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| godot-testing | 303 | TDD with GUT and gdUnit4, test structure, mocking, CI |
| particles-vfx | 289 | GPUParticles2D/3D, process materials, subemitters, trails, attractors |
| responsive-ui | 286 | Multi-resolution scaling, aspect ratios, DPI, mobile adaptation |
| godot-code-review | 286 | Review checklist for best practices, anti-patterns, Godot pitfalls |
| godot-optimization | 282 | Profiler, draw calls, physics tuning, object pooling, bottlenecks |
| gdscript-patterns | 271 | Static typing, await/coroutines, lambdas, exports, common idioms |
| scene-organization | 269 | Scene tree composition, when to split scenes, node hierarchy |
| godot-ui | 269 | Control nodes, themes, anchors, containers, layout patterns |
| assets-pipeline | 269 | Image compression, 3D scene import, audio formats, resource management |
| godot-debugging | 268 | Remote debugger, print techniques, signal tracing, error patterns |
| save-load | 266 | ConfigFile, JSON, Resource serialization, version migration |
| state-machine | 264 | Enum-based, node-based, resource-based FSM with trade-offs |
| shader-basics | 263 | Godot shader language, visual shaders, recipes, post-processing |
| 2d-essentials | 263 | TileMaps, parallax, 2D lights and shadows, particles, custom drawing |
| using-godot-prompter | 262 | Bootstrap skill that maps each skill to the host's tools |
| animation-system | 257 | AnimationPlayer, AnimationTree, blend trees, state machines |
| input-handling | 256 | InputEvent system, Input Map actions, gamepads, mouse, touch, rebinding |
| 3d-essentials | 256 | Materials, lighting, shadows, environment, GI, fog, LOD, decals |
| hud-system | 255 | Health bars, score displays, minimap, damage numbers, notifications |
| godot-project-setup | 255 | Scaffold directory structure, autoloads, .gitignore, input maps |
| resource-pattern | 254 | Custom Resources for items, stats, config, editor integration |
| export-pipeline | 251 | Platform exports, CI/CD with GitHub Actions, itch.io/Steam deploy |
| camera-system | 251 | Smooth follow, screen shake, camera zones, transitions |
| gdscript-advanced | 250 | Performance idioms, metaprogramming, @tool lifecycle |
| audio-system | 250 | Audio buses, music management, SFX pooling, spatial audio |
| ai-navigation | 250 | NavigationAgent2D/3D, steering, patrol patterns, async baking |
| player-controller | 248 | CharacterBody2D/3D movement, top-down, platformer, first-person |
| event-bus | 247 | Global EventBus autoload with typed signals |
| tween-animation | 246 | Tween class, easing, chaining, parallel sequences |
| physics-system | 244 | RigidBody, Area, raycasting, collision shapes, Jolt, ragdolls |
| localization | 244 | TranslationServer, CSV/PO files, locale switching, RTL support |
| component-system | 243 | Hitbox/Hurtbox/Health components, composition over inheritance |
| inventory-system | 241 | Resource-based items, slot management, stacking, UI binding |
| procedural-generation | 240 | Noise, BSP dungeons, cellular automata, WFC, seeded randomness |
| csharp-godot | 239 | C# conventions, GodotSharp API, project setup, GDScript interop |
| godot-brainstorming | 238 | Scene tree planning, node selection, architectural decisions |
| math-essentials | 233 | Vectors, transforms, interpolation, curves, paths, RNG |
| dependency-injection | 233 | Autoloads, service locators, @export injection, scene injection |
| addon-development | 232 | EditorPlugin, @tool scripts, custom inspectors, dock panels |
| dialogue-system | 231 | Branching dialogue trees, conditions, UI presentation |
| multiplayer-sync | 230 | MultiplayerSynchronizer, interpolation, prediction, lag compensation |
| dedicated-server | 230 | Headless export, server architecture, lobby management |
| csharp-signals | 229 | [Signal] delegates, EmitSignal, async awaiting, event architecture |
| mobile-development | 228 | Android/iOS export, signing, lifecycle, permissions, plugins, IAP |
| multiplayer-basics | 227 | MultiplayerAPI, ENet/WebSocket, @rpc annotations, Godot 3 to 4 translation |
| gdextension | 224 | godot-cpp (C++) and gdext (Rust) native extensions, interop |
| xr-development | 220 | OpenXR, XROrigin3D, hand tracking, controllers, passthrough |
| multithreading | 220 | WorkerThreadPool, Thread/Mutex/Semaphore, call_deferred |
| ability-system | 212 | Resource-based abilities, cost/cooldown/cast, buffs/debuffs, stat modifiers |
| beehave | 202 | Beehave addon, pure-GDScript behavior trees, blackboard |
| limboai | 201 | LimboAI addon, behavior trees and hierarchical state machines |
| phantom-camera | 185 | Phantom Camera addon, priority-based camera switching |
| popochiu | 183 | Popochiu addon, point-and-click adventure framework |
| dialogue-manager | 182 | Dialogue Manager addon, .dialogue syntax, cues, runtime balloons |
| godot-mentor | 171 | Teaching mode: concept, editor setup, annotated code, one next step |
| releasing-godot-prompter | 165 | Publishing new GodotPrompter releases |
| authoring-godot-prompter-skills | 160 | Authoring new GodotPrompter skills |

The remaining 11 indexed listings range from 2 to 131 installs: godot-grill (131), rendering-pipeline (90), web-export (84), web-services (79), and seven validator fixture files (bad-cross-ref, missing-checklist, session-card-broken, session-card-missing, session-card-oversized, token-budget-near, token-budget-over) at 2 each.

## Why This Matters for Hermes Agents

GodotPrompter is a worked example of building a domain-specific skills framework on top of a general skills loader. Instead of a single monolithic skill, it splits game development into dozens of small, description-matched skills (project setup, state machines, shaders, multiplayer) that an agent loads on demand, keeping per-session context small. Its SessionStart hook detects a Godot project by scanning for project.godot and injects a routing card, so skills surface automatically rather than being pasted into every prompt. The suite is also a useful reference for parity discipline: every GDScript example has a C# counterpart, enforced by a validator that fails the build on drift. For Hermes agents, the reusable ideas are the description-match loading model, the hook that injects only a small routing card, and a CI validator that keeps skill files under a hard token budget. The mentoring and brainstorming skills show how to layer teaching and design-grill delivery over the same domain knowledge without duplicating it.

## Usage

| You say | What happens |
|---|---|
| "Set up a new Godot project" | Loads godot-project-setup and scaffolds directory structure, autoloads, input map and .gitignore |
| "Add a platformer player controller with coyote time and jump buffering" | Loads player-controller and input-handling with CharacterBody2D code in GDScript and C# |
| "Design an enemy AI with patrol, chase and attack" | The godot-game-architect agent plans with ai-navigation, state-machine and animation-system |
| "Set up a 3D scene with lighting, materials and fog" | Loads 3d-essentials with PBR materials, shadow configuration and volumetric fog |
| "Add particle effects for explosions and fire" | Loads particles-vfx with GPUParticles2D/3D recipes and burst patterns |
| "Review my code for Godot best practices" | The godot-code-reviewer agent checks against the godot-code-review checklist |
| "Teach me as we go" | Switches to mentor mode, adding concept, editor setup and one next step to each answer |

## Verification

Review a skill before you rely on it, straight from the repo:

```bash
curl -sL https://raw.githubusercontent.com/jame581/godotprompter/master/skills/godot-testing/SKILL.md
```

In a clone, each skill is one directory under skills/ with a SKILL.md and, for many, a references/ subdirectory:

```bash
ls skills/
```

The repo also ships a self-check: `node scripts/validate-skills.mjs` validates every skill against the framework's own rules (frontmatter, cross-references, GDScript/C# parity, token budget).

## Security

skills.sh verdicts for sampled skills (verified 2026-11-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| godot-testing | Pass | Pass | Warn |
| particles-vfx | Pass | Pass | Pass |
| responsive-ui | Pass | Pass | Pass |
| godot-code-review | Pass | Pass | Pass |
| godot-optimization | Pass | Pass | Pass |
| gdscript-patterns | Pass | Pass | Pass |
| scene-organization | Pass | Pass | Pass |
| godot-ui | Pass | Pass | Pass |
| assets-pipeline | Pass | Pass | Pass |
| godot-debugging | Pass | Pass | Pass |
| save-load | Warn | Pass | Pass |
| state-machine | Pass | Pass | Pass |
| shader-basics | Pass | Pass | Pass |
| 2d-essentials | Pass | Pass | Pass |
| using-godot-prompter | Pass | Pass | Pass |
| animation-system | Pass | Pass | Pass |
| input-handling | Pass | Pass | Pass |
| 3d-essentials | Pass | Pass | Pass |
| hud-system | Pass | Pass | Pass |
| godot-project-setup | Pass | Pass | Fail |

## Limitations

- Snapshot data, verified 2026-11-30: 14,121 combined installs across 68 indexed listings; 1,009 GitHub stars; MIT license; last pushed 2026-11-29. Counts drift over time.
- Seven of the below-threshold listings (token-budget-over, token-budget-near, session-card-oversized, session-card-missing, session-card-broken, missing-checklist, bad-cross-ref) are validator test fixtures under scripts/fixtures/, not user-facing skills.
- The repository uses the master branch, not main, so raw GitHub URLs must keep master.
- Skills load by description match, so each one costs a little context in every session; unneeded skills can be disabled per host.
- Security verdicts are a point-in-time sample of 20 skills; one fails Snyk and two warn, so re-check before production use.

## Related

- [GD Agentic Skills - Godot 4 Agent Setup](/hermes/skills/catalog/gd-agentic-skills-setup)
- [Superpowers - Agentic Skills Framework Setup](/hermes/skills/catalog/superpowers-setup)
- [Agent Toolkit - 44 Skills for Coding Agents Setup](/hermes/skills/catalog/agent-toolkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the full framework rather than individual skills: skills reference each other through a routing card, and several skills compose into multi-skill workflows.
- Use the SessionStart hook to your advantage: it detects project.godot and injects the routing card automatically, but subagents do not receive it, so add a GodotPrompter section to AGENTS.md or CLAUDE.md for subagent work.
- Say "teach me as we go" to switch to mentor mode, which adds concept, editor setup and one next step to every answer.
- The bootstrap skill (using-godot-prompter) documents how to disable unneeded skills per host when context budget matters.
- Run `node scripts/validate-skills.mjs` before contributing a new skill; it enforces frontmatter, cross-references, GDScript/C# parity and the 16 KB token budget.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
