---
title: "OpenGame Skills - Browser Game Dev Suite Setup"
description: "opengamehq/opengame: 4.7K combined installs across 43 listings; the OpenGame CLI, SDK and agent skills for building and shipping browser games."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/opengamehq-opengame-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "game development", "browser games", "three.js", "trailer"]
---

# OpenGame Skills - Setup Guide

**Source:** [opengamehq/opengame](https://www.skills.sh/opengamehq/opengame) via skills.sh - 4.7K combined installs across 43 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 3 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-22, 43 built skills in `skills/` with source in `packages/skills/skills/` (2,012 files).
**Category:** Game development / browser game agent skills
**Quality Tier:** 🟠 Orange. 20 of 43 sampled skills, 3 scanners each: 51 Pass, 8 Warn, 1 Fail.

OpenGame is the developer toolchain for [OpenGame](https://opengame.io), where people publish browser games and strangers play them. The repository holds the CLI, the SDK, the agent skills, engine starter templates and the OpenAPI contract for the public API. The skills teach a coding agent to build a browser game and ship it to the platform.

The 43 indexed skills read as a complete game production pipeline. Craft skills cover performance, lighting, look, maps, characters, enemies, world physics, game feel, audio and assets; front-end, loading and accessibility handle the shell; a trailer family (plan, make, review and improve, montage) produces the launch video; and verification plus quality-bar encode the bar OpenGame judges a game against. The all-in-one skill bundles the whole route from idea to a AAA-feeling release.

## Installation

The CLI checks a game and uploads it, and the SDK is what a game calls at runtime. The skills install with:

```bash
npx skills add opengamehq/opengame
```

The CLI and SDK install separately:

```bash
npm i -g @opengamehq/cli
npm i @opengamehq/sdk
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| opengame-performance | 317 | Keeps a browser game smooth on an ordinary laptop and a shared GPU, with three.js and WebGPU specifics. |
| opengame-all-in-one | 123 | Every OpenGame skill in one install, in the order to use them, for taking a game from idea to a AAA-feeling release. |
| opengame-verification | 120 | Proves a browser game works by using it as players and the owner do, with gates that fail closed. |
| opengame-quality-bar | 120 | The bar OpenGame judges a game against, and how to judge your own game without fooling yourself. |
| opengame-trailer-review-and-improve | 119 | Reviews and improves any cut of a game trailer, turning every note into a check. |
| opengame-game-feel | 119 | Makes a browser game feel responsive and weighty: hit feedback, camera, killcams, recoil and shake. |
| opengame-trailer-plan | 118 | Plans a game trailer before anything is shot: archetype, music, story and a frame-exact shot list. |
| opengame-look | 118 | Makes a three.js browser game's image hold up: tone curve, sky, fog, lens, grade and materials. |
| opengame-trailer-make | 117 | Builds a game trailer from its plan in any engine: capture, edit, grade, mix, render and QA. |
| opengame-maps | 117 | Designs and proves a 3D browser game's maps, with scale, lanes, sightlines and spawn coverage as numbers. |
| opengame-lighting | 117 | Lights a three.js browser game so it reads as a place: exposure, shadow key, light pool and indirect light. |
| opengame-world-physics | 116 | Makes a 3D browser game's world physically coherent: collision, step heights, ragdolls and ray budgets. |
| opengame-front-end | 116 | Builds a browser game's title, menus, first run, loading, settings, results and HUD. |
| opengame-characters | 116 | Brings generated or imported 3D characters into a browser game so they hold up in play. |
| opengame-audio | 116 | Makes a browser game sound finished: audio QA, mix gates, voices and buses. |
| opengame-assets | 116 | Generates, sources and imports a browser game's models, textures, sounds and menu films. |

The remaining 27 indexed listings range from 30 to 115 installs.

## Why This Matters for Hermes Agents

Browser game polish is hard to encode in a prompt, because the failures are measured, not described: a frame-time tail on the 99th percentile, a shadow key that crawls, a collision volume that does not match the picture. These skills turn each of those into a named procedure with pass and fail statements, so an agent can run the check instead of guessing.

The suite is also a workflow route. The all-in-one skill and the trailer plan-to-make-to-review chain encode the order of operations, which matters when a single build spans many passes. An agent that loads the right craft skill per step inherits that ordering instead of improvising it.

The verification and quality-bar skills are the part worth copying into other domains. They anchor judgement to planted defects, blind critics and honest counters, so a game is not called finished because tests pass while it is broken.

## Usage

| You say | What happens |
|---|---|
| "Make this game feel less floaty" | Loads opengame-game-feel and works through hit feedback, one game clock, camera and recoil checks. |
| "Plan a launch trailer for my game" | Loads opengame-trailer-plan and produces archetype, music measurements and a frame-exact shot list. |
| "The game stutters on a laptop" | Loads opengame-performance and measures frame-time tails and draw calls on the real route. |
| "Is my game good enough to ship?" | Loads opengame-quality-bar and judges the game against OpenGame's bar without fooling itself. |
| "Things float and I walk through walls" | Loads opengame-world-physics and opengame-scene-audit to find buried props and missing colliders. |
| "Generate the models and sounds" | Loads opengame-assets to source and import models, textures, sounds and menu films with spend caps. |
| "Ship it to OpenGame" | Uses the CLI to check the game and upload it, and the SDK to read players, leaderboards and events. |

## Verification

Confirm the two highest-install skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/opengamehq/opengame/main/skills/opengame-performance/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/opengamehq/opengame/main/skills/opengame-all-in-one/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| opengame-performance | Pass | Pass | Pass |
| opengame-all-in-one | Pass | Pass | Warn |
| opengame-verification | Pass | Pass | Warn |
| opengame-quality-bar | Pass | Pass | Warn |
| opengame-trailer-review-and-improve | Pass | Pass | Warn |
| opengame-game-feel | Pass | Pass | Pass |
| opengame-trailer-plan | Pass | Pass | Warn |
| opengame-look | Pass | Pass | Pass |
| opengame-trailer-make | Pass | Pass | Warn |
| opengame-maps | Pass | Pass | Pass |
| opengame-lighting | Pass | Pass | Pass |
| opengame-world-physics | Pass | Pass | Pass |
| opengame-front-end | Pass | Pass | Pass |
| opengame-characters | Pass | Pass | Fail |
| opengame-audio | Pass | Pass | Warn |
| opengame-assets | Pass | Pass | Warn |
| opengame-enemies | Pass | Pass | Pass |
| opengame-depth | Pass | Pass | Pass |
| opengame-accessibility | Pass | Pass | Pass |
| opengame-scene-audit | Pass | Pass | Pass |

The sample covers 20 of 43 listings: every scanner passes the Gen Agent Trust Hub and Socket, 8 rows carry a Snyk Warn and opengame-characters carries a Snyk Fail. The asset, audio and trailer skills run third-party tools (Meshy, ElevenLabs, fal), so review those before spending paid jobs.

## Limitations

- Snapshot data, verified 2026-12-22: 4,700 combined installs across 43 indexed listings; 3 GitHub stars; Apache-2.0 license; last pushed 2026-12-22. Counts drift over time.
- The repository does not take pull requests, and the CLI, SDK and servers the packages talk to are separate from the skills.
- Several listings below the table cutoff (rhythm, mobile, capture, weapons, multiplayer, the retro style set) have no published SKILL.md description, so their scope is name-level only.
- The asset, audio and trailer skills can spend money on third-party services, so keep spend caps and review the skills before unattended runs.
- The README frames the tooling as browser-game specific, but the skills assume three.js and WebGPU conventions throughout.

## Related

- [Shiplight Agent Skills - Test Automation Review Setup](/hermes/skills/catalog/shiplightai-agent-skills-setup)
- [Awesome GameDev Skills - 77 Game Engine Agent Suite](/hermes/skills/catalog/awesome-gamedev-agent-skills-setup)
- [Base44 Skills - AI App Builder Platform Suite Setup](/hermes/skills/catalog/base44-skills-setup)
- [Purrfold Scaffold - Frontend App Generation Skills](/hermes/skills/catalog/c3sc0-scaffold-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run opengame-performance with bare timing runs before touching code, and fix what the measurement names, not what the average hides.
- Let opengame-trailer-plan finish before opengame-trailer-make starts; the plan is the frame-exact shot list the make step shoots against.
- Load opengame-all-in-one when a request says "make it AAA"; it is the route through the other skills, not a replacement for them.
- Use opengame-verification with injected faults so a passing test is not mistaken for a working game.
- Keep the CLI out of the skill layer; `opengame check` runs local preflight before any upload.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
