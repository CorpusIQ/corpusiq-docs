---
title: "Claude Android Ninja - Kotlin and Jetpack Compose Setup"
description: "drjacky/claude-android-ninja: 1.0K combined installs across 2 listings; Android development skills for Kotlin and Jetpack Compose."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/drjacky-claude-android-ninja-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "android", "kotlin", "jetpack compose"]
---

# Claude Android Ninja - Setup Guide

**Source:** [drjacky/claude-android-ninja](https://www.skills.sh/drjacky/claude-android-ninja) via skills.sh - 1.0K combined installs across 2 indexed listings; first seen Dec 15, 2026 (evening sweep)
**GitHub:** 150 stars, Apache-2.0 license, `master` branch, last pushed 2026-09-29, a single Agent Skill package at the repo root (`SKILL.md` with `references/` and `assets/`).
**Category:** Android development / Kotlin and Jetpack Compose
**Quality Tier:** 🟢 Green. 2 of 2 sampled skills, 3 scanners each: 6 Pass, 0 Warn, 0 Fail.

`drjacky/claude-android-ninja` is an Agent Skill package for building production-quality Android apps with Kotlin and Jetpack Compose. It ships a single entry point (`SKILL.md`) with a Quick Reference table, plus roughly 50 reference files and convention-plugin assets, pinned to Kotlin 2.3.21, AGP 9.3.1, min SDK 24 and target SDK 37.

The coverage is broad and current: modular architecture, Navigation3 type-safe routing, Material 3 theming, Hilt, Room 3, Retrofit, Coil3, Media3, testing with fakes and Roborazzi, Play CI/CD and Android 17 / API 37 migration. Skills load metadata at session start and route Android work through the entry point, opening reference files only when needed.

## Installation

The recommended install uses the Vercel skills CLI, which writes into each agent's native path:

```bash
npx skills add drjacky/claude-android-ninja
```

Global install (all projects):

```bash
npx skills add drjacky/claude-android-ninja -g
```

Install to specific agents without prompts:

```bash
npx skills add drjacky/claude-android-ninja -a claude-code -a cursor -y
```

Manual install clones the repo and copies the folder into the agent's skills directory:

```bash
git clone https://github.com/Drjacky/claude-android-ninja.git
mkdir -p ~/.claude/skills
cp -r claude-android-ninja ~/.claude/skills/claude-android-ninja
```

Start a new agent session after install so the skill metadata loads.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| claude-android-ninja | 936 | Android development with Kotlin and Jetpack Compose: modular architecture, Navigation3, Gradle conventions, dependency management and testing. |
| android-kotlin-compose | 88 | Kotlin and Jetpack Compose Android guidance; a second indexed listing with no separate directory in the current tree. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Android builds are sprawling: version catalogs, convention plugins, feature modules, navigation, theming, permissions, media and testing all interact. This skill package encodes those interactions as version-pinned references (Kotlin 2.3.21, AGP 9.3.1, Navigation3, Room 3, API 37), so an agent follows current guidance instead of stale patterns.

The reference layout is designed for token economy: a Quick Reference table in SKILL.md routes to the single relevant file, with `-quick.md` companions for the larger references. That is a pattern worth copying for any large domain skill.

For Hermes builders, the repo also demonstrates strong skill QA: a `.github/scripts/` suite validates line counts, links, ergonomics, voice and typography on every push.

## Usage

| You say | What happens |
|---|---|
| "Upgrade this app to Navigation3" | The navigation reference covers type-safe routing, deep links and adaptive navigation. |
| "Set up modular architecture for my Android project" | The architecture and modularization references lay out feature-first modules and dependency rules. |
| "Add Material 3 theming with dynamic color" | The theming reference covers color, typography, shapes, spacing tokens and dark/light mode. |
| "Write tests for this Compose screen" | The testing reference applies fakes, Hilt, Compose screenshot testing and Roborazzi routing. |
| "Migrate this project to API 37" | The migration reference covers the Android 17 checklist, memory limiter and location privacy. |
| "Audit my Gradle build" | The gradle-setup reference covers build logic, version catalogs, KSP and R8 keep rules. |

## Verification

Probe before installing. The entry point, the index and the README return 200 on the `master` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/drjacky/claude-android-ninja/master/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/drjacky/claude-android-ninja/master/references/INDEX.md | head -12
curl -fsSL https://raw.githubusercontent.com/drjacky/claude-android-ninja/master/README.md | head -20
```

The repo is a single skill package: `SKILL.md` at the root with `references/` (roughly 50 files plus `-quick.md` companions) and `assets/` (convention plugins and templates). Note the default branch is `master`, not `main`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| claude-android-ninja | Pass | Pass | Pass |
| android-kotlin-compose | Pass | Pass | Pass |

The sample covers 2 of 2 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 1,024 combined installs across 2 indexed listings; 150 GitHub stars; Apache-2.0; last pushed 2026-09-29. Counts drift over time.
- The second indexed listing, android-kotlin-compose, has no separate directory in the current tree; treat the suite as one skill package.
- The default branch is `master`; keep that branch in raw URLs and do not rewrite it to `main`.
- The guidance pins specific versions (Kotlin 2.3.21, AGP 9.3.1, API 37), so it is current as of the last push but ages as Android tooling moves.
- Installation is agent-native (Claude Code, Cursor, Codex, Gemini and others), so behavior varies slightly per host path.

## Related

- [Android Agent Skills - Kotlin and Compose Setup](/hermes/skills/catalog/krutikjain-android-agent-skills-setup)
- [RCosteira Android Skills - Android Engineering Suite Setup](/hermes/skills/catalog/rcosteira-android-skills-setup)
- [Amethyst Skills - Kotlin & Compose Expertise Setup](/hermes/skills/catalog/amethyst-setup)
- [Android Testing Skills - Compose, ADB and JUnit](/hermes/skills/catalog/skydoves-android-testing-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with `npx skills add drjacky/claude-android-ninja` and start a new agent session so metadata loads.
- Route through the Quick Reference in SKILL.md and open only the reference file the task needs; the `-quick.md` companions keep context small.
- On this repo, always use `master` in raw.githubusercontent URLs.
- Use the version catalog and convention-plugin templates in `assets/` as a starting point for new modules.
- Run the repo's validation scripts (`.github/scripts/validate-skill.sh`) if you fork or extend the skill.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
