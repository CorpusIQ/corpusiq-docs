---
title: "Patrol - Flutter E2E Testing Skills Setup"
description: "leancodepl/patrol: 1.3K combined installs across 9 listings; agent skills for writing and architecting Flutter end-to-end tests with Patrol."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/leancodepl-patrol-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "flutter", "testing", "e2e"]
---

# Patrol - Setup Guide

**Source:** [leancodepl/patrol](https://www.skills.sh/leancodepl/patrol) via skills.sh - 1.3K combined installs across 9 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 1,469 stars, Apache-2.0 license, `master` branch, last pushed 2026-12-23, skills under `skills/<name>/SKILL.md` and `.agents/skills/<name>/SKILL.md`, 1,290 files.
**Category:** Flutter testing / end-to-end UI test authoring (Patrol framework)
**Quality Tier:** 🟠 Orange. 9 of 9 sampled skills, 3 scanners each: 20 Pass, 6 Warn, 1 Fail.

Patrol (leancodepl/patrol) is a multiplatform end-to-end UI testing framework for Flutter that handles native interactions such as permissions, notifications and system dialogs, which Flutter's own integration_test cannot reach. These skills teach an agent how to use it: writing tests, setting up a project, architecting suites, and migrating from Maestro.

The 9 indexed listings mix user-facing skills for Patrol users (patrol-write-test, patrol-setup, patrol-test-architecture, patrol-migrate-from-maestro) with maintainer skills for the Patrol monorepo itself (fix-issue, issue-triage, prepare-release). Two further listings, patrol-tests and patrol-tests-architecture, carry install counts but have no SKILL.md in the current tree.

## Installation

The repository README carries no skills install command; it documents the Patrol framework itself. Install the skills from the skills.sh listing with:

```bash
npx skills add leancodepl/patrol
```

The repo's own `skills/README.md` documents installing the skills through the Dart skills CLI, which finds them in your `patrol` dependency tree:

```bash
dart run skills@ get --agent claude -p patrol -s patrol-setup -s patrol-write-test
```

Add `-s patrol-test-architecture` for suites on LeanCode's modular architecture, `-s patrol-migrate-from-maestro` to migrate a Maestro suite, or `--all` to install every skill.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| patrol-write-test | 448 | Write Patrol end-to-end tests for a Flutter app: action order, Patrol API, assertions and native dialogs. |
| patrol-test-architecture | 415 | Add the Modules/System/ApiClients architecture to Patrol suites, with per-feature keys.dart files. |
| patrol-setup | 343 | Set up Patrol E2E testing in a Flutter project for the first time, Android only. |
| fix-issue | 34 | Fix a reported Patrol bug: reproduce, locate the package, fix without regressions, verify and open a PR. |
| patrol-migrate-from-maestro | 25 | Migrate a Flutter app's Maestro flows to Patrol E2E tests, proving each test green before the next. |
| issue-triage | 12 | Triage an incoming Patrol GitHub issue into a short evidence-based recommendation. |
| patrol-tests | 4 | Indexed listing with no SKILL.md in the current tree; skills/README.md documents patrol-write-test in its place. |
| patrol-tests-architecture | 4 | Indexed listing with no SKILL.md in the current tree; skills/README.md documents patrol-test-architecture in its place. |
| prepare-release | 3 | Plan, prepare and publish releases of the Patrol packages, ending at open release PRs. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

Flutter E2E testing has a steep first hour: the pubspec `patrol` block, native Android wiring, the custom finders, and the `PatrolIntegrationTester` API all differ from stock integration_test. A Hermes agent that hand-writes these tests without a reference tends to fall back on the wrong API and produce tests that never run on a device.

The authoring skills encode the order of operations and the test-key conventions that make Patrol tests maintainable. patrol-setup gets a minimal test passing on an Android emulator, and patrol-write-test then governs how each test is written, so an agent follows a known path instead of discovering the framework by trial and error.

The maintainer skills are a separate asset. fix-issue and issue-triage are a worked example of a read-only, evidence-first workflow for triaging and patching a real open-source monorepo, which transfers to any agent asked to operate on a Flutter or Dart repository.

## Usage

| You say | What happens |
|---|---|
| "Add Patrol to this Flutter project" | Loads patrol-setup and wires the pubspec and Android native side for a first test. |
| "Write a test for this signup flow" | Loads patrol-write-test and produces the test with Patrol API and key conventions. |
| "Organize our tests into modules" | Loads patrol-test-architecture and structures suites around Modules, System and ApiClients. |
| "Migrate our Maestro flows to Patrol" | Loads patrol-migrate-from-maestro and translates each flow, verifying as it goes. |
| "Fix issue #3101" | Loads fix-issue and walks reproduce, locate, fix, verify and open a PR. |
| "Is this a Patrol bug or user error?" | Loads issue-triage and returns a short recommendation for a human to act on. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/leancodepl/patrol/master/skills/patrol-write-test/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/leancodepl/patrol/master/.agents/skills/fix-issue/SKILL.md | head -12
```

Note the branch is `master`, not `main`. The two listings patrol-tests and patrol-tests-architecture return 404 on the `master` branch, confirming they have no counterpart in the current tree.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| patrol-write-test | Pass | Pass | Warn |
| patrol-test-architecture | Pass | Pass | Warn |
| patrol-setup | Pass | Pass | Pass |
| fix-issue | Pass | Pass | Warn |
| patrol-migrate-from-maestro | Pass | Pass | Fail |
| issue-triage | Warn | Pass | Warn |
| patrol-tests | Pass | Pass | Pass |
| patrol-tests-architecture | Pass | Pass | Pass |
| prepare-release | Pass | Pass | Warn |

The sample covers all 9 indexed listings, with 20 Pass, 6 Warn and 1 Fail. issue-triage is the only skill flagged by Gen Agent Trust Hub (Warn); patrol-migrate-from-maestro carries the single Snyk Fail, and the remaining four Warns are Snyk-only (patrol-write-test, patrol-test-architecture, fix-issue, prepare-release). These are prompt skills that reference the Patrol framework, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 1,288 combined installs across 9 indexed listings; 1,469 GitHub stars; Apache-2.0; last pushed 2026-12-23. Counts drift over time.
- patrol-tests and patrol-tests-architecture carry install counts but have no SKILL.md in the current tree; they appear to be earlier listing names alongside patrol-write-test and patrol-test-architecture.
- patrol-setup covers Android only; iOS and other platforms follow the same install document but are not covered by the skill.
- The maintainer skills target the Patrol monorepo specifically and are not useful for an unrelated Flutter project.
- The repository branch is `master`, not `main`, so raw file URLs must keep the `master` segment.

## Related

- [Agentic QE Skills - Test Automation and Quality Engineering](/hermes/skills/catalog/agentic-qe-skills-setup)
- [Flutter and Dart Skills - Architecture and Testing](/hermes/skills/catalog/dhruvanbhalara-skills-setup)
- [Flutter AI Rules - Dart and Firebase Setup](/hermes/skills/catalog/flutter-ai-rules-setup)
- [TestMu AI Skills - Test Automation Agent Suite Setup](/hermes/skills/catalog/lambdatest-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install individual skills with the `-s` flags rather than `--all`, so context only carries what the project needs.
- Add patrol-test-architecture only when the project already uses LeanCode's modular layout or you intend to introduce it.
- Use the `dart run skills@ get` path when the skill should ship from your existing `patrol` dependency instead of a fresh skills.sh install.
- Keep test keys in per-feature keys.dart files; the skills assume that convention and are easier to follow when it holds.
- Read each SKILL.md frontmatter description before relying on a skill, since the trigger wording is what loads it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
