---
title: "Gradle Skills - Official Build Tool Best Practices Setup"
description: "gradle/gradle-skills: 1.0K combined installs across 2 listings; official Gradle best-practices and wrapper upgrade skills for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gradle-gradle-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "gradle", "build tooling", "java", "kotlin"]
---

# Gradle Skills - Setup Guide

**Source:** [gradle/gradle-skills](https://www.skills.sh/gradle/gradle-skills) via skills.sh - 1.0K combined installs across 2 indexed listings; first seen Dec 15, 2026 (evening sweep)
**GitHub:** 86 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-15, skills at `skills/<name>/SKILL.md` with a Claude Code plugin manifest and an Agent Plugins manifest.
**Category:** Build tooling / Gradle best practices
**Quality Tier:** 🟢 Green. 2 of 2 sampled skills, 3 scanners each: 6 Pass, 0 Warn, 0 Fail.

`gradle/gradle-skills` is the official Gradle Build Tool skill package. It teaches agents to audit a build against the official Gradle best practices and to upgrade the Gradle wrapper safely. Skills follow the Agent Skills format, so they work in Claude Code, Codex, Cursor, Gemini CLI and others.

The best-practices skill reads build scripts, settings files, `gradle.properties`, the wrapper config, the version catalog and the plugin code under `buildSrc/` and `build-logic/`, then reports findings ordered by impact, with every finding linked to the practice it came from. The wrapper-upgrade skill pins the distribution checksum, regenerates the four wrapper files, verifies the build still configures, and rolls back automatically if it does not.

## Installation

Claude Code installs via the plugin marketplace:

```text
/plugin marketplace add gradle/gradle-skills
/plugin install gradle-skills@gradle-skills
```

Claude Code namespaces plugin skills, so they load as `gradle-skills:gradle-best-practices` and `gradle-skills:gradle-wrapper-upgrade`. For a whole team, commit the marketplace to the project's `.claude/settings.json`, then each collaborator runs the install once:

```bash
claude plugin install gradle-skills@gradle-skills
```

Codex, Cursor, Gemini CLI and others use the skills CLI:

```bash
npx skills add gradle/gradle-skills
```

Choose your agents when prompted; skills are written to `.agents/skills/` in the current project, or pass `-g` for a global install. The repository root is also an Agent Plugins 1.0.0 package (`plugin.json` plus `skills/`), so compatible clients can install it directly.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| gradle-best-practices | 579 | Audit a Gradle build against official best practices, report findings ordered by impact and apply compliance fixes. |
| gradle-wrapper-upgrade | 449 | Upgrade the Gradle wrapper with checksum pinning, verification and automatic rollback. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Gradle builds accumulate technical debt: eager configuration, provider misuse, duplicate dependencies, missing configuration cache. The best-practices skill turns that into an auditable checklist backed by the official docs, so an agent reviews a build against a named practice rather than a generic lint.

The wrapper-upgrade skill is the more valuable operational pattern: it never hand-edits wrapper files, drives Gradle's own `wrapper` task, pins the SHA-256, snapshots the four files first, verifies the build, and rolls back on failure. That snapshot-and-rollback discipline is a model for any agent that mutates a build.

For Hermes builders, the repo is also notable for what it does not do: neither skill declares `allowed-tools`, and benchmark runs made zero web-fetch or search calls, so the skills run under the agent's existing permission model with no network beyond the wrapper's known `services.gradle.org` fetch.

## Usage

| You say | What happens |
|---|---|
| "Check my build" | gradle-best-practices audits the project and reports findings ordered by impact. |
| "Audit this Gradle project" | The skill reads build scripts, settings, version catalog and plugin code, then links each finding to its practice. |
| "Apply Gradle best practices" | The skill proposes and applies code changes to bring the build into compliance. |
| "Upgrade the Gradle wrapper" | gradle-wrapper-upgrade pins the checksum, regenerates the wrapper files and verifies the build. |
| "Bump Gradle to 8.14.4" | The wrapper skill upgrades to the named version and rolls back if the build no longer configures. |
| "How do I upgrade the wrapper?" | The skill answers with copy-pasteable commands instead of changing the working tree. |

## Verification

Probe before installing. The two SKILL.md files and the README return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/gradle/gradle-skills/main/README.md | head -20
curl -fsSL https://raw.githubusercontent.com/gradle/gradle-skills/main/skills/gradle-best-practices/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/gradle/gradle-skills/main/skills/gradle-wrapper-upgrade/SKILL.md | head -12
```

Skills live at `skills/<name>/SKILL.md` with `references/` loaded on demand, `metadata.json` for version and owner, and `evals/` benchmark results per skill version.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| gradle-best-practices | Pass | Pass | Pass |
| gradle-wrapper-upgrade | Pass | Pass | Pass |

The sample covers 2 of 2 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 1,028 combined installs across 2 indexed listings; 86 GitHub stars; Apache-2.0; last pushed 2026-12-15. Counts drift over time.
- The wrapper-upgrade skill needs a POSIX shell and fetches the distribution (100 MB or more) over the network, so it is not fully offline.
- gradle-best-practices needs write access only in apply mode; denying it leaves audit mode working minus the optional HTML report.
- Neither skill declares `allowed-tools`, so they run under whatever permission model your agent already applies.
- The wrapper-upgrade skill upgrades an existing wrapper only; it will not add a wrapper to a build that has none.

## Related

- [Kotlin Agent Skills - JetBrains JVM Guidance](/hermes/skills/catalog/kotlin-agent-skills-setup)
- [Chris Banes Skills - Compose and Kotlin Suite](/hermes/skills/catalog/chrisbanes-skills-setup)
- [Android Agent Skills - Kotlin and Compose Setup](/hermes/skills/catalog/krutikjain-android-agent-skills-setup)
- [RCosteira Android Skills - Android Engineering Suite Setup](/hermes/skills/catalog/rcosteira-android-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Audit first with gradle-best-practices, then apply fixes; the skill reports ordered by impact so you fix what matters most.
- Let gradle-wrapper-upgrade pin the checksum and roll back on failure instead of editing the wrapper files by hand.
- On Claude Code, commit the marketplace config to `.claude/settings.json` so a team shares one install path.
- For non-Claude agents, `npx skills add gradle/gradle-skills -g` installs globally for every project.
- The wrapper skill never runs git; commit the working tree yourself so a rollback is easy to review.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
