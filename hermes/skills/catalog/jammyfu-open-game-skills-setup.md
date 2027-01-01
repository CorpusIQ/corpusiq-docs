---
title: "Jammyfu Open Game Skills - Game Dev Agent Skill Suite"
description: "jammyfu/open-game-skills: 2.7K combined installs across 96 listings; reusable skills for game feel, combat, camera and engine adapters."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jammyfu-open-game-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "game development", "game feel", "combat design"]
---

# Jammyfu Open Game Skills - Setup Guide

**Source:** [jammyfu/open-game-skills](https://www.skills.sh/jammyfu/open-game-skills) via skills.sh - 2.7K combined installs across 96 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 40 stars, MIT license, `main` branch, last pushed 2026-11-15, skills organized by category under `skills/` (`2d`, `assets`, `disciplines`, `engines`) plus a dispatcher and router, 693 files.
**Category:** Game development (game feel, combat, camera, traversal, engine adapters)
**Quality Tier:** 🟢 Green. 20 of 96 sampled skills, 3 scanners each: 60 Pass, 0 Warn, 0 Fail.

jammyfu/open-game-skills is a cluster of 195 game-development skills plus a dispatcher that routes plain-language requests to at most three specialized skills and one engine adapter per phase. Skills cover game feel, combat, camera, traversal, economy, validation and engine adapters for three.js, PixiJS, Phaser, Cocos, Godot, Unity, Unreal and custom runtimes. Every skill ships normal, boundary and adversarial review cases, and CI checks them.

skills.sh indexes 96 listings with 2,686 combined installs; the README highlights the catalog by discipline while the full generated catalog lives in `skills/catalog.json`. You speak normally and the dispatcher answers in a USE / ENGINE / ASK / DEFER shape, so you never name files or paste the catalog.

## Installation

Clone the repository and install into your configured agent skills directory:

```bash
git clone https://github.com/jammyfu/open-game-skills.git
cd open-game-skills
python3 tools/install.py --target "$HOME/.claude/skills"
```

Python 3.10+ is required. The installer creates parents and refuses unrelated existing files or links; use `--dry-run` to preview, or `--copy` when symlinks are unavailable. On Windows use `python` and an explicit path. Keep the whole suite together, then talk.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| spine-skeletal | 37 | Choose between whole-figure skinning, layered parts and redrawn frames; bind and weight 2D characters and repair joint deformation. |
| racing-feel | 35 | Author acceleration, braking, steering, grip, drift, boost and recovery for a vehicle or race actor. |
| juice-vfx | 35 | Add flashes, particles, trails and hit sparks that never own damage, hitboxes or timing. |
| action-feel | 34 | Fix floaty attacks, illegal cancels and hitstop that freezes unrelated actors. |
| racing-design | 32 | Design a race, time trial or item-race contract independently of vehicle handling. |
| hitbox-hurtbox | 32 | Give attack, grab, projectile and collision volumes a deterministic gameplay contract. |
| fighting-design | 32 | Define neutral, space, round and interaction grammar for a versus fighter. |
| boss-design | 32 | Give a boss a clear exam, phase structure and recoverable transitions. |
| gameplay-validation | 31 | Prove a player can start, understand a goal, act, observe and finish a slice. |
| pixel-animation | 31 | Map pixel-art clips to gameplay frames when animation disagrees with attack timing. |
| knockback-launch | 31 | Author pushback, launch arcs, gravity and airborne stun after hitstop resolves. |
| tutorial-design | 30 | Build an onboarding sequence with hint escalation and skip/replay policy. |
| cutscene-handoff | 30 | Return held input, camera, timescale and control after a cinematic ends. |
| combo-design | 30 | Author move links, cancels, strings, juggles and combo escape policy. |

The remaining 82 indexed listings range from 26 to 29 installs.

## Why This Matters for Hermes Agents

Game feel is a pile of small, interlocking rules, and the classic failure mode is a designer who balances a monster by stretching player stun or stealing invincibility frames. These skills turn that craft into named, testable contracts with frame windows and accept tests, so a Hermes agent gets an explicit clock model instead of tuning by vibes.

The engine-neutral adapter layer matters for builders who switch runtimes: adapters bind six primitives (poll input, frame clock, pose, hit query, knockback, juice hook), so the same discipline skills work across three.js, Godot, Unity, Unreal and custom loops. The dispatcher caps each phase at three specialized skills plus one engine adapter, which keeps a long skill list from overwhelming the agent.

## Usage

| You say | What happens |
|---|---|
| "Capcom-like 3D fighter" | Loads fighting-design, action-feel and kb-mouse-map with a fighter column. |
| "Jump feels floaty" | Loads platform-jump and jump-leniency. |
| "Can a stranger finish this?" | Loads gameplay-validation with the real-input column. |
| "Cutscene should give the stick back" | Loads cutscene-handoff. |
| "Moving platform plus lava" | Loads moving-platform and hazard-volume. |
| "Branching dialogue" | Loads dialogue-flags. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jammyfu/open-game-skills/main/skills/disciplines/action-feel/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/jammyfu/open-game-skills/main/skills/2d/spine-skeletal/SKILL.md | head -8
```

After installing, point the agent at `skills/SKILL.md` and speak normally rather than pasting the catalog.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| spine-skeletal | Pass | Pass | Pass |
| racing-feel | Pass | Pass | Pass |
| juice-vfx | Pass | Pass | Pass |
| action-feel | Pass | Pass | Pass |
| racing-design | Pass | Pass | Pass |
| hitbox-hurtbox | Pass | Pass | Pass |
| fighting-design | Pass | Pass | Pass |
| boss-design | Pass | Pass | Pass |
| gameplay-validation | Pass | Pass | Pass |
| pixel-animation | Pass | Pass | Pass |
| knockback-launch | Pass | Pass | Pass |
| tutorial-design | Pass | Pass | Pass |
| cutscene-handoff | Pass | Pass | Pass |
| combo-design | Pass | Pass | Pass |
| ui-hud-focus | Pass | Pass | Pass |
| ui-flow | Pass | Pass | Pass |
| rng-seed | Pass | Pass | Pass |
| procedural-generation | Pass | Pass | Pass |
| parry-guard | Pass | Pass | Pass |
| netcode-feel | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings with 60 Pass, 0 Warn and 0 Fail across the three scanners. The other 76 listings were not sampled.

## Limitations

- Snapshot data, verified 2027-01-01: 2,686 combined installs across 96 indexed listings; 40 GitHub stars; MIT; last pushed 2026-11-15. Counts drift over time.
- Only 20 of the 96 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The repository's own tests check metadata, references, catalog consistency and installer behavior; they do not establish LLM routing accuracy, engine compatibility, human playability or translation quality.
- The install index lists 96 skills, while the in-tree catalog is larger; the dispatcher is the intended entry point, not pasting the catalog.
- Host auto-discovery still needs separate validation.

## Related

- [OpenGame Skills - Browser Game Dev Suite Setup](/hermes/skills/catalog/opengamehq-opengame-setup)
- [Awesome GameDev Skills - 77 Game Engine Agent Suite](/hermes/skills/catalog/awesome-gamedev-agent-skills-setup)
- [Game Dev Agentic Skills - Godot and Bevy Suite](/hermes/skills/catalog/game-dev-agentic-skills-setup)
- [Drawcall Skills - Three.js Game Development Setup](/hermes/skills/catalog/drawcall-ai-game-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Do not paste the catalog into the prompt; point the agent at `skills/SKILL.md` and speak normally.
- Run the pelican case (`examples/pelican-bicycle/run.py`) to check the repository with no LLM.
- Run `tools/skill_quality.py --check-catalog` after adding or renaming a skill.
- Use `--dry-run` first to preview what the installer will link.
- Keep the whole suite together; symlink installs share reference files across skills.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
