---
title: "Creator Generalist - 2D and 3D Skills Setup"
description: "codepawl/creator-generalist: 2.5K combined installs across 22 listings; agent skills for professional 2D and 3D content creation."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/codepawl-creator-generalist-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "2d", "3d", "game development", "video editing"]
---

# Creator Generalist - Setup Guide

**Source:** [codepawl/creator-generalist](https://www.skills.sh/codepawl/creator-generalist) via skills.sh - 2.5K combined installs across 22 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 451 stars, MIT license, `main` branch, last pushed 2026-12-22, skills under `plugins/<plugin>/skills/<name>/SKILL.md` across five plugins, 405 files.
**Category:** 2D and 3D content creation and game development (modeling, animation, editing, sound)
**Quality Tier:** 🟠 Orange. 20 of 22 sampled skills, 3 scanners each: 43 Pass, 12 Warn, 5 Fail.

codepawl/creator-generalist turns an agent into a 2D and 3D generalist and a small game studio. You do not call a skill by name; ask for the work and the matching skill loads, or start one with `/3dg`, `/2dg` or `/gameg`. Before building, the agent asks a few short questions about whatever the request leaves open, then shows a cheap preview so the result matches what was meant.

The suite ships as five plugins: 3d-generalist, 2d-generalist, game-generalist, watch-video and design-sound. Each generalist follows the same eight-step production spine: brief, reference, script and beats, prep and look gate, assets, build and animate, sound, then QA with a preview and a final.

## Installation

Install the full suite with the skills CLI:

```bash
npx skills add codepawl/creator-generalist
```

As a Claude Code plugin, run `/plugin marketplace add codepawl/creator-generalist` then `/plugin install` for each of the five plugins. From a shell, use `claude plugin marketplace add codepawl/creator-generalist` followed by `claude plugin install <plugin>@creator-generalist`. The README also supports letting the agent install everything: paste a prompt that tells it to read `INSTALL.md` and follow every step, and it checks Blender, FFmpeg, Node.js and Python first.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| animate-characters | 140 | Animate characters, creatures and props in 2D and 3D: the 12 principles, timing, keys and breakdowns, cycles and face swaps. |
| model-characters | 138 | Model 3D characters from a drawing, turnaround or idea in any style, from low-poly to stylized sculpt to realistic humans. |
| draw-and-paint-art | 129 | Draw and paint figures, characters, light and colour in any style with Krita, Blender Grease Pencil or code. |
| rig-characters | 128 | Rig characters and props for animation in 2D and 3D, with bone naming, Rigify, IK/FK and export to game engines. |
| paint-stylized-backgrounds | 127 | Make stylized background and environment art in any style: blockout, paint-over, atmosphere, parallax and foliage. |
| design-sound | 124 | Make, find, choose and mix SFX and music for a video, game or reel, mixed to platform loudness. |
| 3d-generalist | 124 | The 3D studio: source assets, build and rig characters, animate, light, shoot and pass QA gates across Blender, three.js and Crucible. |
| 2d-generalist | 123 | Editorial explainer motion graphics in the Vox, Johnny Harris and WSJ style with free tools. |
| edit-video | 122 | Edit video in Resolve, CapCut, Premiere, Kdenlive, Shotcut or FFmpeg: cuts, captions, transitions, grades and platform export. |
| sculpt-models | 121 | Sculpt characters, creatures, heads, rocks and worn props in Blender 5.x, by hand or with bpy. |
| watch-video | 118 | Watch a video or link as a viewer does and turn it into a checked recipe to remake, subtitle or fact-check. |
| use-3d-software | 116 | Exact steps in the 3D tool the job needs: Blender, three.js, Godot, Unity, Unreal and moving assets between them. |
| 2dg | 112 | Start the 2d-generalist skill from a slash command with an optional mode and subject. |
| 3dg | 108 | Start the 3d-generalist skill from a slash command with an optional mode and subject. |
| game-generalist | 102 | A playable-game studio: from a one-sentence promise to a greybox, a locked look, a built game and a playtest report. |
| gameg | 100 | Start the game-generalist skill from a slash command with an optional mode and idea. |

The remaining 6 indexed listings range from 64 to 99 installs.

## Why This Matters for Hermes Agents

Content and game work is deep: characters, rigging, animation, lighting, sound and editing each carry their own hard-won rules, and an agent asked for a full piece tends to underdeliver one of them. This suite packages each craft as a loadable skill and strings them with a production spine, so a Hermes agent gets a preview, style-frame choices and a QA gate before the final render instead of guessing at a finished product.

The three main skills call the craft and tool skills for each step, which maps cleanly onto how an agent should load dependencies: one generalist reads the brief and hands off to the specialists the job needs. The slash commands give a deterministic entry point, so a builder can route a specific mode without relying on the agent to pick it.

The preview-first loop is the durable pattern: nothing renders at full quality until a person approves, and scripted bots gate errors, win and lose paths and frame time, which keeps long GPU renders from running on unvalidated work.

## Usage

| You say | What happens |
|---|---|
| "Make a Vox-style explainer of this topic" | Loads 2d-generalist and produces a footage-led explainer with cards, maps and timelines. |
| "Build a cutaway 3D short of a water mill" | Loads 3d-generalist in cutaway mode and builds a scripted, animated 3D piece. |
| "Prototype a browser arcade game" | Loads game-generalist and returns a playable greybox before any art. |
| "Turn this photo into a Minecraft model" | Loads build-minecraft-model-from-image and exports a GLB with a viewer. |
| "Sculpt a stylized character head" | Loads sculpt-models and applies form hierarchy and retopo in Blender 5.x. |
| "Add sound to my video" | Loads design-sound and searches the library, fits music to the cut and mixes to loudness. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/codepawl/creator-generalist/main/plugins/3d-generalist/skills/3d-generalist/SKILL.md | head -12
```

After installing, run `/3dg`, `/2dg` or `/gameg` alone to see the modes, and confirm the five plugins appear in the agent's plugin list.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| animate-characters | Pass | Pass | Pass |
| model-characters | Pass | Pass | Warn |
| draw-and-paint-art | Pass | Pass | Pass |
| rig-characters | Pass | Pass | Fail |
| paint-stylized-backgrounds | Pass | Pass | Warn |
| design-sound | Pass | Pass | Fail |
| 3d-generalist | Pass | Pass | Fail |
| 2d-generalist | Pass | Pass | Warn |
| edit-video | Pass | Pass | Fail |
| sculpt-models | Pass | Pass | Pass |
| watch-video | Pass | Pass | Warn |
| use-3d-software | Pass | Pass | Warn |
| 2dg | Pass | Pass | Warn |
| 3dg | Pass | Pass | Pass |
| game-generalist | Pass | Pass | Warn |
| gameg | Pass | Pass | Pass |
| build-house-from-plan | Warn | Warn | Warn |
| paint-with-code | Pass | Pass | Warn |
| visualize-in-3d | Pass | Pass | Fail |
| build-minecraft-model-from-image | Pass | Pass | Warn |

The sample covers 20 of 22 indexed listings, with 43 Pass, 12 Warn and 5 Fail across the three scanners. The five Fail cells are all Snyk: rig-characters, design-sound, 3d-generalist, edit-video and visualize-in-3d, while build-house-from-plan is Warn across all three scanners. make-pixel-splats and render-3d-as-anything were not sampled.

## Limitations

- Snapshot data, verified 2026-12-24: 2,475 combined installs across 22 indexed listings; 451 GitHub stars; MIT; last pushed 2026-12-22. Counts drift over time.
- The install index lists 22 skills but only 20 carry a sampled security verdict above.
- Heavy work needs Blender, FFmpeg, Node.js and Python; the installer checks for them before running.
- Every SKILL.md stays under 100 lines by policy, with the detail pushed into `references/` files.

## Related

- [Simulink Agentic Toolkit - Model-Based Design Skills Setup](/hermes/skills/catalog/simulink-agentic-toolkit-setup)
- [DeepSeek Stack - Agent Skills Collection Setup](/hermes/skills/catalog/aicodeking-deepseek-stack-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Agent Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/digitalsamba-agent-video-toolkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for the work, not the skill name; the matching skill loads from your request.
- Use the slash commands for deterministic routing: `/3dg`, `/2dg` or `/gameg` with a mode and a subject.
- Pick a look at the style-frame step and approve the preview before any full-quality render.
- Read `INSTALL.md` once and let the agent run the tool checks before the first project.
- Each generalist plugin ships its own copy of the production spine, so a single plugin also works installed alone.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
