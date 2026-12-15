---
title: "React Native Community Skills - Upgrade and Strict API Setup"
description: "react-native-community/skills: 1.6K combined installs across 2 listings; skills for React Native upgrades and the Strict TypeScript API."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/react-native-community-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "react native", "typescript", "mobile"]
---

# React Native Community Skills - Setup Guide

**Source:** [react-native-community/skills](https://www.skills.sh/react-native-community/skills) via skills.sh - 1.6K combined installs across 2 indexed listings; first seen Dec 15, 2026 (morning sweep)
**GitHub:** 28 stars, MIT license, `main` branch, last pushed 2026-08-05, skill directories at the repo root (`upgrade-react-native/` and `migrate-to-strict-api/`) plus a `.claude-plugin/` marketplace manifest.
**Category:** React Native tooling / mobile upgrade skills
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

`react-native-community/skills` ships two agent skills for React Native Community CLI projects: one for upgrading react-native between versions and one for migrating to the Strict TypeScript API. Both live as skill directories at the repo root and install through the skills CLI or through Cursor and Codex discovery.

The upgrade skill walks a version bump through the Android/iOS native projects, dependency updates and breaking-change migration. The Strict API skill targets the TypeScript-first JavaScript API that is the default from React Native 0.87 and an opt-in preview since 0.80, covering tsconfig.json setup, dependency updates, deep-import to root-import rewriting and breaking type changes.

## Installation

The README documents `npx skills add react-native-community/skills` for Claude Code and other agents:

```bash
npx skills add react-native-community/skills
```

Cursor installs by pointing a Remote Rule at the repository: open Settings, then Rules & Commands, Project Rules, Add Rule, then Remote Rule (GitHub), and enter `https://github.com/react-native-community/skills.git`. Cursor auto-discovers the skills from their descriptions. Codex discovers the skills from `AGENTS.md` in the repo root: open the repository in Codex and ask it to use `upgrade-react-native` when upgrading a project.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| upgrade-react-native | 1,311 | Upgrade react-native to a newer version, handling version bumps, native Android/iOS project changes, dependency updates and breaking-change migration. |
| migrate-to-strict-api | 298 | Migrate a React Native project to the Strict TypeScript API (default in 0.87, opt-in preview since 0.80), covering tsconfig.json setup, dependency updates, deep-import to root-import rewriting and breaking type changes. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

React Native upgrades are multi-surface: a version bump touches the JavaScript side, the Android and iOS native projects, and every dependency that changed between releases. Naming that process as a skill means a Hermes agent invokes a known sequence instead of re-deriving the upgrade-helper diff each time.

The Strict API skill front-runs a migration every React Native app will eventually need, since the Strict TypeScript API becomes the default in 0.87. Both skills encode community-maintained, version-aware steps rather than a generic prompt, which is exactly the kind of tooling that keeps an agent grounded during version churn.

For builders, the layout is a useful pattern: skills sit at the repo root with a Claude plugin manifest, and the same repo serves Claude Code (skills CLI), Cursor (remote rule) and Codex (AGENTS.md discovery) without per-host rewrites.

## Usage

| You say | What happens |
|---|---|
| "Upgrade this project to React Native 0.87" | upgrade-react-native bumps the version and applies native Android/iOS changes, dependency updates and breaking-change migration. |
| "Migrate this app to the Strict TypeScript API" | migrate-to-strict-api sets up tsconfig.json, updates dependencies and rewrites deep imports to root imports. |
| "My imports broke after enabling Strict mode" | migrate-to-strict-api rewrites the deep imports and resolves the breaking type changes. |
| "Upgrade react-native to a newer version" | upgrade-react-native runs the upgrade, including the native project changes. |
| "Add these skills to my project" | `npx skills add react-native-community/skills` installs both skills through the skills CLI. |

## Verification

Probe the skills before installing. Both SKILL.md files and the README return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/react-native-community/skills/main/upgrade-react-native/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/react-native-community/skills/main/migrate-to-strict-api/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/react-native-community/skills/main/README.md | head -20
```

Skills live at the repo root as `upgrade-react-native/` and `migrate-to-strict-api/`, each with a `SKILL.md` and a `references/` folder. Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| upgrade-react-native | Pass | Pass | Warn |
| migrate-to-strict-api | Pass | Pass | Pass |

The sample covers 2 of 2 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 1,609 combined installs across 2 indexed listings; 28 GitHub stars; MIT; last pushed 2026-08-05. Counts drift over time.
- The repo has not been pushed since 2026-08-05, so the suite is stable but not under active development.
- The suite is small and narrowly scoped to upgrades and Strict API migration; it is not a general React Native authoring toolkit.
- The Strict API is an opt-in preview before React Native 0.87, so its behavior can still change between releases.
- Cursor installs rely on remote-rule auto-discovery rather than the skills CLI, so the two install paths behave differently.

## Related

- [Callstack Agent Skills - React Native Skill Suite Setup](/hermes/skills/catalog/callstackincubator-agent-skills-setup)
- [React Native Update Skill - OTA Update Integration Setup](/hermes/skills/catalog/react-native-update-skill-setup)
- [Storybook React Native - Story Authoring and Setup](/hermes/skills/catalog/storybookjs-react-native-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install both skills together with `npx skills add react-native-community/skills` instead of managing them separately.
- Run the upgrade skill against a clean git tree so the native changes are easy to review and revert.
- On React Native 0.80 to 0.86, treat the Strict API as an opt-in preview and test before committing to it.
- For Cursor, add the repository as a Remote Rule and let auto-discovery pick the skills from their descriptions.
- upgrade-react-native follows the community upgrade-helper diff, so keep that reference handy when reviewing its changes.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
