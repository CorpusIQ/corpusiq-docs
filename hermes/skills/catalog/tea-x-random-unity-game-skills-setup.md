---
title: "Unity Game Skills - Casual iOS Game Dev Suite Setup"
description: "tea-x-random/unity-game-skills: 0.8K combined installs across 27 listings; Claude Agent Skills for building casual iOS games in Unity 6."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tea-x-random-unity-game-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "unity", "game development", "ios games", "casual games"]
---

# Unity Game Skills - Setup Guide

**Source:** [tea-x-random/unity-game-skills](https://www.skills.sh/tea-x-random/unity-game-skills) via skills.sh - 0.8K combined installs across 27 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 8 stars, MIT license, main branch, last pushed 2026-07-10, one skill per folder under `skills/` each with SKILL.md, references and openai.yaml metadata, 150 files.
**Category:** Casual iOS game development in Unity 6: orchestration, MCP Editor control, generative assets, graphics, UI, monetization, QA and release
**Quality Tier:** 🟡 Yellow. 20 of 27 sampled skills, 3 scanners each: 59 Pass, 1 Warn, 0 Fail.

unity-game-skills is a "studio-in-a-box" for casual iOS games built in Unity 6: one entrypoint skill (`unity-game-director`) coordinates a dozen specialists so an agent can go from "build me a one-tap arcade game" to a real, playable, screenshot-verified slice without hand-picking skills. The skills drive a live Unity Editor through MCP for Unity, generate source assets, and enforce production gates for graphics, UI, gameplay, monetization, QA and App Store release.

The suite is host-neutral: GPT 5.6 or Codex and Claude Code consume the same `SKILL.md`, with OpenAI discovery metadata in each skill's `agents/openai.yaml`. The scope is casual and hyper-casual iOS games on Unity 6 (6000.x); iOS build, release and monetization specifics are iOS-first.

## Installation

The README carries no `npx skills add` command; the skills.sh listing command is `npx skills add tea-x-random/unity-game-skills`. The README installs via a git clone and a platform-aware installer:

```bash
git clone https://github.com/tea-x-random/unity-game-skills.git
cd unity-game-skills
python3 scripts/install_skills.py --platform openai --force
```

For Claude Code, use `--platform claude` (installs to `~/.claude/skills`). Symlink mode is the default so `git pull` updates both hosts without stale copies. To install only a few skills, pass `--skill unity-game-director --skill unity-mcp-bridge`, then run `python3 scripts/validate_repository.py` to verify. You do not need all 27; a key-free workflow needs only unity-game-director, unity-mcp-bridge, unity-gameplay-systems, unity-graphics and unity-ui-designer.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| unity-ui-designer | 39 | Design verified, screenshot-proven UI for casual iOS games: HUD, menus, overlays, safe area and touch targets. |
| unity-aaa-graphics | 36 | Upgrade flat, primitive scenes to intentional store-quality visuals with art-direction critique. |
| unity-graphics | 35 | Take a basic Unity scene to a premium look: URP, lighting, materials, post-processing and draw calls. |
| unity-art-direction | 35 | Establish and enforce one art-direction system: style, palette, budgets and acceptance gates. |
| unity-game-economy | 34 | Design and balance a game's economy and meta-progression: currencies, sources, sinks, pacing and IAP. |
| unity-scene-composition | 33 | Define and enforce Unity scene composition before asset generation or assembly. |
| unity-gameplay-systems | 33 | Build playable Unity gameplay systems: first slice, C# architecture, input, spawning, scoring and game feel. |
| unity-localization | 30 | Internationalize and localize Unity 6 games with com.unity.localization. |
| unity-asset-pipeline | 30 | Promote generated source art into approved, runtime-ready Unity packages through staged QA. |
| unity-monetization | 29 | Integrate ads and monetization into Unity 6 iOS games: AdMob, Unity Ads, mediation and ATT. |
| unity-debug-profiler | 29 | Debug and profile casual iOS games through the MCP bridge: errors, frame rate, draw calls, GC and memory. |
| unity-animation | 28 | Create gameplay-synced 2D sprite or 3D skeletal animation in Unity. |
| unity-project-setup | 27 | Establish a reproducible Unity 6 project foundation: git, serialization, asmdef, packages and CI/CD. |
| unity-pixel-art | 27 | Generate production-ready pixel-native 2D sprites, sheets and tilesets with PixelLab. |
| unity-mcp-bridge | 27 | Drive a live Unity Editor through CoplayDev MCP for Unity from an MCP client. |
| unity-game-layout | 27 | Lay out Unity boards and grids so logical cells, rendered tiles and input picking agree. |
| unity-game-director | 27 | Primary entrypoint for building casual iOS games in Unity; routes work across all phases. |
| unity-card-games | 27 | Build card games in Unity: battlers, TCG boards, deckbuilders and turn-based duels. |
| unity-asset-designer | 27 | Create reference artifacts that keep Unity game assets on-model before production generation. |

The remaining 8 indexed listings range from 22 to 26 installs.

## Why This Matters for Hermes Agents

Game development is easy to start and hard to finish, and the failure modes are measurable: a slice that never leaves design docs, art that looks like it came from four different games, or a build that fails at the App Store step. This suite packages the craft as staged gates, so a Hermes agent produces a playable, screenshot-verified slice instead of a stack of markdown.

The MCP bridge is the piece most agent stacks lack: the skills drive a live Unity Editor to create scenes, GameObjects, prefabs and scripts, run Play Mode tests, read the console and push headless iOS builds. That turns "the agent wrote some C#" into "the agent ran it in the Editor and read the result".

For builders who pay per generation, the asset pipeline enforces cheap-before-expensive: source art moves through brief, reference, source, technical, imported and approved stages before any runtime package is produced, which keeps generated assets coherent and cuts wasted generation.

## Usage

| You say | What happens |
|---|---|
| "Build me a one-tap arcade game" | Loads unity-game-director, which routes through gameplay, graphics, UI, audio, assets, debug and QA phases. |
| "My scene looks flat and primitive" | Loads unity-graphics or unity-aaa-graphics and applies URP, lighting and post-processing polish. |
| "Wire up AdMob with a test unit" | Loads unity-monetization and configures the SDK, ATT prompt and test units. |
| "Design the HUD and pause screen" | Loads unity-ui-designer and builds UI through the MCP bridge, never raw YAML. |
| "Why does this build fail in Play Mode?" | Loads unity-debug-profiler, reads the console and profiler, and re-runs to confirm the fix. |
| "Generate pixel art for my 2D runner" | Loads unity-pixel-art and produces palette-locked sheets with PixelLab. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/tea-x-random/unity-game-skills/main/skills/unity-game-director/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/tea-x-random/unity-game-skills/main/skills/unity-mcp-bridge/SKILL.md | head -8
```

After installing, run `python3 scripts/validate_repository.py`, then ask the chosen host "What Unity skills do you have?" to confirm discovery.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| unity-ui-designer | Pass | Pass | Warn |
| unity-aaa-graphics | Pass | Pass | Pass |
| unity-graphics | Pass | Pass | Pass |
| unity-art-direction | Pass | Pass | Pass |
| unity-game-economy | Pass | Pass | Pass |
| unity-scene-composition | Pass | Pass | Pass |
| unity-gameplay-systems | Pass | Pass | Pass |
| unity-localization | Pass | Pass | Pass |
| unity-asset-pipeline | Pass | Pass | Pass |
| unity-monetization | Pass | Pass | Pass |
| unity-debug-profiler | Pass | Pass | Pass |
| unity-animation | Pass | Pass | Pass |
| unity-project-setup | Pass | Pass | Pass |
| unity-pixel-art | Pass | Pass | Pass |
| unity-mcp-bridge | Pass | Pass | Pass |
| unity-game-layout | Pass | Pass | Pass |
| unity-game-director | Pass | Pass | Pass |
| unity-card-games | Pass | Pass | Pass |
| unity-asset-designer | Pass | Pass | Pass |
| unity-qa-release | Pass | Pass | Pass |

The sample covers 20 of 27 indexed listings, with 59 Pass, 1 Warn and 0 Fail across the three scanners; the single Warn cell is unity-ui-designer on Snyk. The other 7 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2027-01-02: 772 combined installs across 27 indexed listings; 8 GitHub stars; MIT; last pushed 2026-07-10. Counts drift over time.
- Only 20 of the 27 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The skills target casual and hyper-casual iOS games on Unity 6; iOS build, release and monetization specifics are iOS-first.
- The README installs via git clone and a platform installer rather than the skills CLI, and it instructs installing whole skill directories, never individual scripts.
- Several generation skills need vendor keys or accounts; the asset-key-free workflow covers only a subset of the suite.

## Related

- [Unity AI Skills - Official 29-Skill Game Dev Suite](/hermes/skills/catalog/unity-ai-skills-setup)
- [Unity Skills - Game Development Automation Setup](/hermes/skills/catalog/unity-skills-setup)
- [Unity Claude Skills - Game Development Setup](/hermes/skills/catalog/nice-wolf-studio-unity-claude-skills-setup)
- [Unity Agent Plugin - Official Game Dev Skills Setup](/hermes/skills/catalog/unity-technologies-unity-agent-plugin-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with unity-game-director and let it route to specialists; do not hand-pick skills for a whole build.
- Install whole skill directories, never individual scripts; several scripts import sibling modules and fail alone.
- Re-run the installer to refresh copied installations after a `git pull`.
- Pair generation skills with the asset-pipeline gates so art stays on-model before production.
- Use the key-free subset (director, mcp-bridge, gameplay-systems, graphics, ui-designer) until you need paid generation.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
