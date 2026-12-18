---
title: "Claude Swift Engineering Skills - Swift and TCA Setup"
description: "johnrogers/claude-swift-engineering: 4.7K combined installs across 17 listings; Swift 6.2, SwiftUI, TCA and Apple platform skills plus four agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/johnrogers-claude-swift-engineering-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "swift", "swiftui", "ios", "tca"]
---

# Claude Swift Engineering Skills - Setup Guide

**Source:** [johnrogers/claude-swift-engineering](https://www.skills.sh/johnrogers/claude-swift-engineering) via skills.sh - 4.7K combined installs across 17 indexed listings; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 236 stars, MIT license, `main` branch, last pushed 2026-12-09, 17 skills at `plugins/swift-engineering/skills/<name>/SKILL.md` plus 4 agents and 2 commands (129 files).
**Category:** Swift / SwiftUI / iOS and macOS engineering
**Quality Tier:** 🟡 Yellow. 17 of 17 sampled skills, 3 scanners each: 50 Pass, 1 Warn, 0 Fail.

The swift-engineering plugin gives Claude Code current knowledge of Swift 6.2, SwiftUI, TCA (The Composable Architecture) and recent Apple platform APIs. It ships 17 skills plus four agents (swift-architect for feature planning, swift-test-creator, swift-code-reviewer and swift-modernizer) and two snapshot commands.

The suite is deliberately local-first and modern-Swift-only: SQLiteData and UserDefaults by default, Swift 6.2 with strict concurrency, and skills preferred over agents. Coverage spans concurrency, SwiftUI patterns and advanced layouts, iOS 26 and Liquid Glass, TCA, StoreKit 2, Foundation Models, GRDB, haptics, localization, diagnostics and networking.

## Installation

The README's native install is a Claude Code marketplace:

```text
/plugin marketplace add https://github.com/johnrogers/claude-swift-engineering
/plugin install swift-engineering
```

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add johnrogers/claude-swift-engineering
```

After edits, bump the version with `bash plugins/swift-engineering/scripts/bump-plugin-version.sh [patch|minor|major]`, which updates plugin.json, marketplace.json and the plugin README.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| swift-style | 1,570 | Swift code style conventions for consistent formatting, naming, organization and idiomatic patterns. |
| ios-hig | 273 | Apple Human Interface Guidelines for iOS: accessibility, interaction, visual design, privacy and permissions. |
| swiftui-patterns | 263 | iOS 17+ SwiftUI patterns: @Observable, MVVM, NavigationStack, UIKit interop and async operations. |
| ios-26-platform | 248 | iOS 26 features (Liquid Glass, new SwiftUI APIs, Chart3D) with backward compatibility for iOS 17/18. |
| swift-testing | 233 | Swift Testing (@Test, #expect, #require) with XCTest migration and parameterized tests. |
| composable-architecture | 232 | TCA: reducers, stores, effects, navigation and testing with @Reducer, Store and TestStore. |
| sqlite-data | 192 | SQLiteData library (@Table, @FetchAll, @FetchOne) for persistence, queries, migrations and CloudKit sync. |
| haptics | 189 | Haptic feedback via UIFeedbackGenerator and CHHapticEngine for confirmations, errors and custom patterns. |
| modern-swift | 184 | Async/await, strict concurrency, Sendable, actors and Task/TaskGroup migration. |
| grdb | 174 | Raw SQL with GRDB: joins, window functions, ValueObservation and type-safe queries. |
| swiftui-advanced | 169 | Gesture composition, adaptive layouts (ViewThatFits, AnyLayout) and MVVM vs TCA architecture choices. |
| swift-diagnostics | 167 | Debugging NavigationStack, build failures and memory issues with systematic workflows. |
| swift-networking | 166 | Network.framework (NWConnection) for UDP/TCP, connection debugging and iOS 26 networking. |
| storekit | 160 | StoreKit 2 in-app purchases, subscriptions and transactions with a testing-first workflow. |
| localization | 158 | Internationalization with Xcode String Catalogs, pluralization and right-to-left layout. |
| foundation-models | 156 | On-device AI with Apple Foundation Models (iOS 26+) and @Generable structured output. |

The remaining 1 indexed listing, generating-swift-package-docs (122 installs), generates on-demand API documentation for Swift package dependencies.

## Why This Matters for Hermes Agents

Swift changes fast: Swift 6 strict concurrency, the Observation framework, TCA and yearly OS releases each carry footguns that a generalist model gets wrong. This suite ships that knowledge as reference files per topic, so an agent can cite the current API instead of recalling a stale one.

The split between skills and agents is instructive: skills load in the main session for implementation, while agents get spun up only where a separate context helps (planning, review, modernization). That keeps implementation latency low and reserves subagent context for jobs that actually need it.

Each skill's references directory is the real value: composable-architecture alone carries a dozen reference files covering reducers, effects, navigation, shared state and testing. For a builder authoring skills, this is a clean pattern to copy: keep SKILL.md as a thin trigger and decision tree, and push the depth into topic files the agent loads on demand.

## Usage

| You say | What happens |
|---|---|
| "Build a feature with TCA" | composable-architecture loads reducer, effect, navigation and TestStore patterns. |
| "Review this Swift code" | The swift-code-reviewer agent reviews against style, HIG and concurrency conventions. |
| "Migrate this class to Swift 6 concurrency" | modern-swift guides Sendable fixes, actor isolation and Task migration. |
| "Add haptic feedback to this button" | haptics provides UIFeedbackGenerator and Core Haptics patterns. |
| "Debug why this NavigationStack pops unexpectedly" | swift-diagnostics walks the systematic NavigationStack debugging workflow. |
| "Set up in-app purchases" | storekit covers StoreKit 2 products, subscriptions and a .storekit testing-first workflow. |
| "Make this app work in Arabic" | localization covers String Catalogs, pluralization and right-to-left layout. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/johnrogers/claude-swift-engineering/main/plugins/swift-engineering/skills/swift-style/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/johnrogers/claude-swift-engineering/main/plugins/swift-engineering/skills/composable-architecture/SKILL.md | head -12
```

After installing, confirm the plugin landed with `claude plugin list`, and check that plugins/swift-engineering/skills/ contains the expected skill directories.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| swift-style | Pass | Pass | Pass |
| ios-hig | Pass | Pass | Pass |
| swiftui-patterns | Pass | Pass | Pass |
| ios-26-platform | Pass | Pass | Pass |
| swift-testing | Pass | Pass | Pass |
| composable-architecture | Pass | Pass | Pass |
| sqlite-data | Pass | Pass | Pass |
| haptics | Pass | Pass | Pass |
| modern-swift | Pass | Pass | Pass |
| grdb | Pass | Pass | Warn |
| swiftui-advanced | Pass | Pass | Pass |
| swift-diagnostics | Pass | Pass | Pass |
| swift-networking | Pass | Pass | Pass |
| storekit | Pass | Pass | Pass |
| localization | Pass | Pass | Pass |
| foundation-models | Pass | Pass | Pass |
| generating-swift-package-docs | Pass | Pass | Pass |

The sample covers all 17 indexed listings. Every skill passes the Gen Agent Trust Hub and Socket; sixteen pass Snyk and one (grdb) carries a Snyk Warn. No Fails across the sample.

## Limitations

- Snapshot data, verified 2026-12-17: 4,656 combined installs across 17 indexed listings; 236 GitHub stars; MIT license; last pushed 2026-12-09. Counts drift over time.
- The plugin is built for Claude Code; other SKILL.md-capable agents can read the skill layer, but the marketplace and plugin.json wiring is Claude Code specific.
- One listing, generating-swift-package-docs (122 installs), sits below the table cutoff and depends on two bundled Python scripts.
- The suite targets iOS 26+ and Swift 6.2, so several skills are less useful for older toolchains.
- The principles are opinionated (local-first, modern Swift only); the skills steer an agent away from SwiftData/Core Data and deprecated APIs.

## Related

- [SwiftUI Skills - Apple Xcode Guidance for Agents Setup](/hermes/skills/catalog/ameyalambat-swiftui-skills-setup)
- [Apple Accessibility Skills - SwiftUI and AppKit Audit Setup](/hermes/skills/catalog/rgmez-apple-accessibility-skills-setup)
- [Swift Architecture Skill - Eight Pattern Playbook Setup](/hermes/skills/catalog/swift-architecture-skill-setup)
- [SwiftUI Design Skill - Anti-AI Slop Design Setup](/hermes/skills/catalog/wholiver-swiftui-design-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the agents for planning and review only; implementation belongs in the main session with skills loaded.
- Read the references files per skill (composable-architecture and sqlite-data each ship a dozen) before trusting the model's API memory.
- Snapshot and restore agent state with the snapshot and restore-snapshot commands when switching between tasks.
- Run bump-plugin-version.sh after any skill edit so plugin.json, marketplace.json and the README stay in sync.
- Stick to SQLiteData and UserDefaults as defaults to match the suite's local-first principle.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
