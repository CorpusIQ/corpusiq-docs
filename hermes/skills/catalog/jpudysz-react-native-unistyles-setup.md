---
title: "React Native Unistyles - v3 Styling and Migration Setup"
description: "jpudysz/react-native-unistyles: 1.3K combined installs across 3 listings; skills for Unistyles v3 styling and v2 to v3 migration."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jpudysz-react-native-unistyles-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "react native", "styling", "migration"]
---

# React Native Unistyles - Setup Guide

**Source:** [jpudysz/react-native-unistyles](https://www.skills.sh/jpudysz/react-native-unistyles) via skills.sh - 1.3K combined installs across 3 indexed listings; first seen Dec 15, 2026 (morning sweep)
**GitHub:** 2,985 stars, no LICENSE file (GitHub API reports None; the README badge says MIT), `main` branch, last pushed 2026-12-13, a library monorepo with `skills/` and `packages/` (unistyles and the nitro-ui port)
**Category:** React Native styling / migration skills
**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 8 Pass, 1 Warn, 0 Fail.

`jpudysz/react-native-unistyles` is Unistyles, a React Native StyleSheet replacement built on Nitro Modules with a shared C++ core and JSI bindings. The README claims it adds under 0.1 ms to a StyleSheet with no re-renders. The repo ships three skills for AI coding agents: react-native-unistyles-v3 (919 installs), unistyles-v2-to-v3-migration (331) and unistyles-react-native-to-nitro-ui-migration (24).

Unistyles v3 requires React Native 0.85+ with the New Architecture, React 19+ and Expo SDK 56+ (development builds only; Expo Go is not supported). The repo also contains `unistyles`, an alpha TypeScript port of the same StyleSheet API to NitroUI, which the third skill migrates to.

## Installation

The README installs the library and its Nitro Modules peer:

```shell
yarn add react-native-unistyles react-native-nitro-modules
```

The agent skills install through skills.sh:

```shell
npx skills add jpudysz/react-native-unistyles
```

Requirements: React Native 0.85+ on the New Architecture, React 19+, and Expo SDK 56+ for Expo projects (development builds only).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| react-native-unistyles-v3 | 919 | Use Unistyles v3: Metro integration, UnistylesPlugin for Re.Pack/Rspack/Rsbuild, theming, responsive styles, variants, web features, third-party integration and troubleshooting. |
| unistyles-v2-to-v3-migration | 331 | Migrate Unistyles v2 to v3: StyleSheet.create changes, useStyles removal, theme configuration, variants, withUnistyles, bundler setup and style-spreading fixes. |
| unistyles-react-native-to-nitro-ui-migration | 24 | Port styling from react-native-unistyles to the NitroUI unistyles package: installation, StyleSheet.configure, compat and strict modes, unsupported properties, imports and verification. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

These skills give a Hermes agent an authoritative, versioned reference for a styling system that changes quickly between major versions. The v3 skill covers the full setup surface (Metro, the UnistylesPlugin, theming, variants and web) while the two migration skills encode the exact API deltas an agent would otherwise have to reconstruct from release notes.

The v2 to v3 skill is the highest-value entry beyond the base skill, because the breaking changes (useStyles removal, new theme configuration, bundler requirements) are easy to get wrong by hand. The NitroUI migration skill documents the path from React Native to NitroUI, which matters as that framework matures.

For builders, the takeaway is that a library author can ship agent skills alongside the library itself, so the documentation and the migration guidance stay in lockstep with the code.

## Usage

| You say | What happens |
|---|---|
| "Set up Unistyles v3 in my React Native app" | The v3 skill walks through Metro integration, config and theming. |
| "Upgrade my app from Unistyles 2 to 3" | The migration skill applies the v2 to v3 API changes step by step. |
| "Move my StyleSheets to NitroUI" | The NitroUI migration skill ports the styling, including compat and strict modes. |
| "Add themes and breakpoints" | The v3 skill covers theming, responsive styles and media queries. |
| "Wrap a third-party component" | The skill covers third-party integration and component wrapping. |

## Verification

Probe the three skills before installing. All three SKILL.md files return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/jpudysz/react-native-unistyles/main/skills/react-native-unistyles-v3/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/jpudysz/react-native-unistyles/main/skills/unistyles-v2-to-v3-migration/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/jpudysz/react-native-unistyles/main/skills/unistyles-react-native-to-nitro-ui-migration/SKILL.md | head -12
```

Skills live under `skills/<name>/SKILL.md` with a `references/` tree per skill. Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| react-native-unistyles-v3 | Pass | Pass | Pass |
| unistyles-v2-to-v3-migration | Pass | Pass | Pass |
| unistyles-react-native-to-nitro-ui-migration | Pass | Pass | Warn |

The sample covers 3 of 3 indexed listings. Only the NitroUI migration skill carries a Warn, so review it before production use.

## Limitations

- Snapshot data, verified 2026-12-15: 1,274 combined installs across 3 indexed listings; 2,985 GitHub stars; no LICENSE file (README badge says MIT); last pushed 2026-12-13. Counts drift over time.
- GitHub reports no LICENSE file even though the README badge says MIT, so treat the licensing as unclear rather than standard permissive.
- Unistyles v3 needs the New Architecture and Expo development builds; Expo Go is not supported.
- The NitroUI port and its migration skill are alpha and TypeScript-only.
- Older React Native or Old Architecture projects must stay on Unistyles 2.0 instead.

## Related

- [Mobile Taste Skills - Anti-Slop React Native Design](/hermes/skills/catalog/mobile-taste-skill-setup)
- [Storybook React Native - Story Authoring and Setup](/hermes/skills/catalog/storybookjs-react-native-setup)
- [Callstack Agent Skills - React Native Skill Suite Setup](/hermes/skills/catalog/callstackincubator-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Confirm your project is on the New Architecture before installing v3; it is a hard requirement.
- For Expo, use a development build, not Expo Go.
- Pair the v3 skill with the migration skill when upgrading an existing v2 codebase.
- Note the deprecated Babel plugin: prefer Metro integration and the UnistylesPlugin.
- Treat the NitroUI migration as experimental and verify the alpha behavior before committing a port.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
