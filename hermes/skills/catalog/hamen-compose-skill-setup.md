---
title: "Compose Skill Suite - Jetpack Compose Audit and Authoring"
description: "hamen/compose_skill: 0.5K combined installs across 2 listings; a Jetpack Compose audit and authoring skill for Android repositories."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/hamen-compose-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "android", "jetpack compose", "audit", "kotlin"]
---

# Compose Skill Suite - Setup Guide

**Source:** [hamen/compose_skill](https://www.skills.sh/hamen/compose_skill) via skills.sh - 0.5K combined installs across 2 indexed listings; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 382 stars, MIT license, `main` branch, last pushed 2026-07-15, skills under `skills/<name>/SKILL.md` with references, evals, scripts and plugin manifests, 46 files.
**Category:** Android Jetpack Compose (audit and authoring, performance, state, side effects, composable API quality)
**Quality Tier:** 🟢 Green. 2 of 2 sampled skills, 3 scanners each: 6 Pass, 0 Warn, 0 Fail.

hamen/compose_skill is a strict, evidence-based audit for Android Jetpack Compose repositories, paired with an authoring skill that stops agents writing bad Compose in the first place. jetpack-compose-audit runs the Gradle build once and returns a 0-100 score, per-category 0-10 scores, and a report where every deduction cites an official developer.android.com page. compose-agent works at file and feature scope while the agent reads, writes or edits Compose, targeting the mistakes LLMs actually make.

## Installation

Install both skills, or one by name:

```bash
npx --yes skills add hamen/compose_skill --skill '*' -y
npx --yes skills add hamen/compose_skill --skill jetpack-compose-audit -y
npx --yes skills add hamen/compose_skill --skill compose-agent -y
```

As a Claude Code plugin, add the marketplace then install either plugin (from an interactive session or the shell):

```bash
claude plugin marketplace add hamen/compose_skill
claude plugin install compose-agent@compose_skill
claude plugin install jetpack-compose-audit@compose_skill
```

The `claude plugin` CLI has no `add` subcommand, so the shell form `claude plugin add` with a subdir does not work; use the marketplace commands instead.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| jetpack-compose-audit | 262 | Audits a Compose repo for performance, animation phase correctness, state, side effects and API quality; writes a strict markdown report with a 0-100 score. |
| compose-agent | 206 | Guides the agent while writing or reviewing Compose: correct state, side effects, modifiers, Navigation 3, Paging 3 and lifecycle-aware collection. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Compose code is easy to write and easy to get subtly wrong: backwards writes across phases, recomposition churn, collectAsState without lifecycle. This suite targets the mistakes LLMs actually make rather than repeating the basics a model already knows. For builders, the audit produces a score you can defend because every deduction cites an official Android Developers URL, and the authoring skill catches the same problems up front. The measured compiler data (skippable percentages and unstable classes) beats vibes, and the report mirrors the chat summary so you can act on the chat alone.

## Usage

| You say | What happens |
|---|---|
| "Audit this Compose repo" | Loads jetpack-compose-audit, runs the compiler report and writes COMPOSE-AUDIT-REPORT.md. |
| "Review ProfileScreen.kt" | Loads compose-agent in review mode and returns file-by-line findings with before/after snippets. |
| "Rewrite this the modern way" | Loads compose-agent in authoring mode and applies the core checks before returning code. |
| "Find recomposition issues in this module" | Runs the performance category with a focus hint. |
| "Check this file for deprecated API" | Loads compose-agent focused on api and lists soft-deprecated replacements. |

## Verification

Confirm the two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/hamen/compose_skill/main/skills/jetpack-compose-audit/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/hamen/compose_skill/main/skills/compose-agent/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| jetpack-compose-audit | Pass | Pass | Pass |
| compose-agent | Pass | Pass | Pass |

The sample covers all 2 indexed listings, with 6 Pass, 0 Warn and 0 Fail.

## Limitations

- Snapshot data, verified 2026-12-28: 468 combined installs across 2 indexed listings; 382 GitHub stars; MIT; last pushed 2026-07-15. Counts drift over time.
- The audit needs a Gradle build; if the build fails it falls back to source-inferred findings and caps Performance at 7.
- Accessibility, Material 3, build performance and Compose Multiplatform are out of scope and reported as notes rather than scored.
- The compiler report runs 1-5 minutes per repo, and the Gradle init script is injected without editing build files.

## Related

- [Claude Android Ninja - Kotlin and Jetpack Compose Setup](/hermes/skills/catalog/drjacky-claude-android-ninja-setup)
- [Android Agent Skills - Kotlin and Compose Setup](/hermes/skills/catalog/krutikjain-android-agent-skills-setup)
- [Compose Performance Skills - Jetpack Compose Perf Setup](/hermes/skills/catalog/skydoves-compose-performance-skills-setup)
- [Android Testing Skills - Compose, ADB and JUnit](/hermes/skills/catalog/skydoves-android-testing-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use compose-agent day to day and run the audit once per release or before a review.
- Scope reviews with focus hints (focus on state, focus on performance) to save tokens.
- Read the top three fixes in the chat summary if you are short on time; they mirror the report.
- Uninstall any legacy plugin install before reinstalling via the marketplace.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
