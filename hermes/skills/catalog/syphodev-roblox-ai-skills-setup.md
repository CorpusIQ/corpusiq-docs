---
title: "Roblox AI Skills - 18 Game Development Skills Setup"
description: "Setup guide for syphodev-yt/roblox-ai-skills: 6.0K combined installs across 18 listings; Luau, UI, maps, 3D models, VFX and cutscenes for Roblox."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/syphodev-roblox-ai-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "roblox", "game development", "luau"]
---

# Roblox AI Skills - 18 Game Development Skills Setup

**Source:** [syphodev-yt/roblox-ai-skills](https://www.skills.sh/syphodev-yt/roblox-ai-skills) via skills.sh - 6.0K combined installs across 18 indexed listings; first seen December 2026 (Dec 14, 2026 morning sweep)

**GitHub:** 348 stars, NOASSERTION license, `main` branch, last pushed 2026-12-10. Eighteen skills live under `skills/<name>/SKILL.md`, each with references, scripts and a `LOCAL.template.md`, plus seven helper agents in `agents/`.

**Category:** Roblox game development (Luau, UI, maps, 3D, VFX, SFX)

**Quality Tier:** 🟠 Orange. 18 of 18 sampled skills, 3 scanners each: 30 Pass, 20 Warn, 4 Fail.

SyphoDev-yt/roblox-ai-skills is a free suite of 18 agent skills plus seven helper agents that take a Roblox game from idea to launch, from SyphoDev on YouTube. Skills span Luau code, UI, maps, 3D models, VFX, SFX, animation, cutscenes, game ideas and analytics, and work with Claude Code, Codex, Cursor and Gemini CLI.

create-roblox-game is the front door that drives the build skills stage by stage, while roblox-build-orchestrator hands the asset stages to subagents that run in parallel. The skills went free when the channel hit 1,000 subscribers, and skills.sh records the license as NOASSERTION while the repo's own LICENSE.txt describes it as free to use including in commercial games.

## Installation

Install all 18 skills with one command (needs Node.js):

```bash
npx skills add SyphoDev-yt/roblox-ai-skills -g --skill "*" --agent claude-code -y
```

Drop `--agent claude-code` to choose other agents (Codex, Cursor, Gemini CLI and more).

Or a single skill:

```bash
npx skills add SyphoDev-yt/roblox-ai-skills --skill roblox-code
```

The installer also adds the seven helper agents that roblox-build-orchestrator runs in parallel. Download the repo, unzip it anywhere, then run `bash install.sh` (macOS/Linux) or `install.ps1` (Windows).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| roblox-animation | 464 | Author R15/R6 character animations headlessly in Blender from a pose spec. |
| roblox-vfx | 453 | Build pro Roblox VFX (anime moves, slashes, impacts) and export Studio kits. |
| roblox-sfx | 452 | Source, verify and wire Creator Store sound effects by asset id. |
| roblox-texture-gen | 446 | Texture and reskin meshes with the official Roblox Studio MCP. |
| roblox-skills-setup | 431 | Check installed tooling and write each skill's personal LOCAL.md. |
| roblox-ui | 420 | Build HUDs, shops, inventories and settings from a JSON spec. |
| roblox-code | 406 | Write server-authoritative Luau proven by no-Studio gates before shipping. |
| roblox-build-orchestrator | 403 | Run the full build pipeline as a timed, logged run with subagents. |
| game-feasibility | 268 | Brutally honest 100-point feasibility audit of a Roblox game idea. |
| create-roblox-game | 262 | Front-door skill taking a genre to a built, published game in six stages. |
| roblox-cutscene | 256 | Storyboarded, film-style in-engine cutscenes with anime impact. |
| roblox-map | 254 | Build and prove maps, levels and arenas headlessly from a JSON spec. |
| roblox-market-research | 252 | Live market research with real numbers from Roblox's own APIs. |
| obsidian-brain | 251 | Persistent memory between sessions via an Obsidian vault. |
| roblox-3d-model | 249 | Generate game-ready 3D models in headless Blender from text prompts. |
| roblox-game-ideas | 248 | Scan live Roblox charts for game ideas that are likely to perform. |
| roblox-game-health | 248 | Check a live game's analytics, funnel, economy and retention together. |
| roblox-liveops | 244 | Wire funnels, pacing, tutorials and a shop gate for a measured launch. |

No indexed listings fall below the threshold; all 18 appear above.

## Why This Matters for Hermes Agents

Roblox development usually means hand-authoring Luau, UI, maps, models, VFX and sound in Studio, one asset at a time. These skills let an agent generate and prove each of those assets headlessly, so a Hermes agent can take a game from idea to a published place rather than handing back a code snippet.

The suite is organized by stage of the build, not by tool. Asked to "make me a tycoon game", the agent reaches for create-roblox-game; asked "is this a good idea", for game-feasibility; asked "check my stats", for roblox-game-health. That name-level mapping means the agent picks the right skill without re-reading a manual.

For operators, the proof gates matter too: roblox-code runs build, tests, type checks and lint with no Studio open, and roblox-map proves reachability from the game's real movement numbers before anything ships. The obsidian-brain skill also gives an agent memory that survives between sessions.

## Usage

| You say | What happens |
|---|---|
| "Make me a tycoon game" | create-roblox-game runs research, code, art, animation, sound, playtest and publish end to end. |
| "Is this a good game idea?" | game-feasibility audits it out of 100 with fatal flaws and the changes that would raise the score. |
| "Build a shop screen for my game" | roblox-ui emits a PNG mockup, a Rojo model and a Luau builder from one spec. |
| "Animate a punch for my character" | roblox-animation authors the animation headlessly in Blender from a pose spec. |
| "Check my game's stats" | roblox-game-health pulls retention, session length and payers against benchmarks. |
| "Remember this for next session" | obsidian-brain writes it to the vault and loads it at the next session start. |
| "Get my game ready to go public" | roblox-liveops wires funnels, a pacing simulator, tutorials and a shop gate. |

## Verification

Confirm the skills landed, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/SyphoDev-yt/roblox-ai-skills/main/skills/roblox-code/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| roblox-animation | Pass | Warn | Fail |
| roblox-vfx | Pass | Warn | Warn |
| roblox-sfx | Pass | Warn | Warn |
| roblox-texture-gen | Pass | Pass | Pass |
| roblox-skills-setup | Pass | Pass | Warn |
| roblox-ui | Pass | Pass | Warn |
| roblox-code | Pass | Pass | Warn |
| roblox-build-orchestrator | Pass | Pass | Warn |
| game-feasibility | Pass | Pass | Warn |
| create-roblox-game | Pass | Pass | Warn |
| roblox-cutscene | Pass | Pass | Warn |
| roblox-map | Warn | Warn | Warn |
| roblox-market-research | Pass | Pass | Warn |
| obsidian-brain | Pass | Pass | Fail |
| roblox-3d-model | Pass | Warn | Warn |
| roblox-game-ideas | Fail | Pass | Warn |
| roblox-game-health | Pass | Pass | Fail |
| roblox-liveops | Pass | Pass | Warn |

The sample covers 18 of 18 indexed listings.

## Limitations

- Snapshot data, verified Dec 14, 2026: 6,007 combined installs across 18 indexed listings; 348 GitHub stars; NOASSERTION; last pushed 2026-12-10. Counts drift over time.
- skills.sh records the license as NOASSERTION even though the README and LICENSE.txt describe the skills as free to use including in commercial Roblox games; read LICENSE.txt before commercial use.
- The verdict sample covers all 18 indexed listings, so there is no coverage gap; Fail cells sit on roblox-animation (Snyk), obsidian-brain (Snyk), roblox-game-ideas (Gen Agent Trust Hub) and roblox-game-health (Snyk).
- roblox-map carries Warnings on all three scanners, and roblox-animation, roblox-vfx, roblox-sfx and roblox-3d-model carry Socket Warnings.
- Some skills need extra tools: Rojo, Wally, Lune, Selene and StyLua for code, Blender 4.x for 3D models and animation, and a Roblox Open Cloud API key for permanent uploads and game-health analytics.
- The Kaggle-based 3D mesh route is disabled since 2026-10-19; the README warns it breaches Kaggle's terms, and models are now built in Blender or via a Hugging Face Space instead.

## Related

- [Roblox Skills - Game Systems for Agents Setup](/hermes/skills/catalog/roblox-skills-setup)
- [Roblox Agent Skills - Production Roblox Skill Suite](/hermes/skills/catalog/roblox-agent-skills-setup)
- [Nonlooped Roblox Suite - Production Luau Skills Setup](/hermes/skills/catalog/nonlooped-roblox-suite-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run roblox-skills-setup first; it detects installed tools and writes each skill's personal LOCAL.md with your folders and tool paths.
- Drop `--agent claude-code` from the npx command to pick Codex, Cursor or Gemini CLI.
- Keep API keys in environment variables; nothing in the repository asks you to paste a key into a file or chat.
- Read `skills/roblox-3d-model/references/licences.md` before generating models, since some AI model licences exclude regions or uses.
- Leave each skill's LOCAL.md out of anything you share; it holds your personal folder and tool paths.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*