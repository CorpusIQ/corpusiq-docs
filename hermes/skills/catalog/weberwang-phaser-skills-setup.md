---
title: "Weberwang Phaser Skills - Phaser 4 Game Dev Suite Setup"
description: "weberwang/phaser-skills: 2.7K combined installs across 19 listings; a Phaser 4 game collaboration suite for gameplay, workflow and audio."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/weberwang-phaser-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "phaser", "html5 games", "typescript"]
---

# Weberwang Phaser Skills - Setup Guide

**Source:** [weberwang/phaser-skills](https://www.skills.sh/weberwang/phaser-skills) via skills.sh - 2.7K combined installs across 19 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-10-23, one skill per folder under `skills/` with `SKILL.md`, an `agents/` manifest and `references/`, `scripts/` and `assets/` subfolders, 326 files.
**Category:** Phaser 4 HTML5 game development (mobile 2D games, workflow control, assets, audio, release)
**Quality Tier:** 🟡 Yellow. 19 of 19 sampled skills, 3 scanners each: 55 Pass, 2 Warn, 0 Fail.

weberwang/phaser-skills is a Phaser 4 collaboration suite for building mobile 2D games in TypeScript, Vite and Capacitor. The central idea is a global control plane (phaser4-game-workflow-control) that owns task scope, risk gates and evidence, while domain skills for gameplay, balance, architecture, audio, assets, UI layout and release iterate inside the current work item. Most skills ship a `scripts/` folder of Node tooling with tests, so behavior is executable rather than prose-only.

The README is written in Chinese, as are the skill descriptions and the generated design documents (GDDs). The workflow is unusually formal: visual and side-effecting work moves through staged gates (A0 through A6) with explicit approval for anything that writes externally, pays, or publishes. Two skills (grilling and the frame animation workflow) are generic enough to reuse outside Phaser.

## Installation

The README carries no `npx skills add` line. `npx skills add weberwang/phaser-skills` is the skills.sh listing command; the README installs through the repo's own installer, which requires Node.js 22.20 or newer:

```powershell
npx -y github:weberwang/phaser-skills
```

Or, from a cloned repo, install into a target project:

```powershell
node .\scripts\install-project-skills.mjs E:\Projects\my-phaser-game
```

The installer installs verified skill versions with `--copy` and does not modify the target project's `package.json`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| phaser4-gameplay-development | 198 | Implements core loops, scenes, interactions and state per the GDD, TDD and balance design. |
| phaser4-game-balance | 198 | Designs, calibrates, simulates and accepts growth, economy, difficulty, drops and combat values. |
| phaser4-game-architecture | 193 | Splits and reviews module responsibilities, contracts, state ownership and the TypeScript/Vite/Capacitor baseline. |
| phaser4-game-qa-performance | 190 | Functional, visual, device, budget, performance and stability validation with reproducible evidence. |
| phaser4-game-production | 188 | Turns a game concept, reference evidence and run observations into an implementable GDD and domain handoffs. |
| phaser4-game-release | 187 | Prepares builds, store listings, privacy, asset licensing and release candidates for mini-game, iOS and Google Play. |
| phaser4-game-audio | 187 | Plans, generates, reviews, compresses, licenses and wires music, SFX, voice and mixing. |
| phaser4-game-asset-integration | 187 | Plans, produces, registers, validates and integrates UI, characters, scenes, animation, VFX and backgrounds. |
| phaser4-game-orchestrator | 186 | Coordinates domain deliveries after the global control plane has opened a Work Item. |
| grilling | 185 | Asks and records one decision at a time for unresolved user trade-offs on scope, priorities and risk. |
| phaser4-game-image-optimization | 160 | Inventories runtime bitmaps, generates compression candidates and validates quality before replacing assets. |
| phaser4-game-ui-layout | 154 | Establishes verifiable UI layout contracts, coordinate spaces, responsive reflow and evidence gates. |
| phaser4-spine-generative-reskin | 150 | Auditable schema v3 Spine reskinning with skeleton audits, batch locks, atlas rebuilds and runtime validation. |
| phaser4-game-workflow-control | 149 | The sole global workflow control plane for task scope, risk gates and explicit approval of side-effecting actions. |
| phaser4-game-ad-integration | 57 | Integrates AppLovin MAX Cordova ads: banner, interstitial and rewarded video with privacy acceptance. |
| phaser4-frame-animation | 37 | Classified production, optimization and acceptance rules for frame animations, defaulting to video frame extraction. |

The remaining 3 indexed listings range from 15 to 32 installs.

## Why This Matters for Hermes Agents

Phaser 4 sits on TypeScript, Vite and Capacitor, and the failure modes are structural: duplicated SDK initialization, drifted asset pipelines, and release builds that break because no one owned the gate. This suite encodes those lessons as a control plane plus scoped domain skills, so a Hermes agent can hand off mechanical work to scripts while keeping judgment on scope and approval.

The influence-versus-enforcement pattern is the useful takeaway even for builders not on Phaser. Normal work flows through skills as influence, but side-effecting actions (external writes, payments, publishing, destructive deletes) route through explicit approval gates that the control plane records. That is a repeatable operating model an agent can copy into other repos.

The executable side is real: dozens of `.mjs` scripts with tests back the workflow, layout, spine and asset skills, and the repo ships its own test runners. For a builder, that means the suite is verified by code, not just by documentation.

## Usage

| You say | What happens |
|---|---|
| "Start a new Phaser 4 feature" | Initializes a Work Item through the workflow control plane, then delegates to domain skills. |
| "Balance my game's economy and difficulty" | Loads phaser4-game-balance and simulates growth, drops and difficulty values. |
| "Integrate AppLovin ads in my mobile build" | Loads phaser4-game-ad-integration and wires MAX banners, interstitials and rewarded video. |
| "Lay out a responsive HUD" | Loads phaser4-game-ui-layout and builds a verifiable layout contract with evidence gates. |
| "Reskin a Spine character" | Loads phaser4-spine-generative-reskin and runs an auditable schema v3 reskin. |
| "Pin down an open design decision" | Loads grilling and records the unresolved trade-off before work proceeds. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/weberwang/phaser-skills/main/skills/phaser4-gameplay-development/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/weberwang/phaser-skills/main/skills/phaser4-game-workflow-control/SKILL.md | head -8
```

After installing, confirm the skill landed in the agent's skills directory and read its `SKILL.md` frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| phaser4-gameplay-development | Pass | Pass | Warn |
| phaser4-game-balance | Pass | Pass | Pass |
| phaser4-game-architecture | Pass | Pass | Pass |
| phaser4-game-qa-performance | Pass | Pass | Pass |
| phaser4-game-production | Pass | Pass | Pass |
| phaser4-game-release | Pass | Pass | Pass |
| phaser4-game-audio | Pass | Pass | Pass |
| phaser4-game-asset-integration | Pass | Pass | Pass |
| phaser4-game-orchestrator | Pass | Pass | Pass |
| grilling | Pass | Pass | Pass |
| phaser4-game-image-optimization | Pass | Pass | Pass |
| phaser4-game-ui-layout | Pass | Pass | Pass |
| phaser4-spine-generative-reskin | Pass | Pass | Pass |
| phaser4-game-workflow-control | Pass | Warn | Pass |
| phaser4-game-ad-integration | Pass | Pass | Pass |
| phaser4-frame-animation | Pass | Pass | Pass |
| phaser4-game-artifact-cleanup | Pass | Pass | Pass |
| phaser4-game-juice | Pass | Pass | Pass |
| phaser4-character-frame-animation | Pass | Pass | Pass |

Across the 19 sampled skills there are 55 Pass, 2 Warn and 0 Fail. The two Warn cells are Snyk on phaser4-gameplay-development and Socket on phaser4-game-workflow-control, neither a Fail; the remaining listings are all green.

## Limitations

- Snapshot data, verified 2027-01-01: 2,670 combined installs across 19 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-10-23. Counts drift over time.
- There is no LICENSE file, so treat the suite as unlicensed until the author clarifies reuse terms.
- The README and skill descriptions are written in Chinese; the workflow produces Chinese design documents.
- The installer is PowerShell-centric and uses Windows path syntax; the skills.sh listing command is not what the README documents.
- The install index lists 19 skills, all of which are in the current tree, but the low-tail skills (frame animation, cleanup, juice) carry little separate documentation.

## Related

- [Phaser Skills - HTML5 Game Development Suite](/hermes/skills/catalog/phaserjs-phaser-skills-setup)
- [Phaser 4 GameDev Skills - Game Dev Setup](/hermes/skills/catalog/phaser4-gamedev-setup)
- [Three.js Skills - WebGL Design and Game Development Setup](/hermes/skills/catalog/softwareinfocus-threejs-skills-setup)
- [Drawcall Skills - Three.js Game Development Setup](/hermes/skills/catalog/drawcall-ai-game-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the workflow control model before your first Work Item; the gates are the point of the suite.
- Route side-effecting actions through the approval ledger rather than running them directly.
- Install a subset with the repo installer to keep the skill list short for your agent.
- Keep the control plane as the single source of truth for task scope and evidence.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
