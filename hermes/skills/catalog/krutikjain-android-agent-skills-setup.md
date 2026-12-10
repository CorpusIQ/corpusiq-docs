---
title: "Android Agent Skills - Kotlin and Compose Setup"
description: "krutikjain/android-agent-skills: 5.8K combined installs across 34 indexed listings; Android skills for Kotlin, Compose, XML, testing, and CI work."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/krutikjain-android-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-09"
tags: ["hermes skill", "agent skill", "skill setup", "android", "kotlin", "jetpack compose"]
---

# Android Agent Skills - Setup Guide

**Source:** [krutikjain/android-agent-skills](https://www.skills.sh/krutikjain/android-agent-skills) via skills.sh - 5.8K combined installs across 34 indexed listings; surfaced in the December 9, 2026 sweep

**GitHub:** [krutikjain/android-agent-skills](https://github.com/krutikjain/android-agent-skills), 15 stars, MIT license, branch main, last pushed 2026-03-25, not archived. Canonical skills live in skills/, with generated mirrors in .github/skills/, adapters in .claude/agents/ and .cursor/rules/, and example apps plus fixtures under examples/.

**Category:** Android engineering skills for Kotlin, Compose, XML views, testing, CI/CD, release, and legacy upgrades.

**Quality Tier:** 🟢 Green. 30 Pass, 0 Warn, 0 Fail across 10 sampled skills; every sampled listing passes all three auditors.

android-agent-skills is a 34-skill repository built around the jobs Android teams actually do: Kotlin, Compose, XML views, release work, and rescuing legacy apps. It keeps one canonical source in skills/, generates mirrors and adapters for Codex, Claude Code, Cursor, and GitHub Copilot, and ships real fixture apps you can build, test, lint, and extend.

Two legacy-rescue skills stand out: android-modernization-upgrade brings very old projects to a current baseline with staged upgrades and 16 KB alignment checks, and android-rxjava-to-coroutines-migration converts RxJava code to coroutines and Flow. The repo keeps broken legacy fixture projects on purpose so those skills have something real to run against.

## Installation

Claude Code:

```bash
./scripts/install.sh --agent claude --scope user --skill all
```

Codex:

```bash
./scripts/install.sh --agent codex --scope user --skill all
```

Cursor (project scope):

```bash
./scripts/install.sh --agent cursor --scope project --skill all
```

Manual: copy the skills/ directory into your agent's skills folder; the repo's scripts/install.sh also generates adapters for Codex, Claude Code, Cursor, and GitHub Copilot.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| android-di-hilt | 389 | Hilt dependency injection, scopes, testing overrides, and module ownership. |
| android-kotlin-core | 372 | Kotlin idioms: nullability, data classes, sealed types, extensions, collections. |
| android-gradle-build-logic | 368 | Gradle, version catalogs, plugins, convention patterns, and toolchain compatibility. |
| android-compose-foundations | 365 | Jetpack Compose layouts, modifiers, theming, and stable component structure. |
| android-testing-unit | 360 | Fast unit tests for reducers, use cases, repositories, and state holders. |
| android-architecture-clean | 354 | Clean architecture boundaries, use cases, repositories, and presentation models. |
| android-networking-retrofit-okhttp | 321 | Retrofit, OkHttp, interceptors, API contracts, and error handling. |
| android-coroutines-flow | 312 | Coroutines, Flow, structured concurrency, dispatchers, and cancellation. |

The remaining 26 indexed listings range from 71 to 261 installs.

## Why This Matters for Hermes Agents

Each skill is scoped to one job, such as dependency injection, networking, navigation, state, or testing, so an agent loads the narrow skill it needs instead of a giant Android dump. The foundations, product, UI, data-platform, quality-release, and legacy-rescue categories give agents a routing map from a symptom to the right skill. The repo generates adapters for four agent surfaces from one canonical source, which keeps the guidance consistent across Codex, Claude Code, Cursor, and Copilot. The modernization and migration skills are the standout: they encode real upgrade checklists and ship runnable Python scanners (scan_project.py, scan_rxjava_usage.py) instead of prose. For an agent builder, the fixture-app pattern is worth copying, since it gives the agent deterministic test data rather than an empty repo.

## Usage

| You say | What happens |
|---|---|
| Wire dependency injection in my app | android-di-hilt loads Hilt scopes, module boundaries, and testing overrides. |
| Set up Retrofit for my API | android-networking-retrofit-okhttp loads Retrofit, OkHttp, and interceptor guidance. |
| Write unit tests for my repository | android-testing-unit loads focused test patterns for repositories and use cases. |
| Build this screen in Compose | android-compose-foundations loads layout, modifier, and theming guidance. |
| Use coroutines instead of RxJava | android-rxjava-to-coroutines-migration loads the migration checklist and scanner. |
| Modernize my old app | android-modernization-upgrade loads staged upgrade guidance and 16 KB alignment checks. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/krutikjain/android-agent-skills/main/skills/android-di-hilt/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/krutikjain/android-agent-skills/main/skills/android-kotlin-core/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/krutikjain/android-agent-skills
```

Both SKILL.md paths and the skills.sh source page resolve (all three return 200).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-09) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| android-di-hilt | Pass | Pass | Pass |
| android-kotlin-core | Pass | Pass | Pass |
| android-gradle-build-logic | Pass | Pass | Pass |
| android-compose-foundations | Pass | Pass | Pass |
| android-testing-unit | Pass | Pass | Pass |
| android-architecture-clean | Pass | Pass | Pass |
| android-networking-retrofit-okhttp | Pass | Pass | Pass |
| android-coroutines-flow | Pass | Pass | Pass |
| android-material3-design-system | Pass | Pass | Pass |
| android-room-database | Pass | Pass | Pass |

All 10 sampled listings pass all three auditors. 10 of 34 listings sampled.

## Limitations

- Snapshot data, verified 2026-12-09: 5,774 combined installs across 34 indexed listings; 15 GitHub stars; MIT license; last pushed 2026-03-25. Counts drift over time.
- The table above shows only the 8 listings at or above 300 installs; the other 26 indexed listings range from 71 to 261 installs and are not shown.
- Each skill is duplicated in both skills/ (canonical) and .github/skills/ (generated mirror); edit the canonical copy to avoid the mirror overwriting your changes.
- Security verdicts are sampled on 10 of 34 listings; re-check the security pages on skills.sh before production use.

## Related

- [Android Testing Skills - Compose, ADB and JUnit](/hermes/skills/catalog/skydoves-android-testing-skills-setup)
- [RCosteira Android Skills - Android Engineering Suite Setup](/hermes/skills/catalog/rcosteira-android-skills-setup)
- [KMP Agent Skills - Kotlin Multiplatform Setup](/hermes/skills/catalog/kmp-agent-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use scripts/install.sh with the --agent flag to install all skills for your agent surface in one command.
- Route by symptom: foundations for language and build, UI for Compose, data-platform for storage and networking, and legacy-rescue for old apps.
- Run the modernization scanner first on any old project; it hands off to the specialized upgrade skills.
- Keep your edits in skills/ only, since .github/skills/ is a generated mirror.
- The example apps under examples/ are ready build targets for testing skills against real code.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
