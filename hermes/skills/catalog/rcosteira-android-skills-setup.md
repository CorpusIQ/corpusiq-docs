---
title: "RCosteira Android Skills - Android Engineering Suite Setup"
description: "rcosteira79/android-skills: 4,090 combined installs across 23 indexed listings, Android and KMP development skills for Claude Code, Codex, and Copilot CLI."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rcosteira-android-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "android", "kotlin multiplatform", "compose"]
---

# RCosteira Android Skills - Setup Guide

**Source:** [rcosteira79/android-skills](https://www.skills.sh/rcosteira79/android-skills) via skills.sh - 4,090 combined installs across 23 indexed listings; first seen 2026-12-05 (morning sweep).

**GitHub:** [rcosteira79/android-skills](https://github.com/rcosteira79/android-skills), 185 stars, MIT license, branch main, last pushed 2026-11-10, not archived. 21 SKILL.md files under `plugins/android-skills/skills/<name>/` in a 51-file tree.

**Category:** Android Skills - Claude Code skills for Android and Kotlin Multiplatform development.

**Quality Tier:** 🟡 Yellow - 20 sampled skills: 59 Pass, 1 Warn, 0 Fail. Snyk returned a Warn on android-debugging.

rcosteira79/android-skills is a Claude Code, Codex, and Copilot CLI plugin that bundles 21 Android and Kotlin Multiplatform development skills covering architecture, Compose, coroutines, flows, networking, persistence, dependency injection, testing, debugging, and Gradle. Each SKILL.md is plain, self-contained Markdown, so the collection also works outside the plugin format in any editor that supports custom instructions.

Skills are invoked automatically based on context - working on Compose code activates the compose skill, a coroutine bug pulls in kotlin-coroutines, and so on. The collection spans foundation and architecture (android-dev, modularization, android-data-layer), UI (compose, android-ux, coil-compose), async Kotlin (kotlin-coroutines, kotlin-flows), networking (android-retrofit, kmp-ktor), persistence (datastore, paging), dependency injection (koin), multiplatform (kmp-boundaries), build and Gradle (android-gradle-logic, gradle-build-performance), testing and debugging (android-testing, android-debugging), and platform APIs, source access, and migration (pdf-annotations, android-source-search, rxjava-migration).

## Installation

```bash
# Claude Code: add the marketplace, then install the plugin
/plugin marketplace add rcosteira79/android-skills
/plugin install android-skills@android-skills

# Codex: register the marketplace, then add the plugin
codex plugin marketplace add rcosteira79/android-skills
codex plugin add android-skills@android-skills

# Copilot CLI: install the plugin directly
copilot plugin install rcosteira79/android-skills

# Manual: copy the skill directories into any agent skills folder
git clone https://github.com/rcosteira79/android-skills.git
cp -r android-skills/plugins/android-skills/skills/* ~/.claude/skills/
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| android-ux | 238 | Material Design 3 UX principles for Android UI: touch targets, spacing, navigation, accessibility, animation timing, and an M3 compliance audit scoring screens across 10 categories. |
| android-debugging | 234 | Debug Android and KMP issues: crashes, ANRs, performance regressions, obfuscated release stack traces, wrong on-screen UI state, or a bad value crossing layers. |
| kotlin-flows | 217 | Flow, StateFlow, SharedFlow, and Channel: cold vs hot stream decisions, operator chains, lifecycle-safe collection, UI state, callback bridging, and Channel migration. |
| android-dev | 216 | The baseline for all Android and KMP work: house defaults, routing to the specialized skills, and the baseline rules that are easy to get wrong. |
| kotlin-coroutines | 216 | Coroutine code in Kotlin: dispatcher selection, scope management, structured concurrency, cancellation, exception handling, and async patterns. |
| compose | 215 | Compose and Compose Multiplatform expert guidance: state management, composition, animations, navigation, performance, and design-to-code workflows. |
| android-data-layer | 203 | Data layer implementation: the repository-as-error-boundary pattern, sealed DataError, Result placement, and Room in commonMain. |
| gradle-build-performance | 203 | Diagnose slow Android/Gradle builds: build scans, configuration cache, kapt-to-KSP migration, cache misses, and CI/CD build times. |
| android-testing | 199 | Test-first Android/KMP testing: RED-GREEN-REFACTOR plus Compose-test dispatching, semantics-first selectors, and test-clock vs wall-clock traps. |
| android-gradle-logic | 198 | Android Gradle build logic: convention plugins, composite builds, version catalogs, and shared build configuration across modules. |
| android-source-search | 194 | Fetch Android source: AOSP platform internals (@hide APIs, framework classes) or AndroidX/Jetpack library source and samples. |
| kmp-ktor | 193 | Ktor client in KMP or Android: HttpClient configuration, per-platform engine selection, kotlinx.serialization, bearer auth with refresh, and MockEngine testing. |
| datastore | 189 | Jetpack DataStore for key-value preferences or small typed settings: Preferences vs Typed vs Room selection, error traps, and KMP factories. |
| android-retrofit | 187 | Retrofit setup: service interfaces, coroutines integration, OkHttp configuration, Hilt modules, and repository-layer error handling. |
| kmp-boundaries | 187 | Design Kotlin Multiplatform boundaries: expect/actual, common interfaces, or separate platform screens, plus platform services and source-set hierarchies. |
| coil-compose | 184 | Image loading in Compose with Coil 3: AsyncImage vs SubcomposeAsyncImage, ImageRequest config, placeholder/error states, and KMP setup. |

The remaining 7 indexed listings range from 2 to 177 installs.

## Why This Matters for Hermes Agents

For a Hermes agent this is a complete Android and Kotlin Multiplatform engineering layer in one install. rcosteira79/android-skills pulls in 21 skills, each a plain SKILL.md the agent can read directly, so the contract is visible before any code changes. android-dev is the entry point: it carries the house defaults for DI, async, JSON, images, networking, and module boundaries and routes to the specialized skills, so an agent does not have to remember which skill applies. The compose, kotlin-coroutines, and kotlin-flows skills cover the surfaces most Android agents get wrong, namely recomposition, structured concurrency, and one-shot event semantics. Networking and persistence are handled by android-retrofit, kmp-ktor, datastore, and paging, each carrying the trap documentation that prevents silent misconfiguration. The set needs no service credentials and configures no MCP servers, so activation is cheap to verify and companion tools are optional. Because every skill is self-contained Markdown, the same content adapts to any editor that supports custom instructions.

## Usage

| You say | What happens |
|---|---|
| "Implement this Compose screen" | compose supplies state management, navigation, animation, and performance guidance. |
| "Fix this coroutine bug" | kotlin-coroutines and kotlin-flows pull in scope, structured concurrency, and exception guidance. |
| "Set up Retrofit in my app" | android-retrofit provides service interfaces, coroutines integration, OkHttp, Hilt setup, and error handling. |
| "My Gradle build is slow" | gradle-build-performance diagnoses bottlenecks with build scans and configuration cache. |
| "Migrate this from RxJava" | rxjava-migration maps RxJava types and operators to coroutines, only on an explicit request. |
| "Fetch the AOSP source for this API" | android-source-search pulls platform internals and AndroidX/Jetpack library source. |
| "Design this Android screen" | android-ux applies Material Design 3 principles and runs an M3 compliance audit. |

## Verification

```bash
# Confirm a skill landed in the plugin skills directory
ls plugins/android-skills/skills/android-dev/SKILL.md

# Fetch the raw SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/rcosteira79/android-skills/main/plugins/android-skills/skills/android-dev/SKILL.md | head -n 5

# Confirm the tree the README describes
curl -s https://raw.githubusercontent.com/rcosteira79/android-skills/main/README.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| android-ux | Pass | Pass | Pass |
| android-debugging | Pass | Pass | Warn |
| kotlin-flows | Pass | Pass | Pass |
| android-dev | Pass | Pass | Pass |
| kotlin-coroutines | Pass | Pass | Pass |
| compose | Pass | Pass | Pass |
| android-data-layer | Pass | Pass | Pass |
| gradle-build-performance | Pass | Pass | Pass |
| android-testing | Pass | Pass | Pass |
| android-gradle-logic | Pass | Pass | Pass |
| android-source-search | Pass | Pass | Pass |
| kmp-ktor | Pass | Pass | Pass |
| datastore | Pass | Pass | Pass |
| android-retrofit | Pass | Pass | Pass |
| kmp-boundaries | Pass | Pass | Pass |
| coil-compose | Pass | Pass | Pass |
| koin | Pass | Pass | Pass |
| paging | Pass | Pass | Pass |
| rxjava-migration | Pass | Pass | Pass |
| modularization | Pass | Pass | Pass |

Of the 60 sampled cells, 59 are Pass, 1 is Warn, and 0 are Fail, so review android-debugging before enabling it.

## Limitations

- Snapshot data, verified 2026-12-05: 4,090 combined installs across 23 indexed listings; 185 GitHub stars; MIT license; last pushed 2026-11-10. Counts drift over time.
- The 23 indexed listings include two legacy entries, android-tdd (9 installs) and xml-to-compose-migration (2 installs), that no longer ship as SKILL.md files; the repo carries 21 SKILL.md files.
- Companion tools (android-source-explorer-mcp, jetbrains-index-mcp-plugin, and Google's android CLI) are optional and installed separately; the plugin does not configure MCP servers or require service credentials.
- android-debugging carries a Snyk Warn verdict, so vet it before production use.
- The compose skill is forked from aldefy/compose-skill and several other skills draw from external material, per the README attribution table.

## Related

- [Android Skills - Play Policy and App Quality Setup](/hermes/skills/catalog/android-skills-setup) - Google's official Android skills, a different publisher than this set.
- [Amethyst Skills - Kotlin & Compose Expertise Setup](/hermes/skills/catalog/amethyst-setup) - Kotlin and Compose expertise that overlaps this suite's UI guidance.
- [Argent Skills - Mobile Dev Agent Toolkit Setup](/hermes/skills/catalog/argent-mobile-agent-skills-setup) - a mobile development agent toolkit for comparison.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install once as a plugin so updates are picked up automatically when the version is bumped.
- Load android-dev as the baseline first, then let it route to the specialized skills such as compose, kotlin-flows, kmp-ktor, and android-retrofit.
- Keep the android-skills: namespace when referencing skills from a prompt, for example $android-skills:compose.
- Add the companion tools only if you need source navigation (android-source-explorer-mcp) or CLI shortcuts (Google's android CLI).
- Use one marketplace source at a time for the android-skills name; remove the old source before switching between GitHub and a local checkout.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
