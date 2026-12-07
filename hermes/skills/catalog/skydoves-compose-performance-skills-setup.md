---
title: "Compose Performance Skills - Jetpack Compose Perf Setup"
description: "skydoves/compose-performance-skills: 4,751 installs across 26 listings; a Compose performance suite for stability, recomposition and lazy layouts."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/skydoves-compose-performance-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-06"
tags: ["hermes skill", "agent skill", "skill setup", "jetpack compose", "android", "performance"]
---

# Compose Performance Skills - Setup Guide

**Source:** [skydoves/compose-performance-skills](https://www.skills.sh/skydoves/compose-performance-skills) via skills.sh - 4.8K combined installs across 26 indexed listings; first seen 2026-12-06 (evening sweep).

**GitHub:** [skydoves/compose-performance-skills](https://github.com/skydoves/compose-performance-skills), 537 stars, Apache-2.0 license, branch main, last pushed 2026-06-16, not archived. Each skill is one SKILL.md inside a category folder (stability, recomposition, lists, modifiers, side-effects, measurement, build, audit, hot-reload).

**Category:** Android and Jetpack Compose Performance Skills - stability, recomposition, lazy layouts, modifiers, side effects, baseline profiles, R8 and hot reload.

**Quality Tier:** 🟢 Green - every sampled cell is Pass across the three scanners.

compose-performance-skills is a curated library of 26 agent skills from skydoves (Jaewoong Eum) focused on a single axis: Jetpack Compose performance. The suite covers stability, recomposition, lazy layouts, custom modifiers, side effects, baseline profiles, R8, and hot reload with Compose HotSwan, plus the measurement loop that ties them together. Each skill is grounded in primary sources (Android Developers documentation, the Compose compiler, skydoves OSS libraries) and pins every API reference to a version.

The skills follow the open Agent Skills standard (SKILL.md format). One orchestrator skill, auditing-compose-performance, sequences the focused skills through a Measure-Diagnose-Fix-Verify loop and writes a report with before and after Macrobenchmark numbers. Skills are grouped under nine category folders, and INDEX.md maps symptoms to the skill that handles them.

## Installation

The skills are nested under category folders, so a plain clone into ~/.claude/skills does not surface them. The bundled install script clones once and symlinks each skill folder into place:

```bash
git clone https://github.com/skydoves/compose-performance-skills.git \
  ~/.claude/skills-sources/compose-performance-skills

~/.claude/skills-sources/compose-performance-skills/scripts/install-skills.sh
```

The script is idempotent and accepts a custom target directory:

```bash
./scripts/install-skills.sh /path/to/agent/skills      # custom target
./scripts/install-skills.sh --uninstall                # remove the symlinks
```

For Android Studio Agent mode or Gemini, target the project's agent skills directory:

```bash
cd <your-android-project>
git clone https://github.com/skydoves/compose-performance-skills.git \
  .compose-performance-skills-source

./.compose-performance-skills-source/scripts/install-skills.sh .agent/skills
```

The Android CLI manages only Google's first-party skill catalog, so this repo is loaded from project-local directories rather than installed through `android skills add`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| generating-baseline-profiles | 217 | Generate and measure Compose Baseline Profiles with the AGP 8.2+ generator module and Macrobenchmark harness. |
| auditing-compose-performance | 212 | Run an end-to-end Compose performance audit and write a report with before and after benchmark numbers. |
| optimizing-lazy-layouts | 209 | Fix LazyColumn, LazyRow and LazyVerticalGrid jank with stable keys, contentType and animateItem(). |
| deferring-state-reads | 206 | Push hot state reads out of Composition into Layout or Draw with lambda-based modifiers. |
| tracing-recompositions-at-runtime | 203 | Instrument composables with @TraceRecomposition to print per-recomposition diffs to logcat. |
| diagnosing-compose-stability | 202 | Enable and read Compose Compiler Reports (classes.txt, composables.txt) to find unstable parameters. |
| collecting-flows-safely | 199 | Migrate to collectAsStateWithLifecycle and stop chatty flows invalidating the UI per emission. |
| stabilizing-compose-types | 197 | Fix unstable types with val fields, @Immutable/@Stable, or stabilityConfigurationFiles. |

The remaining 18 indexed listings range from 3 to 191 installs.

## Why This Matters for Hermes Agents

Compose performance problems are notoriously hard to debug without operational knowledge: an unstable parameter can recompose an entire subtree, and the tooling to see it is spread across compiler reports, Layout Inspector and third-party analyzers. This suite gives an agent that knowledge as a set of discrete, citable skills, each with trigger vocabulary and a numbered workflow. The orchestrator skill is the entry point for a perf sprint: it sequences measurement, diagnosis, fix and verification so the agent does not have to infer the path. The measurement skills enforce the discipline that matters most, which is measuring in release plus R8 plus a real device, because debug builds lie. For a team that ships Compose, the value is a citation trail back to primary sources plus a Verification checklist in every skill, so an agent can both fix a jank and prove the fix worked.

## Usage

| You say | What happens |
|---|---|
| "My LazyColumn drops frames on scroll" | optimizing-lazy-layouts fixes item keys, contentType and animateItem() issues. |
| "Why does this composable recompose?" | diagnosing-compose-stability enables compiler reports and reads unstable parameters. |
| "Trace recompositions at runtime" | tracing-recompositions-at-runtime instruments composables with @TraceRecomposition. |
| "Set up a release performance gate" | generating-baseline-profiles builds Baseline Profiles and measures with Macrobenchmark. |
| "Stabilize this type" | stabilizing-compose-types fixes unstable types with @Immutable/@Stable or stability config. |
| "Run a full performance audit" | auditing-compose-performance sequences the focused skills and writes a report. |
| "Our flow drains battery" | collecting-flows-safely migrates to collectAsStateWithLifecycle. |

## Verification

```bash
# Confirm the symlinked skills are present
ls ~/.claude/skills/ | grep -E 'generating-baseline-profiles|diagnosing-compose-stability'
# Read one skill contract before installing
curl -s https://raw.githubusercontent.com/skydoves/compose-performance-skills/main/measurement/generating-baseline-profiles/SKILL.md | head -n 12
```

## Security

skills.sh verdicts for sampled skills (verified Dec 6, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| generating-baseline-profiles | Pass | Pass | Pass |
| auditing-compose-performance | Pass | Pass | Pass |
| optimizing-lazy-layouts | Pass | Pass | Pass |
| deferring-state-reads | Pass | Pass | Pass |
| tracing-recompositions-at-runtime | Pass | Pass | Pass |
| diagnosing-compose-stability | Pass | Pass | Pass |
| collecting-flows-safely | Pass | Pass | Pass |
| stabilizing-compose-types | Pass | Pass | Pass |
| choosing-derivedstateof | Pass | Pass | Pass |
| using-efficient-effects | Pass | Pass | Pass |
| debugging-recompositions | Pass | Pass | Pass |
| ordering-modifier-chains | Pass | Pass | Pass |
| testing-compose-in-release-mode | Pass | Pass | Pass |
| using-strong-skipping-correctly | Pass | Pass | Pass |
| migrating-to-modifier-node | Pass | Pass | Pass |
| avoiding-subcomposition-pitfalls | Pass | Pass | Pass |
| configuring-lazy-prefetch | Pass | Pass | Pass |
| understanding-stability-inference | Pass | Pass | Pass |
| preserving-state-across-reloads | Pass | Pass | Pass |
| visualizing-recomposition-cascades | Pass | Pass | Pass |

Of the 60 sampled cells, 60 are Pass, 0 are Warn, and 0 are Fail.

## Limitations

- Snapshot data, verified 2026-12-06: 4,751 combined installs across 26 indexed listings; 537 GitHub stars; Apache-2.0 license; last pushed 2026-06-16. Counts drift over time.
- The nested category layout means a plain git clone does not surface skills to Claude Code; the bundled install-skills.sh script is required.
- Android Studio Agent mode and Gemini integration are not independently verified by the author.
- Compose Multiplatform targets (iOS, Desktop, Web) are not validated; only Android is covered.
- Verification steps assume a working Compose toolchain and, for measurement, a release build with R8 on a real device.
- The skills.sh security scanners sampled 20 of the 26 listings; the other 6 carry no verdict.

## Related

- [RCosteira Android Skills - Android Engineering Suite Setup](/hermes/skills/catalog/rcosteira-android-skills-setup)
- [Chris Banes Skills - Compose and Kotlin Suite](/hermes/skills/catalog/chrisbanes-skills-setup)
- [PStack Skills - Engineering Discipline Suite Setup](/hermes/skills/catalog/pstack-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with auditing-compose-performance when the symptom is broad; it sequences the focused skills and produces a written report.
- Always measure in release plus R8 plus a real device; debug builds lie.
- Treat skippability as a diagnostic, not a KPI; do not chase 100 percent skippable.
- Collect Flow parameters in a ViewModel or with collectAsStateWithLifecycle; do not pass Flow down through composables.
- Keep the source clone in place so updates are a single git pull.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
