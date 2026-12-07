---
title: "Android Testing Skills - Compose, ADB and JUnit"
description: "skydoves/android-testing-skills: 5.7K combined installs across 54 listings; Android testing skills for Compose UI, JVM unit tests and ADB."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/skydoves-android-testing-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "android", "jetpack compose", "testing"]
---

# Android Testing Skills - Setup Guide

**Source:** [skydoves/android-testing-skills](https://www.skills.sh/skydoves/android-testing-skills) via skills.sh - 5.7K combined installs across 54 indexed listings; first seen December 7, 2026 (Dec 7 morning sweep)

**GitHub:** [skydoves/android-testing-skills](https://github.com/skydoves/android-testing-skills), 357 stars, Apache-2.0 license, branch main, last pushed 2026-05-25, not archived. Skills live under `<set>/<category>/<slug>/SKILL.md` across seven sets (compose, fundamentals, kotlin, jvm-tests, instrumentation, platform, adb), flattened by `scripts/install-skills.sh`.

**Category:** Android Testing Agent Skills - Jetpack Compose UI testing, JVM unit tests, on-device instrumentation and ADB-driven E2E.

**Quality Tier:** 🟢 Green - all three scanners pass on every sampled skill.

android-testing-skills is a 54-skill library from skydoves (Jaewoong Eum) covering the full Android testing surface, from unit-test fundamentals to ADB-driven E2E. It spans seven sets: Jetpack Compose UI testing (finders, semantics matchers, assertions, gesture and key injection, the test clock, idling resources, state restoration, Espresso interop, accessibility checks), fundamentals (the testing pyramid, test doubles, Given-When-Then strategies), Kotlin-native `kotlin.test`, JVM unit tests (JUnit4, Mockito, MockK, kotlinx-coroutines-test, Turbine, Robolectric), on-device instrumentation (AndroidJUnit4, ActivityScenario, FragmentScenario, Espresso, UiAutomator, Gradle Managed Devices), the deprecated `android.test.*` migration path, and ADB as the device-control surface for CI. Every API claim is grounded in an `androidx/` file path or an authoritative external doc.

The skills are written for AI coding agents but read fine for humans, with terse, imperative SKILL.md bodies and a Verification checklist in each. The author intends them as a catalog to pick from, not an all-at-once install; most projects use a handful at a time.

## Installation

The skills are nested under `<set>/<category>/`, so a plain clone into `~/.claude/skills` does not surface them. The bundled install script symlinks each skill folder by slug into a flat target directory:

```bash
git clone https://github.com/skydoves/android-testing-skills.git \
  ~/.claude/skills-sources/android-testing-skills

~/.claude/skills-sources/android-testing-skills/scripts/install-skills.sh
```

The script is idempotent and accepts a custom target or uninstall:

```bash
~/.claude/skills-sources/android-testing-skills/scripts/install-skills.sh /path/to/agent/skills
~/.claude/skills-sources/android-testing-skills/scripts/install-skills.sh --uninstall
```

For Android Studio Agent mode or Gemini, target the project's agent skills directory:

```bash
cd <your-android-project>
git clone https://github.com/skydoves/android-testing-skills.git \
  .android-testing-skills-source

./.android-testing-skills-source/scripts/install-skills.sh .agent/skills
```

The Android CLI manages only Google's first-party catalog, so this repo is loaded via the install script rather than `android skills add`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| testing-animations-deterministically | 185 | Non-flaky Compose animation tests with mainClock.autoAdvance = false and manual frame stepping. |
| extracting-logs-with-logcat | 148 | Read device logs via adb logcat: buffers, filters, priority ladders and JSON format. |
| capturing-screenshots-and-screenrecord | 133 | Capture screencap PNGs and screenrecord videos, plus capture-on-failure. |
| testing-coroutines-with-runtest | 128 | Test suspend functions with kotlinx-coroutines-test runTest and virtual time. |
| installing-and-managing-apps | 126 | Install, uninstall, list, inspect and reset apps via adb install and pm. |
| running-instrumented-tests-via-adb | 125 | Run instrumented tests via adb shell am instrument -w -r. |
| testing-flows-with-turbine | 122 | Assert Flow emissions with Cash App Turbine. |
| connecting-over-wifi | 120 | Connect ADB wirelessly via adb pair and adb connect. |
| mocking-with-mockk | 117 | Wire MockK into JVM unit tests, including coroutine and object mocking. |
| injecting-input-and-state | 117 | Drive a device over ADB: taps, swipes, text, key events and display state. |
| structuring-a-compose-test | 116 | Structure a Compose UI test class the androidx way: rule, Test-Find-Assert flow. |
| scripting-adb-for-ci | 115 | Wire adb into CI: exit codes, parallel fan-out and port forwarding. |
| using-robolectric-correctly | 111 | Run Android-aware unit tests on the JVM with the right Robolectric runner and config. |
| connecting-to-devices | 111 | Attach USB devices or emulators to ADB and disambiguate among transports. |
| configuring-junit4-on-android | 111 | Stand up a JUnit4 JVM test suite on an Android module. |
| enabling-accessibility-checks | 110 | Enable Espresso AccessibilityValidator against the Compose semantics tree. |

The remaining 38 indexed listings range from 92 to 108 installs.

## Why This Matters for Hermes Agents

Android testing failures are usually rooted in environment and timing, not logic: an animation test flakes because the clock auto-advances, an `am instrument` exit code lies because `-w` was omitted, and a forced clone into the skills directory silently loads nothing because the loader needs a flat layout. This suite encodes those hard-won rules as discrete skills with RIGHT and WRONG snippet pairs, so an agent follows a known-good recipe instead of rediscovering the pitfall. The cross-cutting editorial position is exactly what a builder wants an agent to internalize: tag from production and find by tag, default `useUnmergedTree = false`, funnel state mutations through `runOnIdle` or `runOnUiThread`, and treat `Thread.sleep` as a smell. For a team shipping Compose, the value is a citation trail back to androidx source plus a Verification checklist in every skill, so an agent can both fix a flaky test and prove the fix.

## Usage

| You say | What happens |
|---|---|
| "My animation test is flaky on CI" | testing-animations-deterministically sets mainClock.autoAdvance = false and steps frames by hand. |
| "Run instrumented tests from CI" | scripting-adb-for-ci and running-instrumented-tests-via-adb wire adb with correct exit codes. |
| "Stand up a JVM test suite for this module" | configuring-junit4-on-android sets the dependency matrix, then mocking and coroutine skills chain in. |
| "Capture the screen on test failure" | capturing-screenshots-and-screenrecord grabs a screencap plus logcat on failure. |
| "Mock a suspend function" | mocking-with-mockk wires MockK with coroutine and object mocking. |
| "Add accessibility checks" | enabling-accessibility-checks turns on the Espresso AccessibilityValidator. |

## Verification

```bash
# Confirm the symlinked skills are present
ls ~/.claude/skills/ | grep -E 'testing-animations-deterministically|extracting-logs-with-logcat'
# Read a skill contract before installing
curl -fsSL https://raw.githubusercontent.com/skydoves/android-testing-skills/main/compose/synchronization/testing-animations-deterministically/SKILL.md | head -n 12
```

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| testing-animations-deterministically | Pass | Pass | Pass |
| extracting-logs-with-logcat | Pass | Pass | Pass |
| capturing-screenshots-and-screenrecord | Pass | Pass | Pass |
| testing-coroutines-with-runtest | Pass | Pass | Pass |
| installing-and-managing-apps | Pass | Pass | Pass |
| running-instrumented-tests-via-adb | Pass | Pass | Pass |
| testing-flows-with-turbine | Pass | Pass | Pass |
| connecting-over-wifi | Pass | Pass | Pass |

## Limitations

- Snapshot data, verified December 7, 2026: 5,721 combined installs across 54 indexed listings; 357 GitHub stars; Apache-2.0 license; last pushed 2026-05-25. Counts drift over time.
- Only 8 of 54 listings carry a skills.sh security verdict; the other 46 are unscanned.
- The nested layout means a plain git clone does not surface skills; the install-skills.sh symlink step is required and must be re-run after every pull.
- Android Studio Agent mode and Gemini integration are not independently verified by the author.
- Compose Multiplatform targets (iOS, Desktop, Web) are out of scope and not validated; only Android is covered.

## Related

- [Compose Performance Skills - Jetpack Compose Perf Setup](/hermes/skills/catalog/skydoves-compose-performance-skills-setup)
- [Awesome Android Agent Skills - Compose and Kotlin Setup](/hermes/skills/catalog/awesome-android-agent-skills-setup)
- [Kotlin Agent Skills - JetBrains JVM Guidance](/hermes/skills/catalog/kotlin-agent-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pull only the set your project tests; the author intends this as a pick-from catalog, not an all-in install.
- Re-run install-skills.sh after every git pull, since new skills only become discoverable once their slugs are symlinked.
- Treat Thread.sleep in a test as a smell; the animation and synchronization skills give the clock-based replacement.
- Always use -w with am instrument; without it the exit code is meaningless and CI passes broken tests.
- Keep the source clone in place so updates are a single git pull plus the install script.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
