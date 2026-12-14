---
title: "Unity Claude Skills - Game Development Setup"
description: "Setup guide for nice-wolf-studio/unity-claude-skills: 3.5K combined installs across 37 indexed listings; 37 Unity game development skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nice-wolf-studio-unity-claude-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "unity", "game development", "csharp"]
---

# Unity Claude Skills - Game Development Setup

**Source:** [nice-wolf-studio/unity-claude-skills](https://www.skills.sh/nice-wolf-studio/unity-claude-skills) via skills.sh - 3.5K combined installs across 37 indexed listings; first seen December 2026 (Dec 13, 2026 evening sweep)

**GitHub:** 41 stars, MIT license, `main` branch, last pushed 2026-09-15. Thirty-seven skills live under `skills/<name>/SKILL.md` with `references/` files for progressive disclosure, plus a `unity-ops/` hook suite.

**Category:** Game development (Unity engine skills)

**Quality Tier:** 🟢 Green. 20 of 37 sampled skills, 3 scanners each: 60 Pass, 0 Warn, 0 Fail.

nice-wolf-studio/unity-claude-skills is a comprehensive Unity 6 plugin for Claude Code that packages the entire Unity engine documentation into per-topic skills, based on Unity 6.3 LTS (6000.3). The 37 indexed listings span core concepts, domain skills (physics, graphics, UI, animation, audio, XR, multiplayer), correctness skills that catch wrong-but-compiling code, and architecture decision skills for state machines, save systems and data-driven design.

Skills auto-invoke when the agent detects relevant Unity work, and each one follows a consistent shape: core concepts, common patterns, anti-patterns with fixes, an API quick reference, and reference files loaded only on demand. That progressive disclosure keeps the agent's context small while the reference files carry the deeper API detail.

## Installation

From a marketplace you have added:

```bash
/plugin install unity
```

For local testing, clone the repo and run Claude Code with the plugin loaded:

```bash
git clone https://github.com/Nice-Wolf-Studio/unity-claude-skills.git
claude --plugin-dir ./unity-claude-skills
```

Verify the skills loaded:

```bash
/help      # Should show all unity:* skills
/context   # Check skills are within context budget
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| unity-lighting-vfx | 147 | Lighting and visual effects: lights, light probes, APV, Particle System, VFX Graph and post-processing. |
| unity-testing | 146 | Unit and integration testing with Unity Test Framework, Edit Mode and Play Mode tests. |
| unity-performance | 127 | Profiling and optimization with the Profiler, Memory Profiler and Frame Debugger. |
| unity-game-architecture | 127 | Architecture decisions: Service Locator vs Singleton vs DI, event architecture and bootstrap. |
| unity-cinemachine | 116 | Cinemachine cameras: virtual cameras, blending, follow cameras, FreeLook and camera shake. |
| unity-editor-tools | 106 | Editor scripting: custom inspectors, EditorWindows, PropertyDrawers, Gizmos and menu items. |
| unity-state-machines | 105 | State systems: FSM, Hierarchical FSM, Behavior Trees and stack-based state machines. |
| unity-lifecycle | 105 | Lifecycle correctness: initialization order, destruction timing, fake-null and execution order. |
| unity-animation | 105 | Animation: Animator Controllers, blend trees, animation clips, root motion and Timeline. |
| unity-save-system | 103 | Save and load architecture: serialization format, DTOs, versioning, migration and auto-save. |
| unity-input | 102 | Input System: Input Actions, Action Maps, Control Schemes and the PlayerInput component. |
| unity-data-driven | 101 | Data-driven design: ScriptableObject config hierarchies, JSON pipelines and designer handoff. |
| unity-2d | 101 | 2D development: sprites, sprite atlas, SpriteRenderer, tilemaps and 2D physics. |
| unity-scripting | 99 | C# scripting: MonoBehaviour lifecycle, coroutines, async/await, ScriptableObjects and events. |
| unity-3d-math | 99 | 3D math correctness: coordinate spaces, Quaternion, Vector3, Plane, Bounds and raycasting. |
| unity-foundations | 98 | Core concepts: GameObjects, Components, Transforms, Scenes, Prefabs and ScriptableObjects. |

The remaining 21 indexed listings range from 1 to 97 installs.

## Why This Matters for Hermes Agents

Unity bugs frequently compile and look correct, which is why this suite organizes its highest-value skills around the PATTERN format (WHEN/WRONG/RIGHT/GOTCHA): unity-3d-math, unity-physics-queries, unity-lifecycle, unity-input-correctness and unity-async-patterns each target a class of silent mistakes that a general agent would ship. The DECISION skills (unity-game-architecture, unity-state-machines, unity-data-driven, unity-save-system) handle the opposite problem, tradeoffs with no single right answer, and produce the right choice for a given context rather than one canonical pattern. Progressive disclosure matters for Hermes agents too: SKILL.md files stay under a few hundred lines while reference files load only when a specific API is in play, so context budget is spent on the task, not the manual. For a Hermes agent doing game work, loading the correctness skills before writing engine-adjacent code is the cheapest way to avoid the bug classes that dominate Unity review comments.

## Usage

| You say | What happens |
|---|---|
| "Set up a camera rig" | unity-cinemachine provides virtual cameras, blending, follow and state-driven setups. |
| "Why is my raycast missing?" | unity-physics-queries flags query type, LayerMask and hit ordering mistakes. |
| "Optimize my frame rate" | unity-performance applies Profiler, Memory Profiler and optimization patterns. |
| "Architect my state machine" | unity-state-machines walks FSM vs HFSM vs Behavior Trees and picks the fit. |
| "Fix my input bindings" | unity-input-correctness catches action reading and rebinding persistence bugs. |
| "Design my save system" | unity-save-system chooses serialization format, DTOs, versioning and auto-save. |

## Verification

Confirm the plugin loaded, then probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/nice-wolf-studio/unity-claude-skills/main/skills/unity-2d/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| unity-lighting-vfx | Pass | Pass | Pass |
| unity-testing | Pass | Pass | Pass |
| unity-performance | Pass | Pass | Pass |
| unity-game-architecture | Pass | Pass | Pass |
| unity-cinemachine | Pass | Pass | Pass |
| unity-editor-tools | Pass | Pass | Pass |
| unity-state-machines | Pass | Pass | Pass |
| unity-lifecycle | Pass | Pass | Pass |
| unity-animation | Pass | Pass | Pass |
| unity-save-system | Pass | Pass | Pass |
| unity-input | Pass | Pass | Pass |
| unity-data-driven | Pass | Pass | Pass |
| unity-2d | Pass | Pass | Pass |
| unity-scripting | Pass | Pass | Pass |
| unity-3d-math | Pass | Pass | Pass |
| unity-foundations | Pass | Pass | Pass |
| unity-physics-queries | Pass | Pass | Pass |
| unity-async-patterns | Pass | Pass | Pass |
| unity-multiplayer | Pass | Pass | Pass |
| unity-input-correctness | Pass | Pass | Pass |

The sample covers 20 of the 37 indexed listings.

## Limitations

- Snapshot data, verified Dec 13, 2026: 3,505 combined installs across 37 indexed listings; 41 GitHub stars; MIT; last pushed 2026-09-15. Counts drift over time.
- Two low-install listings, unity-surface-preflight and unity-cli-contract, belong to the unity-ops hook suite (1 install each) rather than the main skill set.
- All content is based on Unity 6.3 LTS documentation; projects on other Unity versions may hit API differences the patterns do not describe.
- Progressive disclosure assumes the agent loads references/ files on demand; reading only SKILL.md misses the deeper API detail.
- The repo has been quiet since the September 2026 push, so the guidance may lag newer Unity releases.

## Related

- [Awesome GameDev Skills - 77 Game Engine Agent Suite](/hermes/skills/catalog/awesome-gamedev-agent-skills-setup)
- [Game Developer Plugin - 21 Game Dev Skills Setup](/hermes/skills/catalog/custom-plugin-game-developer-setup)
- [Game Dev Agentic Skills - Godot and Bevy Suite](/hermes/skills/catalog/game-dev-agentic-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load the correctness skills (unity-3d-math, unity-physics-queries, unity-lifecycle, unity-input-correctness, unity-async-patterns) before writing engine-adjacent code.
- Use the DECISION skills (unity-game-architecture, unity-state-machines, unity-save-system) for tradeoff choices that have no single right answer.
- Copy only the skills you use into the project's .claude/skills/ directory instead of loading all 37.
- Let references/ files load on demand rather than preloading them, to keep the agent's context budget free.
- When Unity upgrades, re-fetch the docs, update the SKILL.md and references, and bump the plugin version.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
