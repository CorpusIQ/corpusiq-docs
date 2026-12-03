---
title: "OpenGame - Game Shipping Skills for Agents Setup"
description: "nexu-io/opengame: 1.7K combined installs across 15 indexed listings of skills for agent-driven game creation, publishing, and monetization."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/opengame-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "game development", "unity", "threejs"]
---

# OpenGame - Setup Guide

**Source:** [nexu-io/opengame](https://www.skills.sh/nexu-io/opengame) via skills.sh - 1.7K combined installs across 15 indexed listings

**GitHub:** [nexu-io/opengame](https://github.com/nexu-io/opengame), 5,013 stars, Apache-2.0 license, branch main, last pushed 2026-12-03, not archived. The 15 indexed skills live under skills/, .agents/skills/, and library/design/skills/.

**Category:** Game Development - agent-driven game creation, publishing, and monetization across 2D, 3D, and 9:16 mini-games

**Quality Tier:** 🟠 Orange. 15 of 15 skills sampled: 33 Pass, 7 Warn, 5 Fail verdicts across the three scanners.

OpenGame (nexu-io/opengame) markets itself as an open-source game studio for coding agents: from one prompt, an agent can remix one of 25 built-in playable templates, build 3D or 9:16 mini-games, run automated QA and balance simulation, and publish to game platforms or export playable ads. The 15 indexed skills span that pipeline: the opengame entry skill, the openmotion-game workflow with its engineering handbooks, OpenMotion video, design, and media studios, the opendesign unified workspace, Open Design UI component skills (odui-*), a BYOK media provider skill, game-cover art, web performance review, and a ported UI-craft reference.

The suite is local-first and open source: you run OpenGame Studio from source and connect any of 22 supported coding agents over stdio MCP, keeping your own API keys. The install index lists 15 skills; the table below shows all 15.

## Installation

Install the entry skill, then run the local Studio:

```bash
npx skills add https://github.com/nexu-io/opengame/tree/skills --skill opengame
```

```bash
git -c filter.lfs.process= -c filter.lfs.smudge= -c filter.lfs.required=false clone --depth 1 --single-branch --branch main https://github.com/nexu-io/opengame.git
cd opengame
git lfs install --local --skip-smudge
npm ci
npm run build:studio
npm start
```

Studio needs Git, Git LFS, npm, and Node.js 22.18+. To expose the MCP tools to any client, add a stdio entry pointing at the checkout's mcp.ts with a MOTION_DATA_DIR outside the repo, or use `--skill openmotion-game` for the game workflow directly.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| opengame | 1,475 | Build, remix, validate, playtest, and publish 2D, 3D, and 9:16 browser games; search sprites and 3D models; set up Studio and stdio MCP |
| openmotion-game | 104 | Find or preview game assets and build, remix, validate, playtest, and publish single-player browser games |
| openmotion-media | 44 | Run atomic media capabilities (remove-background, relight, speech, music, SFX, 3D) and standalone generation |
| opendesign | 13 | Unified OpenDesign workspace across Game, Design, Motion, and Media studios via the 15-tool opendesign_* MCP kernel |
| openmotion-design | 10 | Create, revise, version, and export HTML Design Studio projects: prototypes, decks, documents, WebGL2 scenes |
| odui-dev | 10 | Run the local Open Design UI component catalogue with live previews, tokens, states, and screenshots |
| odui-apply | 10 | Apply an existing Open Design UI component in OpenMotion Studio, replacing native controls |
| openmotion | 9 | Connect, set up, and route to OpenMotion's local Studio and MCP workflows across video, games, design, and media |
| openmotion-video | 9 | Plan, create, edit, template-adapt, preview, and export editable motion videos and motion graphics |
| odui-check | 9 | Audit Open Design UI usage and component contributions before review |
| odui-build | 9 | Create or evolve an Open Design UI component and its catalogue entry |
| add-byok-provider | 9 | Add or maintain a built-in BYOK media provider: API research, credentials, model discovery, adapters |
| opengame-template-cover | 2 | Create, upgrade, or audit commercial box-art covers for game templates |
| web-perf-review | 1 | Audit and optimize frontend page, modal, motion, and bundle performance with before/after measurements |
| emil-design-eng | 1 | Emil Kowalski's UI polish, component design, and animation philosophy |

All 15 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

OpenGame is a strong reference for a verification-first build loop. Agents do not just emit game code and hope it runs: a skill-driven pipeline validates the HTML and runs a 50-tick smoke test, executes bounded headless balance simulations, and drives real input through headless Chromium playtesting before a game is marked ready. The 15-skill surface stays cheap to browse because the opengame entry skill routes into the right workflow rather than dumping everything into context. For a builder, the pattern to copy is the separation of verified engineering from theme and content, so a model can remix a known-good template instead of producing a game from a blank prompt.

## Usage

| You say | What happens |
|---|---|
| "Remix the Lantern Hop template into a cyberpunk cat runner" | openmotion-game remixes a template, keeps the physics, then validates and playtests |
| "Create a 9:16 playable ad for a tower-defense game" | openmotion-game scaffolds a portrait playable ad with a hand tutorial and end card |
| "Build a 3D wuxia boss duel from scratch" | openmotion-game creates the game and runs 3-tier simulation plus headless playtest |
| "Generate key art and a music loop for my game" | openmotion-media runs image and music capabilities through the Model Gateway |
| "Publish my game to TapTap" | openmotion-game hands off to the @taptap/cli for packaging, upload, icons, and screenshots |
| "Remove the background from this sprite" | openmotion-media runs the remove-background capability |
| "Audit this PR for bundle bloat" | web-perf-review measures load, layout, and bundle metrics with before/after numbers |

## Verification

After install, confirm the skills registered:

```bash
npx skills list
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/nexu-io/opengame/main/skills/opengame/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| opengame | Pass | Pass | Warn |
| openmotion-game | Pass | Pass | Fail |
| openmotion-media | Pass | Pass | Fail |
| opendesign | Pass | Pass | Warn |
| openmotion-design | Pass | Pass | Warn |
| odui-dev | Pass | Pass | Pass |
| odui-apply | Pass | Pass | Pass |
| openmotion | Pass | Pass | Fail |
| openmotion-video | Pass | Pass | Warn |
| odui-check | Pass | Pass | Warn |
| odui-build | Pass | Pass | Pass |
| add-byok-provider | Pass | Pass | Warn |
| opengame-template-cover | Pass | Pass | Warn |
| web-perf-review | Pass | Pass | Fail |
| emil-design-eng | Pass | Pass | Fail |

All 15 skills were sampled. Five fail Snyk (openmotion-game, openmotion-media, openmotion, web-perf-review, emil-design-eng) and seven warn; three of the odui-* component skills pass all three scanners.

## Limitations

- Snapshot data, verified 2026-12-02: 1,715 combined installs across 15 indexed listings; 5,013 GitHub stars; Apache-2.0 license; last pushed 2026-12-03. Counts drift over time.
- Five of 15 skills fail Snyk and seven warn; only three pass all three scanners.
- The repo tree is very large (over 15,000 files), and the skills live in three directories, so verify the specific SKILL.md path before installing any one of them.
- Skills assume the local OpenGame Studio and stdio MCP are running; the entry skill routes into openmotion-game plus its reference handbooks.
- Media generation depends on BYOK provider keys or an OpenDesign account; the local stack is free, but third-party API keys are required for much of the generation.
- The last-pushed date of 2026-12-03 is one day after the 2026-12-02 snapshot date; carry it as recorded.

## Related

- [Unity AI Skills - Official 29-Skill Game Dev Suite](/hermes/skills/catalog/unity-ai-skills-setup)
- [Phaser 4 GameDev Skills - Game Dev Setup](/hermes/skills/catalog/phaser4-gamedev-setup)
- [Three.js Game Skills - 3D Game Development Suite Setup](/hermes/skills/catalog/threejs-game-skills-setup)
- [Awesome GameDev Skills - 77 Game Engine Agent Suite](/hermes/skills/catalog/awesome-gamedev-agent-skills-setup)
- [Skills Catalog](/hermes/skills/catalog)
- [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the opengame entry skill first and let it route into openmotion-game and the handbooks rather than loading all 15 skills at once.
- Start from a built-in template and remix it; the verified physics and win/loss logic survive a re-style.
- Keep MOTION_DATA_DIR outside the git checkout so games, assets, and provider keys stay separate from updates.
- Point the MCP tools at the checkout's mcp.ts and run Studio locally before expecting an agent to publish anything.
- Re-check skills.sh security verdicts before production use; five of the skills fail Snyk today.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
