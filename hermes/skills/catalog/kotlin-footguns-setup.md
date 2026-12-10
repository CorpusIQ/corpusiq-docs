---
title: "Kotlin Footguns - Agent Skills for KMP and Desktop JVM"
description: "maxrave-dev/kotlin-footguns: 3.6K combined installs across 96 indexed listings; skills mapping Kotlin, Compose Multiplatform and desktop JVM footguns."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kotlin-footguns-setup/"
robots: "index,follow"
last_updated: "2026-12-09"
tags: ["hermes skill", "agent skill", "skill setup", "kotlin", "compose multiplatform", "desktop jvm"]
---

# Kotlin Footguns - Setup Guide

**Source:** [maxrave-dev/kotlin-footguns](https://www.skills.sh/maxrave-dev/kotlin-footguns) via skills.sh - 3.6K combined installs across 96 indexed listings; surfaced in the December 9, 2026 sweep

**GitHub:** [maxrave-dev/kotlin-footguns](https://github.com/maxrave-dev/kotlin-footguns), 3,173 stars, GPL-3.0 license, branch main, last pushed 2026-10-29, not archived. Ten area skills plus a scanner live under skills/<name>/SKILL.md, each area an index of standalone trap files under references/; CATALOG.md indexes the whole set and scripts/build_index.py regenerates the indexes.

**Category:** Battle-tested Kotlin, Compose Multiplatform and desktop JVM footguns mined from a production music app.

**Quality Tier:** 🟢 Green. 30 Pass, 0 Warn, 0 Fail across 10 sampled skills.

kotlin-footguns maps the failure modes of Kotlin, Compose Multiplatform and the desktop JVM as 228 battle-tested traps, packaged as ten area skills plus a scanner. The lessons are mined from SimpMusic, a cross-platform music app in production since April 2023, not written from documentation. Each area skill is an index of its traps; each trap is a standalone markdown file the agent opens when the work in front of it matches.

Every trap follows one discipline: a frontmatter name and description, a short orientation, a dominant Traps section listing concrete failure modes and fixes, and a Verifying it section of commands to run against your own tree. The set is deliberately service-neutral, so the lessons transfer across whichever API or library an agent is consuming.

## Installation

As a Claude Code plugin (all eleven skills, read-only):

```bash
/plugin marketplace add maxrave-dev/kotlin-footguns
/plugin install kotlin-footguns@maxrave
```

Updates arrive with `/plugin marketplace update maxrave`.

Any agent, as editable files:

```bash
npx skills@latest add maxrave-dev/kotlin-footguns
```

The installer lets you pick which of the eleven skills to take and which agents to install them for. Files land as ordinary markdown you own; pull newer versions with `npx skills update`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| media-playback-footguns | 284 | Media player traps on Media3/ExoPlayer and desktop engines: crossfade, audio focus, fades, loudness, DSP, queues, shuffle, position restore and service lifecycle. |
| compose-visuals-footguns | 269 | Compose look-and-feel traps: theme and colour tokens, gradients and scrims, shimmer, glass and particle effects, animation, image loading and charts. |
| state-and-background-footguns | 266 | Reactive state and background-work traps: StateFlow conflation, flatMapLatest, job lifecycles, ViewModel bases, WorkManager, backups and Glance widgets. |
| compose-screens-footguns | 265 | Compose screen and interaction traps: navigation, adaptive layout, window insets, pagers, toolbars, sheets, list drag and selection, sliders and settings UI. |
| data-layer-footguns | 263 | Room/SQLite, DataStore and repository traps: migrations, NOT IN with NULLs, LIKE escaping, delete order, local-time bucketing, caching and paging. |
| footgun-scan | 260 | Scan a Kotlin or Compose Multiplatform diff for 32 known footgun shapes and open the matching trap to confirm or dismiss each hit. |
| kmp-architecture-footguns | 258 | Kotlin Multiplatform structure and language traps: module splits, expect/actual, Koin and ViewModel scoping, version catalogs and erased overloads. |
| desktop-and-build-footguns | 256 | Desktop JVM and build traps: JNA natives, bundling, memory, packaging, code signing, R8, deep links, Gradle and CI releases. |
| remote-api-footguns | 255 | Remote API traps in Kotlin Multiplatform: Ktor clients, defensive parsing, auth callbacks, retry backoff, downloads, websockets and clock sync. |
| engineering-method-footguns | 252 | Debugging-method traps: run the discriminating experiment first, read build logs bottom-up, and audit shared handles before removing a feature. |
| webview-footguns | 229 | WebView on low-RAM and provider-less devices: startup, renderer death, AndroidView lifecycle and cookies. |

The remaining 85 indexed listings range from 9 to 11 installs.

## Why This Matters for Hermes Agents

These skills turn years of production debugging into a lookup table an agent can consult before it writes code. The ten-area split keeps the context cost low: eleven short descriptions sit in the agent's context on every turn, an area index loads when the work touches that area, and a trap file loads only when it applies. The README documents why the split exists: 224 per-trap descriptions came to about 124,000 characters, so granular skills crowded out everything else within Claude Code's listing budget. The footgun-scan skill turns the corpus into an executable check that matches 32 patterns against a diff and opens the matching trap for each hit, usable as a pre-commit or CI step. The evals/ directory shows the measurable payoff: with the plugin, twelve trap questions passed in every run and the agent opened the right file; without it, the agent averaged 0.56. For an agent builder, this is a working template for a self-routing, context-budgeted skill suite whose value is verified rather than claimed.

## Usage

| You say | What happens |
|---|---|
| Check my uncommitted Kotlin changes for footguns | footgun-scan matches known trap shapes against the diff, marks each hit likely or look, and opens the matching trap for confirmation. |
| My Room migration deleted rows it should not have | data-layer-footguns opens the migration traps and the verifying commands to reproduce the failure on your own tree. |
| The crossfade stutters when a track changes | media-playback-footguns walks the crossfade, queue and audio-focus traps and their fixes. |
| My desktop build fails only on Windows | desktop-and-build-footguns covers packaging, code signing, JNA natives and CI release traps. |
| The API call succeeds but the data never lands | remote-api-footguns covers OK responses that dropped your data, defensive parsing and retry backoff. |
| My layout pops when the keyboard opens | compose-screens-footguns covers window insets, adaptive layout and one-shot effects. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/maxrave-dev/kotlin-footguns/main/skills/media-playback-footguns/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/maxrave-dev/kotlin-footguns/main/skills/footgun-scan/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/maxrave-dev/kotlin-footguns
```

Both SKILL.md paths and the skills.sh source page resolve (all three return 200).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-09) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| media-playback-footguns | Pass | Pass | Pass |
| compose-visuals-footguns | Pass | Pass | Pass |
| state-and-background-footguns | Pass | Pass | Pass |
| compose-screens-footguns | Pass | Pass | Pass |
| data-layer-footguns | Pass | Pass | Pass |
| footgun-scan | Pass | Pass | Pass |
| kmp-architecture-footguns | Pass | Pass | Pass |
| desktop-and-build-footguns | Pass | Pass | Pass |
| remote-api-footguns | Pass | Pass | Pass |
| engineering-method-footguns | Pass | Pass | Pass |

All 10 sampled skills pass all three auditors. 10 of 96 listings sampled.

## Limitations

- Snapshot data, verified 2026-12-09: 3,626 combined installs across 96 indexed listings; 3,173 GitHub stars; GPL-3.0 license; last pushed 2026-10-29. Counts drift over time.
- The repository is GPL-3.0 licensed; skills you copy into your own project inherit the copyleft terms, so review them before folding any trap into a proprietary codebase. One trap, custom-shuffle-order, adapts a design from Auxio's GPL-3.0 shuffle implementation.
- The trap corpus is service-neutral by design; it teaches architecture and failure modes, not the mechanics of any specific third-party service.
- The footgun-scan skill matches 32 patterns; a hit is likely or look, never a verdict, so each hit still needs a human or agent review against the named trap.
- Security verdicts are sampled on 10 of 96 listings; re-check the security pages on skills.sh before production use.

## Related

- [RCosteira Android Skills - Android Engineering Suite Setup](/hermes/skills/catalog/rcosteira-android-skills-setup)
- [KMP Agent Skills - Kotlin Multiplatform Setup](/hermes/skills/catalog/kmp-agent-skills-setup)
- [Android Testing Skills - Compose, ADB and JUnit](/hermes/skills/catalog/skydoves-android-testing-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install as a Claude Code plugin to get all eleven skills as one managed, read-only bundle that updates with the repository.
- Let footgun-scan run before every commit; it is the cheapest way to catch a known footgun shape while the change is still fresh.
- Open the area index before the trap files: the index lists every trap with the symptom that should send an agent to it, which keeps context usage low.
- Run `python3 scripts/build_index.py` after editing or adding a trap; it regenerates indexes and fails on unlisted, duplicated or missing files.
- Keep a copy of CATALOG.md handy for humans; the whole trap index reads as an engineering reference without any agent at all.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
