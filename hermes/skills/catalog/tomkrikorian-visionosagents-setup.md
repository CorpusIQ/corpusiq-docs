---
title: "visionOS Agents - visionOS Skill Suite Setup"
description: "tomkrikorian/visionosagents: 1.3K combined installs across 24 listings; AGENTS.MD and skills for vibe coding efficiently on visionOS."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tomkrikorian-visionosagents-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "visionos", "swift", "realitykit", "arkit"]
---

# visionOS Agents - Setup Guide

**Source:** [tomkrikorian/visionosagents](https://www.skills.sh/tomkrikorian/visionosagents) via skills.sh - 1.3K combined installs across 24 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 67 stars, MIT license, `main` branch, last pushed 2026-06-20, 22 skills under `skills/<name>/SKILL.md` with per-skill `agents/`, `references/` and `assets/` folders plus an `AGENTS/AGENTS.MD` (272 files).
**Category:** visionOS / spatial computing development
**Quality Tier:** 🟠 Orange. 20 of 24 sampled skills, 3 scanners each: 58 Pass, 0 Warn, 2 Fail.

visionOS Agents provides an AGENTS.MD and skill definitions for building Apple Vision Pro apps with Swift, SwiftUI, RealityKit, ARKit and visionOS-specific APIs. The repo targets Cursor and OpenAI Codex, but the skill layer is standard SKILL.md and reads fine in any capable agent. Skills route into focused provider and component guides with per-skill reference files.

The suite covers the full visionOS stack: ARKit session and provider setup, RealityKit components, systems and ECS patterns, spatial SwiftUI, Shader Graph editing, SharePlay, USD editing, immersive media, WidgetKit and coding-standards enforcement. Each skill ships a `references/` folder with component-by-component docs loaded on demand.

## Installation

The README installs skills individually by name from the GitHub URL:

```bash
npx skills add https://github.com/tomkrikorian/visionOSAgents --skill realitykit-visionos-developer
```

Replace the `--skill` value with the skill you want; the README lists a command per skill. The skills.sh short form is `npx skills add tomkrikorian/visionosagents --skill <name>`. To install without npx from a clone, run `./scripts/install-user-skills.sh`, and sync local edits back with `./scripts/pull-update-skills.sh`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| realitykit-visionos-developer | 179 | Route RealityKit work: entities, components, RealityView setup, asset loading and USDStage bridge. |
| arkit-visionos-developer | 155 | Router for ARKit: session setup, authorization, provider selection and RealityKit integration. |
| spatial-swiftui-developer | 150 | Build spatial SwiftUI scenes that integrate RealityKit content, windows, volumes and gestures. |
| coding-standards-enforcer | 130 | Enforce Swift 6.2 strict concurrency, actor isolation and @Observable models across app code. |
| shadergraph-editor | 120 | Author and troubleshoot Reality Composer Pro Shader Graph materials for RealityKit. |
| shareplay-developer | 108 | Build SharePlay GroupActivities: definitions, session lifecycle, messaging and spatial coordination. |
| spatial-app-architecture | 104 | Choose and refactor visionOS architecture across surfaces, scene boundaries and state ownership. |
| visionos-immersive-media-developer | 94 | Implement immersive and spatial video with AVKit and RealityKit VideoPlayerComponent. |
| usd-editor | 66 | Modify USD ASCII (.usda) files and run command-line USD workflows. |
| visionos-widgetkit-developer | 42 | Build WidgetKit widgets for Apple Vision Pro with mounting styles, textures and proximity layouts. |
| tkr-skill-writer | 24 | Create and structure skills with consistent formatting and reference organization. |
| realitykit-rendering-materials | 17 | Implement rendering, materials, lighting, cameras and post-processing on visionOS. |
| realitykit-ecs-systems | 16 | Design custom RealityKit components, systems and ECS queries. |
| realitykit-animation-physics | 14 | Implement animation, character controllers, physics bodies, joints and particles. |
| ralph-driven-development | 13 | No counterpart directory in the current tree. |
| realitykit-audio-spatial | 11 | Implement spatial audio, ambient audio, reverb and acoustic simulation on visionOS. |

The remaining 8 indexed listings range from 7 to 10 installs.

## Why This Matters for Hermes Agents

visionOS is a young platform with a sprawling API surface, and the official docs do not tell you which API to reach for or how the pieces compose. These skills encode that judgment: a router skill triages the request, then hands off to a focused provider or component guide with its own reference files.

The routing design is the part worth copying. realitykit-visionos-developer and arkit-visionos-developer act as entry points that decide whether work belongs to rendering, animation, audio, ECS, ARKit or SwiftUI, so an agent does not load every reference file at once.

For a Hermes agent doing Apple platform work, the coding-standards-enforcer and spatial-app-architecture skills are broadly useful even outside visionOS: strict Swift concurrency rules and a surface-selection playbook for spatial apps.

## Usage

| You say | What happens |
|---|---|
| "Set up ARKit world tracking for this app" | arkit-visionos-developer routes to the WorldTrackingProvider and session basics. |
| "Add a window and a volume to my spatial app" | spatial-swiftui-developer builds the scenes with RealityView and ImmersiveSpace. |
| "Enforce Swift 6 strict concurrency on this repo" | coding-standards-enforcer reviews and migrates code to actor isolation and @Observable. |
| "Make this .usda file load correctly" | usd-editor walks the prims, composition and command-line tools. |
| "Add spatial audio to this entity" | realitykit-audio-spatial sets up spatial audio and reverb components. |
| "Why does my scene's lighting look wrong?" | realitykit-rendering-materials tunes lights, tone mapping and shadow components. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/tomkrikorian/visionOSAgents/main/skills/realitykit-visionos-developer/SKILL.md | head -12
```

Each skill also carries an `agents/openai.yaml` for Codex compatibility and a `references/` folder; list the skill directory to confirm both before relying on it.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| realitykit-visionos-developer | Pass | Pass | Pass |
| arkit-visionos-developer | Pass | Pass | Pass |
| spatial-swiftui-developer | Pass | Pass | Pass |
| coding-standards-enforcer | Pass | Pass | Pass |
| shadergraph-editor | Pass | Pass | Pass |
| shareplay-developer | Pass | Pass | Pass |
| spatial-app-architecture | Pass | Pass | Pass |
| visionos-immersive-media-developer | Pass | Pass | Pass |
| usd-editor | Pass | Pass | Pass |
| visionos-widgetkit-developer | Pass | Pass | Pass |
| tkr-skill-writer | Pass | Pass | Pass |
| realitykit-rendering-materials | Pass | Pass | Pass |
| realitykit-ecs-systems | Pass | Pass | Pass |
| realitykit-animation-physics | Pass | Pass | Pass |
| ralph-driven-development | Fail | Pass | Fail |
| realitykit-audio-spatial | Pass | Pass | Pass |
| arkit-hand-tracking-provider | Pass | Pass | Pass |
| arkit-spatial-tracking-providers | Pass | Pass | Pass |
| arkit-rendering-context-providers | Pass | Pass | Pass |
| arkit-reference-tracking-providers | Pass | Pass | Pass |

The sample covers 20 of 24 indexed listings. All but one pass clean across the three scanners; ralph-driven-development carries a Fail on both the Gen Agent Trust Hub and Snyk. Every other sampled skill passes all three scanners with no Warns.

## Limitations

- Snapshot data, verified 2026-12-21: 1,306 combined installs across 24 indexed listings; 67 GitHub stars; MIT license; last pushed 2026-06-20. Counts drift over time.
- Two indexed listings (ralph-driven-development, ralph-driven-development-linear) have no counterpart directory in the current tree, and ralph-driven-development carries a Fail on two scanners.
- The README targets Cursor and OpenAI Codex; the skill layer is SKILL.md and reads in Hermes, but examples assume those harnesses.
- Skills are written against visionOS 27, so older toolchains may not match the APIs described.
- The install index outruns the tree: 24 listings versus 22 skill directories in the current tree.

## Related

- [dotnet-agent-kit - .NET 10 and C# 14 Agent Skills](/hermes/skills/catalog/dotnet-agent-kit-setup)
- [GSD Core - Spec-Driven Development Workflow Skills](/hermes/skills/catalog/gsd-core-setup)
- [KIVA Agent Skills - KIVACORE Platform Skill Library](/hermes/skills/catalog/kivacore-agent-skills-setup)
- [Solid Skills - SOLID and TDD Coding Standards](/hermes/skills/catalog/solid-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the router skills (realitykit-visionos-developer, arkit-visionos-developer) as entry points; they decide which specialist skill owns the task.
- Read the `references/` folder per skill instead of the whole SKILL.md; the docs are component-by-component and loaded on demand.
- Treat ralph-driven-development with extra care; it has no tree counterpart and a Fail on two scanners.
- Keep the branch in mind: the repo is on `main`, and every raw URL should keep that branch.
- Re-check the security pages before production use; verdicts are a point-in-time sample.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
