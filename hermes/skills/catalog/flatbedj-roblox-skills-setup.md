---
title: "Roblox Skills - Luau Game Development Agent Skills Setup"
description: "flatbedj/roblox-skills: 4.1K combined installs across 19 listings; Roblox and Luau skills for Studio workflows, networking, UI, monetization, and typing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/flatbedj-roblox-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "roblox", "luau", "game development"]
---

# Roblox Skills - Setup Guide

**Source:** [flatbedj/roblox-skills](https://www.skills.sh/flatbedj/roblox-skills) via skills.sh - 4.1K combined installs across 19 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 4 stars, no LICENSE file, `main` branch, last pushed 2026-11-03, 19 skills at the repo root `<name>/SKILL.md` with per-skill `references/` (80 files).
**Category:** Roblox / Luau game development
**Quality Tier:** 🟡 Yellow. 19 of 19 sampled skills, 3 scanners each: 53 Pass, 4 Warn, 0 Fail.

Roblox Skills is a 19-skill collection from flatbedj for Roblox and Luau development, aimed at Codex, Claude Code, and other skills-compatible agents. It covers Studio workflows, networking, persistence, UI, monetization, performance, typing, animations, Open Cloud, and game marketing artwork, with each skill a folder holding a `SKILL.md` plus reference files.

The collection is unusually practical: it ships a Studio-MCP skill for driving Roblox Studio through MCP tools, a Studio emulation skill for testing conditions a solo playtest cannot reach, and a full client-server boundary reference. The Luau-side skills split cleanly into core language, best practices, performance, and type-expert tracks.

## Installation

Install everything:

```bash
npx skills add flatbedj/roblox-skills
```

Or install a single skill:

```bash
npx skills add flatbedj/roblox-skills --skill roblox-core
```

Restart your agent after installation so it reloads the available skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| roblox-ui-hud | 264 | Responsive game UI/HUD in Luau, ScreenGui panels, progress bars, layout gotchas. |
| roblox-gui | 245 | GUI elements including HUDs, menus, world-space UI, TweenService animations. |
| roblox-animations | 242 | AnimationTrack playback and blending, markers, animation packs, NPC poses. |
| luau-performance | 228 | Profiling hotspots, allocation-aware structure, compiler/runtime optimization. |
| roblox-game-marketing-art | 225 | Game discovery icons, thumbnails, and ad images with visual preferences. |
| luau-best-practices | 224 | Modules, services, error handling, memory leaks, server-authoritative security. |
| roblox-studio-workflow | 219 | Disk plus Rojo plus selene plus Studio-MCP dev loop, sync cycle, multi-place universes. |
| roblox-core | 219 | Client/server split, script placement, reusable code, services, input, raycasts. |
| roblox-avatar-appearance | 212 | Avatar clothing, hair, and faces from the Marketplace catalog, validation, rendering. |
| roblox-networking | 211 | RemoteEvent/RemoteFunction flows, validation, network ownership, anti-exploit. |
| roblox-data | 209 | DataStoreService, MemoryStoreService, save/load flows, versioning, quotas. |
| luau-type-expert | 208 | Type annotations, luau-lsp errors, strict mode, generics, .d.luau definitions. |
| roblox-studio-emulation | 207 | Mobile/tablet emulation and simulated multiplayer via real remotes from the Server VM. |
| roblox-api | 204 | Engine API lookup: classes, services, datatypes, enums, parameter and return usage. |
| roblox-studio-mcp | 200 | Driving Roblox Studio through the robloxstudio MCP tools, capability menu, gotchas. |
| luau-core | 200 | Idiomatic pure Luau: syntax, functions, tables, control flow, metatables, library. |

The remaining 3 indexed listings range from 188 to 197 installs.

## Why This Matters for Hermes Agents

Roblox development has a genuinely awkward shape for an agent: three script types, a client-server boundary, strict Luau typing, and a Studio editor that is hard to automate. The skills split that into a Studio workflow track, a networking and data track, and a Luau language track, so an agent can reason about each layer against a reference instead of improvising.

The Studio-MCP and Studio-emulation skills are the standout pieces. One gives an agent a menu of MCP tools for reading the datamodel, editing scripts, running Luau, and capturing screenshots; the other drives Studio's Test menu via AppleScript and fires real remotes to simulate multiplayer. For a builder, that is the difference between an agent that claims it cannot test a multiplayer feature and one that runs the test.

The references are grounded in real friction: the sync cycle, the 200-local ceiling, stale-code syncs, and duplicate-instance drift are all documented, which means the agent avoids the hours-long gotchas rather than rediscovering them.

## Usage

| You say | What happens |
|---|---|
| "Set up a new Roblox project with Rojo and Studio" | Uses `roblox-studio-workflow` for the disk plus Rojo plus selene dev loop and the Studio-MCP sync cycle. |
| "Build a responsive HUD that works on phone and desktop" | Uses `roblox-ui-hud` for ScreenGui panels, UIScale vs position, and layout gotchas. |
| "Make a multiplayer feature where the server is authoritative" | Uses `roblox-networking` for RemoteEvent flows, validation, and network ownership. |
| "Persist player data safely" | Uses `roblox-data` for DataStoreService, save/load flows, versioning, and retries. |
| "Fix a Luau type error in strict mode" | Uses `luau-type-expert` for luau-lsp errors, generics, and type narrowing. |
| "Test a two-player trading feature by myself" | Uses `roblox-studio-emulation` to simulate multiplayer by firing remotes from the Server VM. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/flatbedj/roblox-skills/main/roblox-core/SKILL.md | head -12
```

All 19 skills live at the repo root (no `skills/` subdirectory), so each installs as `<name>/SKILL.md`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| roblox-ui-hud | Pass | Pass | Pass |
| roblox-gui | Pass | Pass | Pass |
| roblox-animations | Pass | Pass | Pass |
| luau-performance | Pass | Pass | Pass |
| roblox-game-marketing-art | Pass | Pass | Warn |
| luau-best-practices | Pass | Pass | Pass |
| roblox-studio-workflow | Pass | Pass | Pass |
| roblox-core | Pass | Pass | Pass |
| roblox-avatar-appearance | Pass | Pass | Warn |
| roblox-networking | Pass | Pass | Pass |
| roblox-data | Pass | Pass | Pass |
| luau-type-expert | Pass | Pass | Pass |
| roblox-studio-emulation | Pass | Pass | Pass |
| roblox-api | Pass | Pass | Pass |
| roblox-studio-mcp | Pass | Pass | Warn |
| luau-core | Pass | Pass | Pass |
| roblox-textchat-channels | Pass | Pass | Pass |
| roblox-monetization | Pass | Pass | Pass |
| roblox-cloud | Pass | Pass | Warn |

The sample covers all 19 indexed listings. Every skill passes the Gen Agent Trust Hub and Socket, and 4 skills carry a Snyk Warn (roblox-game-marketing-art, roblox-avatar-appearance, roblox-studio-mcp, roblox-cloud); there are no Fail verdicts.

## Limitations

- Snapshot data, verified 2026-12-20: 4,096 combined installs across 19 indexed listings; 4 GitHub stars; no LICENSE file; last pushed 2026-11-03. Counts drift over time.
- The repository ships no LICENSE file, so treat the skills as source-available rather than under a stated open-source license.
- The Studio-MCP and Studio-emulation skills assume a working Roblox Studio install and, for MCP, the robloxstudio MCP server is connected.
- The market-art skill routes image generation through Codex or Gemini in Chrome and depends on external image tools being available.
- The README install commands target npx skills; the per-agent skill directory conventions are not documented in the README.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [Roblox Skills - Game Systems for Agents Setup](/hermes/skills/catalog/roblox-skills-setup)
- [Token Optimizer - Token-Cost Auditing Skills Setup](/hermes/skills/catalog/alexgreensh-token-optimizer-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load `roblox-studio-workflow` at the start of any Roblox coding or testing task; it carries the sync cycle and the engine gotchas that waste hours.
- Decide the client/server split first, then let `roblox-core` and `roblox-networking` guide the boundary.
- Use `roblox-studio-emulation` instead of telling the user you cannot test multiplayer yourself.
- Read the per-skill `references/` for deep detail; the SKILL.md is the trigger, not the full reference.
- For API questions, prefer `roblox-api` when the problem is referential and the workflow skills when it is architectural.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
