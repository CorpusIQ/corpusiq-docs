---
title: "Unity Agent Plugin - Official Game Dev Skills Setup"
description: "unity-technologies/unity-agent-plugin: 2.3K combined installs. Unity's official plugin with 41 curated game dev, monetization and performance skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/unity-technologies-unity-agent-plugin-setup/"
robots: "index,follow"
last_updated: "2026-11-30"
tags: ["hermes skill", "agent skill", "skill setup", "game development", "unity engine", "gamedev"]
---

# Unity Agent Plugin - Setup Guide

**Source:** [unity-technologies/unity-agent-plugin](https://www.skills.sh/unity-technologies/unity-agent-plugin) via skills.sh - 2.3K combined installs across 41 indexed listings; first seen 2026-11-30 (Nov 30 evening sweep)

**GitHub:** [unity-technologies/unity-agent-plugin](https://github.com/unity-technologies/unity-agent-plugin), 692 stars, NOASSERTION license, branch main, last pushed 2026-11-26, not archived. One installable skill (using-unity) at skills/using-unity/SKILL.md; the rest ship as reference docs under skills/using-unity/references/.

**Category:** Game Development - Unity engine skills for coding agents across project setup, UI, rendering, physics, audio, monetization and multiplayer.

**Quality Tier:** 🟡 all twenty sampled skills pass Socket; one (unity-cli) fails Gen Agent Trust Hub and four warn on Snyk; license reports NOASSERTION.

Unity Technologies publishes this official plugin to give coding agents Unity's documented practices for everyday game development. The single installable skill, using-unity, indexes 41 curated skills spanning starting a project, managing packages, building UI with UI Toolkit, uGUI and IMGUI, 2D sprites and tilemaps, physics, audio, localization, URP rendering and post-processing, Shader Graph, multiplayer services, Vivox voice chat, in-app purchases and LevelPlay ads.

The agent reads only the skill the current request needs, so the plugin stays lightweight while covering the whole engine surface. Skills ship as reference documents, many with a SECURITY.md and, for scripted work, runnable C# or shell files under a scripts/ directory.

## Installation

The repo is a plugin marketplace rather than a copy-the-files distribution. It ships per-platform plugin manifests: `.claude-plugin/marketplace.json` for Claude Code, `.codex-plugin/plugin.json` for Codex, `.antigravity-plugin/plugin.json` for Antigravity, and `.agents/plugins/marketplace.json` for the agents marketplace. The README points install steps at the plugin marketplace flow and does not document a manual copy command.

The installable unit is one skill, `using-unity`, which indexes the rest; the agent reads only the skill the current request needs.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ui-ugui | 81 | Building classic Unity UI with uGUI canvases and scroll views |
| unity-cli | 80 | Running the Unity CLI for build, run, test and editor install |
| urp-postprocessing | 80 | Setting up URP post-processing effects |
| unity-package-management | 77 | Managing packages and dependencies through the Package Manager |
| ui-uitk | 76 | Building UI Toolkit interfaces (UI Builder, UXML, USS) |
| new-unity-project | 74 | Starting a project with sign-in, packages and identity |
| audio-setup-mixers | 73 | Setting up audio mixers and routing to mixer groups |
| initialize-ai-navigation | 73 | Setting up AI Navigation (NavMesh) in a scene |
| validate-urp-render-graph-renderer-feature | 73 | Validating URP Render Graph renderer features |
| optimize-text-mesh-pro | 71 | Optimizing TextMesh Pro usage and settings |
| optimize-audio | 71 | Optimizing audio imports and platform settings |
| shader-graph-create-custom-node | 71 | Creating custom Shader Graph nodes |
| generate-editor-search-query | 71 | Generating Unity editor search queries |
| optimize-web | 70 | Optimizing Web builds |
| manage-sprite-atlas | 70 | Managing sprite atlases and packing |
| sprite-editor | 69 | Editing sprites: slicing, pivots and atlases |
| setup-multiplayer-services | 69 | Setting up multiplayer services |
| migrate-birp-to-urp | 69 | Migrating the Built-in Render Pipeline to URP |
| implement-in-app-purchases | 69 | Implementing Unity IAP in-app purchases |
| levelplay-unity-integration | 69 | Integrating LevelPlay ad mediation |
| 2d-pixel-perfect | 68 | Configuring 2D pixel-perfect cameras |
| ui | 67 | General UI setup across UI Toolkit, uGUI and IMGUI |
| sprite-segment-3x3grid | 67 | Segmenting sprites into 3x3 grids |
| build-live-game | 67 | Building a live game with Unity Gaming Services |
| setup-vivox-voice-chat | 66 | Setting up Vivox voice and text chat |
| localization | 63 | Localizing a project with translation tables |
| ui-imgui | 63 | Building immediate-mode IMGUI interfaces |
| physics-3d-collision | 57 | Working with 3D physics collisions |
| asset-transformer-toolkit | 53 | Asset transformation toolkit |
| build-gtk | 45 | Building for GTK/Linux desktop |
| create-2d-physics | 43 | Creating 2D physics: colliders and rigidbodies |
| create-tile-palette-or-rule-tiles | 42 | Creating tile palettes and rule tiles |

The remaining 9 indexed listings range from 3 to 25 installs.

## Why This Matters for Hermes Agents

Unity's plugin is a reference for how to package a large domain as a single entry skill plus lazily-loaded reference docs. Instead of 41 top-level skills, it installs one using-unity skill that indexes the rest, so an agent carries only the guidance relevant to the current request. The coverage is broad but practical: the suite spans the full production surface from project bootstrap and package management through UI, rendering, physics, audio and localization to the revenue layer of in-app purchases and ad mediation. For a Hermes agent builder, the structure is the lesson: keep a thin dispatcher skill and keep the deep knowledge in per-topic reference files, each with its own SECURITY.md and, where a workflow needs it, runnable scripts. The plugin also demonstrates a multi-platform distribution pattern, shipping separate manifests for Claude Code, Codex, Antigravity and the generic agents marketplace from one repo.

## Usage

| You say | What happens |
|---|---|
| "Set up a tilemap level with rule tiles for my 2D game" | The agent routes to the tile palette and rule tile reference and walks the setup |
| "Help me implement in-app purchases" | The agent loads the Unity IAP reference and applies the purchase workflow |
| "Migrate my project from Built-in to URP" | The agent follows the migrate-birp-to-urp reference with its migration gates |
| "Add post-processing to my scene" | The agent applies the URP post-processing reference for effects and volumes |
| "Set up Vivox voice chat" | The agent loads the voice and text chat reference for channels and participants |
| "Optimize my WebGL build" | The agent applies the optimize-web reference for Web build size and load |

## Verification

Review the entry skill before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/unity-technologies/unity-agent-plugin/main/skills/using-unity/SKILL.md
```

The repo ships per-platform manifests (for example `.claude-plugin/plugin.json`) that carry the plugin metadata, license and skill pointer, and every reference skill has its own SECURITY.md. Scripted skills keep runnable C# or shell files under their scripts/ directory (sprite-editor, create-xr, optimize-web and manage-sprite-atlas among them).

## Security

skills.sh verdicts for sampled skills (verified 2026-11-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ui-ugui | Pass | Pass | Pass |
| unity-cli | Fail | Pass | Pass |
| urp-postprocessing | Pass | Pass | Pass |
| unity-package-management | Pass | Pass | Pass |
| ui-uitk | Pass | Pass | Pass |
| new-unity-project | Pass | Pass | Pass |
| audio-setup-mixers | Pass | Pass | Pass |
| initialize-ai-navigation | Pass | Pass | Warn |
| validate-urp-render-graph-renderer-feature | Pass | Pass | Pass |
| optimize-text-mesh-pro | Pass | Pass | Warn |
| optimize-audio | Pass | Pass | Pass |
| shader-graph-create-custom-node | Pass | Pass | Pass |
| generate-editor-search-query | Pass | Pass | Pass |
| optimize-web | Pass | Pass | Pass |
| manage-sprite-atlas | Pass | Pass | Pass |
| sprite-editor | Pass | Pass | Pass |
| setup-multiplayer-services | Pass | Pass | Warn |
| migrate-birp-to-urp | Pass | Pass | Pass |
| implement-in-app-purchases | Pass | Pass | Warn |
| levelplay-unity-integration | Pass | Pass | Pass |

The sample covers 20 of 41 listings: Socket passed all 20, Gen Agent Trust Hub passed 19 with unity-cli failing, and Snyk passed 16 with 4 warnings.

## Limitations

- Snapshot data, verified 2026-11-30: 2,295 combined installs across 41 indexed listings; 692 GitHub stars; NOASSERTION license; last pushed 2026-11-26. Counts drift over time.
- The install index outruns the single installable skill: only using-unity has a SKILL.md; the other 40 listings ship as reference docs under skills/using-unity/references/, and some indexed names are aliases or granular splits of those docs (the four tilemap-* listings map to create-tile-palette-or-rule-tiles reference files).
- A few listings have no directory of that name in the current tree (for example asset-transformer-toolkit); treat their install counts as skills.sh index entries rather than a one-to-one repo map.
- The license is NOASSERTION: GitHub does not recognize the repo's custom Unity Companion License (the plugin manifests declare LicenseRef-Unity-Companion-License). Review LICENSE.md before redistributing.
- Install counts are skills.sh metrics and may not reflect actual repository usage.
- Security verdicts are a point-in-time sample of 20 of 41 listings; re-check before production use.

## Related

- [Unity Skills - Game Development Automation Setup](/hermes/skills/catalog/unity-skills-setup)
- [Unity AI Skills - Official Unity 29-Skill Game Dev Suite Setup](/hermes/skills/catalog/unity-ai-skills-setup)
- [Layer Skills - AI Game Asset Creation Suite Setup](/hermes/skills/catalog/layerai-skills-setup)
- [Three.js Game Skills - 3D Game Development Suite Setup](/hermes/skills/catalog/threejs-game-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the single `using-unity` skill rather than picking individual reference docs; it indexes all 41 and lets the agent read only what the request needs.
- Ask for the outcome, not the skill name (for example "set up rule tiles for my 2D level"), and let the agent route to the right reference doc.
- Several skills ship runnable scripts (C# and shell) under their scripts/ directories; review them before running, especially the create-xr setup scripts.
- Reference skills each carry a SECURITY.md; skim it for anything touching editor automation, cloud services or build pipelines.
- Keep installs on the marketplace-manifest flow so reference-doc updates arrive without hand-copying files.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
