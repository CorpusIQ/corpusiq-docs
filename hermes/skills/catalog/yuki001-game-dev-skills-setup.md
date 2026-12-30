---
title: "Yuki001 Game Dev Skills - Agent Game Development Setup"
description: "yuki001/game-dev-skills: 1.0K combined installs across 18 listings; game design, balance, shader and asset generation skills for game development."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/yuki001-game-dev-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "game development", "game design", "shaders", "image generation"]
---

# Yuki001 Game Dev Skills - Setup Guide

**Source:** [yuki001/game-dev-skills](https://www.skills.sh/yuki001/game-dev-skills) via skills.sh - 1.0K combined installs across 18 indexed listings; first seen Dec 30, 2026 (morning sweep)
**GitHub:** 165 stars, no LICENSE file, `main` branch, last pushed 2026-12-16, one skill per folder under `skills/<name>/SKILL.md` plus the GAT design workflow under `gat/`, `gat-lite/` and `gat/.claude/`, 270 files.
**Category:** Game development (architecture, design review, balance analysis, shaders, image and video generation, ImageMagick and 3D modeling)
**Quality Tier:** 🟠 Orange. 18 of 18 sampled skills, 3 scanners each: 33 Pass, 7 Warn, 2 Fail.

yuki001/game-dev-skills is a personal agent skill repository focused on game development. It pairs the planning side of game work (architecture, design review, numerical balance) with asset tooling (shaders, image and video generation, ImageMagick processing and procedural 3D models), so a single install covers both the "what to build" and the "how to produce the assets" halves of a game project.

The twelve skills in the `skills/` folder carry their own SKILL.md, reference material and scripts. Five indexed listings belong to the GAT (Game Agents Toolkit) design workflow under `gat/` and `gat-lite/`, which ships a milestone-driven pre-production flow. One listing, oop-ddd-ai-coding-constraints, has no counterpart in the current tree and is not described in the README.

## Installation

The README carries no `npx skills add` line, so use the skills.sh listing command to pull every skill, or one skill by name:

```bash
npx skills add yuki001/game-dev-skills
npx skills add yuki001/game-dev-skills --skill game-architect
```

The skills are plain folders of SKILL.md files with references and scripts, so they can also be copied directly from the repository into the agent's skills directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| game-balance-analysis | 189 | First-pass balance values, tuning existing systems, and evaluating balance proposals with executable models, simulators and parameter sweeps. |
| game-architect | 133 | Game architecture reference for requirement analysis, system design, multiplayer, performance and project structure. |
| game-design-review | 122 | Evidence-driven review of concepts, mechanics, balance, levels, interface, narrative and production decisions. |
| animation-shader | 87 | Toon and cel shader reference with presets and feature mappings for lilToon, Poiyomi, UTS2, RToon, SToon and ToonShadingCollection. |
| game-image-generation-rules | 70 | Backend-agnostic loop for planning, generating, inspecting and packaging game image assets, sprite sheets and transparent cutouts. |
| 3d-model-generator-by-threejs | 68 | Procedural 3D models from natural-language requests via a Three.js pipeline, exported as GLB, glTF, OBJ or STL. |
| imagemagick-cli | 53 | ImageMagick 7 command-line processing for inspecting, converting, compositing, drawing and batch image workflows. |
| slice-video-frames | 52 | Extracts ordered still frames from video with FFmpeg by FPS, count, timestamps or every frame, with optional chroma-key cleanup. |
| gpt-image | 48 | GPT Image 2 text-to-image, editing and chroma-key background removal through bundled scripts. |
| openrouter-image-generate | 46 | Image generation through OpenRouter's Image API with a bundled Python script for explicit options. |
| lucida-remove-background | 46 | Local background removal with Lucida's bgr CLI, preserving soft alpha in glass, smoke and VFX. |
| openrouter-video-generate | 45 | Generates, polls, resumes and downloads videos through OpenRouter's asynchronous Video API. |
| oop-ddd-ai-coding-constraints | 6 | No counterpart in the current tree and not described in the README; review before relying on it. |
| gat-brainstorm | 3 | Develops a game concept through a one-question-at-a-time design interview into overview, systems index and art direction documents. |
| gat-workflow-start | 2 | Inspects GAT pre-production state and reports the earliest actionable next step. |
| gat-story | 2 | Develops or refines a game's premise, world, characters, quests and dialogue through a one-question-at-a-time interview. |
| gat-milestone | 2 | Plans ordered GAT milestone handoff slices and per-milestone brief skeletons before technical design. |
| gat-design | 2 | Designs one system or all remaining systems in a GAT milestone, producing milestone-scoped GDD and art documents. |

No indexed listings fall below the threshold; all 18 appear above.

## Why This Matters for Hermes Agents

Game development is a domain where agents help most and err most: they invent balance numbers, skip requirement analysis and hand over assets nobody reviewed. This suite splits the craft into small task-scoped skills, so an agent pulls a design review, a balance analysis or a shader reference only when the job calls for it.

The design and balance skills close the loop with executable checks rather than opinions. game-balance-analysis builds simulators and parameter sweeps, and game-design-review returns evidence-based findings with the smallest useful prototype to test, which matters when a design decision has to be defended.

The asset skills route through concrete backends (GPT Image, OpenRouter, ImageMagick, Lucida, Three.js) with bundled scripts, so outputs are reproducible instead of ad hoc. The suite is positioned as a domain knowledge plugin that sits alongside workflow tools like OpenSpec or SpecKit rather than replacing them, which fits how a Hermes agent already plans and executes work.

## Usage

| You say | What happens |
|---|---|
| "Balance my roguelike's combat numbers" | Loads game-balance-analysis and designs or tunes values with a simulator and parameter sweep. |
| "Review my game design before I commit" | Loads game-design-review and returns evidence-based findings with the smallest useful prototype to test. |
| "Generate a sprite sheet for my character" | Loads game-image-generation-rules and produces inspected, packaged sprites with transparent cutouts. |
| "Make a 3D prop from a description" | Loads 3d-model-generator-by-threejs and exports a validated GLB, glTF, OBJ or STL model. |
| "Turn my MP4 into animation frames" | Loads slice-video-frames and extracts ordered PNG frames by FPS or exact count. |
| "Convert and composite a batch of images" | Loads imagemagick-cli and runs reproducible ImageMagick 7 commands. |

## Verification

Confirm skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/yuki001/game-dev-skills/main/skills/game-balance-analysis/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/yuki001/game-dev-skills/main/skills/game-architect/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| game-balance-analysis | not parsed | not parsed | not parsed |
| game-architect | not parsed | not parsed | not parsed |
| game-design-review | not parsed | not parsed | not parsed |
| animation-shader | not parsed | not parsed | not parsed |
| game-image-generation-rules | Pass | Pass | Pass |
| 3d-model-generator-by-threejs | Pass | Warn | Warn |
| imagemagick-cli | Pass | Pass | Pass |
| slice-video-frames | Pass | Pass | Pass |
| gpt-image | Pass | Pass | Warn |
| openrouter-image-generate | Pass | Pass | Warn |
| lucida-remove-background | Fail | Pass | Fail |
| openrouter-video-generate | Pass | Pass | Warn |
| oop-ddd-ai-coding-constraints | Pass | Pass | Pass |
| gat-brainstorm | Pass | Pass | Warn |
| gat-workflow-start | Pass | Pass | Pass |
| gat-story | Pass | Pass | Warn |
| gat-milestone | Pass | Pass | Pass |
| gat-design | Pass | Pass | Pass |

All 18 indexed listings were sampled, returning 33 Pass, 7 Warn and 2 Fail across the three scanners. The two Fail cells both sit on lucida-remove-background (Gen Agent Trust Hub and Snyk). Four skills (game-balance-analysis, game-architect, game-design-review and animation-shader) carry "not parsed" on all three scanners, so check their skills.sh pages separately before relying on them.

## Limitations

- Snapshot data, verified 2026-12-30: 976 combined installs across 18 indexed listings; 165 GitHub stars; no LICENSE file; last pushed 2026-12-16. Counts drift over time.
- Four listings (game-balance-analysis, game-architect, game-design-review, animation-shader) returned "not parsed" security verdicts on skills.sh, so they are unreviewed here.
- oop-ddd-ai-coding-constraints carries an install count but has no counterpart in the current tree and is not described in the README.
- The repository ships no LICENSE file, so treat the code as source-available pending the owner's licensing terms.
- The README documents the twelve `skills/` folders plus the GAT workflow, while skills.sh indexes eighteen listings, so the exact catalog size differs by source.

## Related

- [Game Dev Agentic Skills - Godot and Bevy Suite](/hermes/skills/catalog/game-dev-agentic-skills-setup)
- [Unity Skills - Game Development Automation Setup](/hermes/skills/catalog/unity-skills-setup)
- [Godot Skills - Godot 4.x Game Development Setup](/hermes/skills/catalog/vl4dt-godot-skills-setup)
- [Drawcall Skills - Three.js Game Development Setup](/hermes/skills/catalog/drawcall-ai-game-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills a job needs with `--skill <name>`; a short skill list loads faster and routes more reliably.
- Ask for the outcome (balanced numbers, a reviewed design, an exported model) rather than the skill name, and let the agent pick from descriptions.
- Pair game-balance-analysis with game-design-review when tuning: one produces the numbers, the other stress-tests the design behind them.
- Read the GAT workflow README under `gat-lite/README.md` before starting a new game project, since it defines the milestone-driven pre-production flow.
- Treat oop-ddd-ai-coding-constraints as unverified until you confirm what it does, since it is absent from the tree and README.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
