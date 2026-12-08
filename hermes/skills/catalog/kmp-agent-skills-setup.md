---
title: "KMP Agent Skills - Kotlin Multiplatform Setup"
description: "ronjunevaldoz/kmp-agent-skills - 3.2K combined installs across 96 listings; 80 agent skills for Kotlin Multiplatform, Compose UI and testing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kmp-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "kotlin multiplatform", "compose", "android"]
---

# KMP Agent Skills - Setup Guide

**Source:** [ronjunevaldoz/kmp-agent-skills](https://www.skills.sh/ronjunevaldoz/kmp-agent-skills) via skills.sh - 3.2K combined installs across 96 indexed listings; first seen December 7, 2026 (Dec 7 evening sweep)

**GitHub:** [ronjunevaldoz/kmp-agent-skills](https://github.com/ronjunevaldoz/kmp-agent-skills), 7 stars, license NOASSERTION (the README states Apache-2.0), branch main, last pushed 2026-12-01, not archived. Skills live under `skills/kmp-<name>/SKILL.md`, alongside `commands/`, `agents/`, `hooks/`, a Claude Code plugin manifest and an `install.sh`.

**Category:** Kotlin Multiplatform (KMP) Development Skills - clean architecture, Compose Multiplatform UI, MVI, navigation, networking, testing, release tooling and agent workflow automation.

**Quality Tier:** 🟠 Orange. 2 Fail, 0 Warn, 7 Pass across 3 sampled skills; kmp-expert carries Fail cells on Gen Agent Trust Hub and Snyk.

kmp-agent-skills, created by Ron Valdoz, provides 80 agent skills for Kotlin Multiplatform development, covering clean module boundaries, version catalogs, build-logic convention plugins, Compose Multiplatform UI, MVI, navigation, networking, testing and release tooling. Built on the open Agent Skills format, the skills are validated against the agentskills reference validator. The repository is more than a skill collection: it ships role-based agents (planner, implementer, validator, reviewer, docs-maintainer, designer and harvester), 30+ `kmp-` prefixed slash commands, git hooks for architecture hygiene, and marketplace manifests for Claude Code.

The `kmp-expert` skill routes project or feature work to the smallest relevant skill set and sequences build order, while `kmp-audit` runs architecture audits with per-finding remediation. A consumer-side reporting loop lets projects running `/kmp-run-audit` or `/kmp-harvest-lessons` file skill-gap issues back to the upstream repository.

## Installation

Quick start with the skills.sh CLI:

```bash
npx skills add ronjunevaldoz/kmp-agent-skills
```

Claude Code installs as a plugin through the marketplace (the recommended path, since skills, commands, agents and hooks update together):

```bash
claude plugin marketplace add ronjunevaldoz/kmp-agent-skills
claude plugin install kmp-agent-skills@kmp-agent-skills
```

Global machine-wide install for Codex, Gemini CLI, Cursor and other agents:

```bash
bash scripts/sync-local-assistant-skills.sh
```

For team repositories, generate a provenance lockfile that tracks upstream versioning:

```bash
python3 skills/kmp-project-docs-maintainer/scripts/generate_skills_lock.py --project path/to/your-project
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| kmp-clean-architecture | 53 | The 6-layer clean architecture contract for feature modules, layer rules and Detekt architecture fitness functions. |
| kmp-expert | 52 | Routing KMP work to the smallest relevant skills and sequencing build order. |
| kmp-expect-actual | 47 | The expect/actual mechanism: when to use it, the interface-injection alternative and the actual-everywhere anti-pattern. |
| kmp-unit-testing | 45 | Unit testing with runTest, Turbine and fake-over-mock. |
| kmp-dependency-injection | 44 | Koin wiring and scopes. |
| kmp-compose-design-system | 44 | Design tokens and core components, with Detekt rules and component registry. |
| kmp-audit | 44 | Repo review, fix sequencing and the CI governance gate. |
| kmp-sqldelight-setup | 42 | SQLDelight schema, drivers and migrations. |
| kmp-repository-pattern | 42 | Repository boundary and fetch strategy. |
| kmp-network-layer | 42 | Ktor client, auth refresh and result mapping. |
| kmp-navigation | 42 | Type-safe navigation and the auth gate. |
| kmp-shared-resources | 41 | Shared resources and localization. |
| kmp-proguard-r8 | 41 | R8 keep rules for KMP libraries and release build validation. |
| kmp-jni-pro | 41 | JVM JNI bridge to native C/C++ with type mapping and wrapper patterns. |
| kmp-compose-adaptive-layout | 41 | WindowSizeClass and list-detail adaptive layouts. |
| kmp-compose-accessibility | 41 | Semantic roles, contentDescription and WCAG coverage. |
| kmp-code-quality | 41 | Ktlint plus Detekt with CI gates. |
| kmp-workmanager | 40 | CoroutineWorker and BGTaskScheduler background work. |
| kmp-mvi | 40 | State, Intent and Effect with a framework-agnostic store. |
| kmp-ktor-auth-service | 40 | Auth service with bearer/JWT and sessions. |
| kmp-android-cli | 40 | Google's android CLI for emulator, build, deploy and SDK installs. |
| kmp-compose-design-system-extended | 40 | Bottom sheet, dialog, snackbar and skeleton components. |

The remaining 74 indexed listings range from 13 to 39 installs.

## Why This Matters for Hermes Agents

Kotlin Multiplatform is a domain where architectural discipline determines whether a feature ships or sinks: a feature module needs the right layer split, expect/actual needs a clear rule for when not to use it, and a design system needs token and component conventions before any screen is built. This repository encodes that discipline as 80 discrete skills with explicit triggers, so an agent can resolve which skill to load from the request rather than pattern-matching from memory. The two highest-install skills show the shape of the suite: kmp-clean-architecture pins the module contract, and kmp-expert routes work to the smallest relevant set. The agent-role layer and slash commands give a builder a complete workflow, from `/kmp-new-project` scaffolding through `/kmp-run-audit` review, and the consumer-side issue loop closes the gap between an agent finding a skill gap and reporting it upstream.

## Usage

| You say | What happens |
|---|---|
| "Start a new KMP project" | /kmp-new-project scaffolds a multi-module project with clean architecture and a design system. |
| "Which skill should I use here" | kmp-expert routes the work to the smallest relevant skill set. |
| "Set up agents in my existing project" | /kmp-setup-agents reads settings.gradle.kts and generates a tailored AGENTS.md routing table. |
| "Audit this project" | /kmp-run-audit runs audit_project.py and produces per-finding remediation. |
| "Add a feature with auth and product listing" | /kmp-implement-feature plans, implements, validates and reviews the feature end to end. |
| "Fix the design system violations" | /kmp-fix-design scans and fixes design system violations. |

## Verification

Confirm the README and representative skill bodies resolve on the main branch before installing:

```bash
curl -sL https://raw.githubusercontent.com/ronjunevaldoz/kmp-agent-skills/main/README.md | head -40
curl -sL https://raw.githubusercontent.com/ronjunevaldoz/kmp-agent-skills/main/skills/kmp-clean-architecture/SKILL.md | head -30
curl -sL https://raw.githubusercontent.com/ronjunevaldoz/kmp-agent-skills/main/skills/kmp-expert/SKILL.md | head -30
```

All three URLs return 200.

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| kmp-clean-architecture | Pass | Pass | Pass |
| kmp-expert | Fail | Pass | Fail |
| kmp-expect-actual | Pass | Pass | Pass |

kmp-expert carries Fail cells on Gen Agent Trust Hub and Snyk. Only 3 of 96 listings carry a sampled verdict; the rest are unscanned.

## Limitations

- Snapshot data, verified December 7, 2026: 3,182 combined installs across 96 indexed listings; 7 GitHub stars; license NOASSERTION (README states Apache-2.0); last pushed 2026-12-01. Counts drift over time.
- The GitHub API reports license NOASSERTION while the README states Apache-2.0 and a LICENSE file is present; treat the license as stated by the README but confirm the LICENSE file before redistribution.
- The install index lists 96 entries, but the README documents 80 skills; the extra listings include legacy kotlin-multiplatform- prefixed names.
- Only 3 of 96 listings carry a skills.sh security verdict; the other 93 are unscanned.
- The 7-star repository is young and single-maintainer; the skill set is broad and may outrun the author's ability to keep every skill current.
- The plugin install adds a PostToolUse hook that audits changed files; disable it with KMP_ARCH_HOOK_DISABLE=1 if it slows your workflow.

## Related

- [Amethyst Skills - Kotlin & Compose Expertise Setup](/hermes/skills/catalog/amethyst-setup)
- [Android Testing Skills - Compose, ADB and JUnit](/hermes/skills/catalog/skydoves-android-testing-skills-setup)
- [RCosteira Android Skills - Android Engineering Suite Setup](/hermes/skills/catalog/rcosteira-android-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install as a Claude Code plugin so skills, commands, agents and hooks update through the marketplace.
- Ask kmp-expert first when unsure which skill to load; it routes to the smallest relevant set.
- Use the provenance lockfile for team repos to track upstream versioning of cherry-picked skills.
- Run /kmp-run-audit before a large refactor; it flags layer leaks and missing bindings with per-finding fixes.
- Turn off the per-edit architecture hook with KMP_ARCH_HOOK_DISABLE=1 when iterating quickly on non-architecture files.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
