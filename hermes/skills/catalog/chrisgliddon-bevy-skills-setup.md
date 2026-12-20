---
title: "Bevy Skills - Rust Game Engine Agent Skills Setup"
description: "chrisgliddon/bevy-skills: 6.2K combined installs across 32 listings; Bevy 0.20 and Rust skills for ECS, rendering, physics, UI, and migration."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/chrisgliddon-bevy-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "bevy", "rust", "game engine", "ecs"]
---

# Bevy Skills - Setup Guide

**Source:** [chrisgliddon/bevy-skills](https://www.skills.sh/chrisgliddon/bevy-skills) via skills.sh - 6.2K combined installs across 32 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 47 stars, MIT license, `main` branch, last pushed 2026-11-03, 32 skills under `skills/<name>/SKILL.md` with per-skill `references/` and `scripts/` (184 files).
**Category:** Rust game engine / Bevy development
**Quality Tier:** 🟢 Green. 20 of 32 sampled skills, 3 scanners each: 60 Pass, 0 Warn, 0 Fail.

Bevy Skills is an MIT-licensed collection of 32 AI agent skills from chrisgliddon for Bevy 0.20 and Rust maintainability tooling, inspired by PixiJS Skills. Each skill is a folder under `skills/<name>/` with a `SKILL.md` whose YAML frontmatter auto-loads it for relevant tasks; the body is a tight, code-first reference for one Bevy concept, with Rust snippets compile-checked against `bevy = "0.20"` in a sibling tester crate.

The collection spans the ECS triangle (components, queries, systems), core concepts, rendering, PBR materials, animation, VFX, audio, UI, accessibility, input, persistence, testing, profiling, WASM/WebGPU, a voxel pipeline, engine migration guides, and a similarity-rs duplicate-code detector. A `bevy` router skill pins the engine version and routes to the right sibling skill.

## Installation

The README's universal install route auto-detects your agent:

```bash
npx skills add https://github.com/chrisgliddon/bevy-skills
```

Claude Code users can add the marketplace instead:

```bash
/plugin marketplace add chrisgliddon/bevy-skills
```

For OpenCode, Cursor, Codex, or Pi, copy or symlink the `skills/` directory into the agent's skills directory (`~/.config/opencode/skills/`, `~/.cursor/skills/`, `~/.codex/skills/`, or `~/.pi/agent/skills/`). OpenCode reads `~/.claude/skills/` natively, so no duplication is needed if both agents are installed.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bevy | 227 | Router; pins Bevy 0.20 and indexes every sibling skill, read first. |
| bevy-ui | 227 | Node, Button, Interaction, children macros, TextFont, InputFocus, BorderRadius, BackgroundColor. |
| bevy-cameras | 220 | Camera3d/Camera2d, render targets, free/pan controls, third-person orbit. |
| bevy-ecs-systems | 219 | SystemParam, SystemSet, run conditions, ordering, state schedules, runtime removal. |
| bevy-ecs-queries | 219 | Query filters, change detection, par_iter, iter_many, lenses. |
| bevy-cargo-features | 219 | 2d/3d/ui Cargo feature collections, feature renames, WASM trim. |
| bevy-ecs-components | 218 | Component derive, required components, observers, hooks, storage. |
| bevy-core-concepts | 218 | App, Plugin, schedules, Update vs FixedUpdate, exclusive systems. |
| bevy-pbr-materials | 214 | StandardMaterial, custom Material, meshes, lights, shadows, atmosphere. |
| bevy-animation | 204 | glTF clips, AnimationGraph, transitions, masks, events, tweening. |
| bevy-vfx | 202 | Hanabi 0.20 particles, shaders, Gaussian splats, non-Hanabi effects. |
| bevy-custom-assets | 201 | AssetLoader, load_builder, dependency tracking, reader seeking. |
| bevy-testing | 198 | Deterministic App/time stepping, fixed schedules, async draining, visual tests. |
| bevy-rendering | 197 | Built-in vs external/headless rendering, forward/deferred, render systems. |
| bevy-wasm-webgpu | 196 | WASM build pipeline, WebGL2 vs WebGPU, bundle trimming. |
| bevy-voxel-pipeline | 196 | block-mesh-rs integration, greedy quads, worker-side mesh generation. |
| bevy-voxel-data | 196 | Immutable block IDs, runtime palettes, KTX2 atlas baking, storage estimates. |

The remaining 15 indexed listings range from 107 to 194 installs.

## Why This Matters for Hermes Agents

Bevy moves fast, and most of its API surface changes between minor releases. An agent that writes Bevy code from stale training data produces broken ECS systems and outdated migration patterns. These skills pin Bevy 0.20 and give the agent a code-first reference per concept, so systems, queries, and shaders compile against the current API instead of a hallucinated one.

The collection is structured for agent consumption: a router skill that dispatches to the right sibling, a compiled-tested snippet per concept, and explicit migration skills for each recent version pair. For a builder wiring an agent into a Rust game pipeline, that means the agent can both write new Bevy code and upgrade an existing codebase without re-prompting the migration rules each session.

The suite also ships tooling rather than just prose: a lint script for SKILL.md frontmatter, a similarity-rs detector for near-duplicate Rust before commit, and focused tests for the bundled implementation scripts. That turns the skills from reference notes into a small quality gate.

## Usage

| You say | What happens |
|---|---|
| "Start a new Bevy 0.20 game" | Loads the `bevy` router, which pins the engine version and routes to the right sibling skills. |
| "Add a camera that orbits the player" | Uses `bevy-cameras` for Camera3d, free/pan controls, and third-person orbit with obstruction. |
| "Define a component with required components and observers" | Uses `bevy-ecs-components` plus `bevy-ecs-systems` for observers, hooks, and storage. |
| "Port my Unity project to Bevy" | Uses `bevy-porting`, which carries per-engine references for Unity, Unreal, Godot, and others. |
| "Migrate my crate from Bevy 0.19 to 0.20" | Uses `bevy-migration-0-19-to-0-20` for the high-impact renames and API changes. |
| "Record gameplay to an MP4" | Uses `bevy-capture` to record a camera with Mp4Openh264Encoder or an ffmpeg CLI encoder. |
| "Find copy-pasted Rust code before I commit" | Uses `similarity-rs` for cross-file duplicate detection with threshold and CI recipes. |

## Verification

Confirm the router skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/chrisgliddon/bevy-skills/main/skills/bevy/SKILL.md | head -12
```

After cloning, run the repo's frontmatter linter to confirm the skills are well-formed:

```bash
python3 scripts/lint-skills.py
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bevy | Pass | Pass | Pass |
| bevy-ui | Pass | Pass | Pass |
| bevy-cameras | Pass | Pass | Pass |
| bevy-ecs-systems | Pass | Pass | Pass |
| bevy-ecs-queries | Pass | Pass | Pass |
| bevy-cargo-features | Pass | Pass | Pass |
| bevy-ecs-components | Pass | Pass | Pass |
| bevy-core-concepts | Pass | Pass | Pass |
| bevy-pbr-materials | Pass | Pass | Pass |
| bevy-animation | Pass | Pass | Pass |
| bevy-vfx | Pass | Pass | Pass |
| bevy-custom-assets | Pass | Pass | Pass |
| bevy-testing | Pass | Pass | Pass |
| bevy-rendering | Pass | Pass | Pass |
| bevy-wasm-webgpu | Pass | Pass | Pass |
| bevy-voxel-pipeline | Pass | Pass | Pass |
| bevy-voxel-data | Pass | Pass | Pass |
| bevy-diagnostics-profiling | Pass | Pass | Pass |
| bevy-input-actions | Pass | Pass | Pass |
| bevy-capture | Pass | Pass | Pass |

The sample covers 20 of 32 indexed listings, and every sampled skill passes all three scanners (0 Warn, 0 Fail). The remaining 12 listings carry no skills.sh verdict yet, so treat them as unreviewed.

## Limitations

- Snapshot data, verified 2026-12-20: 6,212 combined installs across 32 indexed listings; 47 GitHub stars; MIT license; last pushed 2026-11-03. Counts drift over time.
- The skills pin Bevy 0.20; a future engine release will require the bevy-migration-* skills and version pins to be refreshed.
- Rust snippets are compile-checked against bevy 0.20 in a sibling tester crate, not in this repository itself.
- The skills are Bevy-specific; the similarity-rs listing is the only general-purpose Rust maintainability tool in the suite.
- Some skills reference third-party crates (bevy_hanabi, block-mesh-rs, bevy_spark) whose APIs can change independently of Bevy.

## Related

- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [Three.js Skills (Cesartevisual) - 3D Web Suite Setup](/hermes/skills/catalog/threejs-cesartevisual-setup)
- [Blender Agent Skills - 3D Production Workflows](/hermes/skills/catalog/blender-agent-skills-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load `skills/bevy/SKILL.md` first on any Bevy task; it routes to the right sibling skill and pins the version.
- Read the ECS triangle (components, queries, systems) before writing your first system.
- When migrating, read the latest migration skill first, then the older ones if you are further behind.
- Run `python3 scripts/lint-skills.py` after any skill edit; every snippet has a matching tester example that must compile.
- The collection grows from real Bevy friction, not anticipation; check the most relevant skill's gotchas section when a real-world issue bites.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
