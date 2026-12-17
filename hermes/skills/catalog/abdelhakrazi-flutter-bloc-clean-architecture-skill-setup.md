---
title: "Flutter BLoC Clean Architecture - App Architecture Setup"
description: "abdelhakrazi/flutter-bloc-clean-architecture-skill: 0.4K combined installs across 1 listing; BLoC and Clean Architecture rules for Flutter apps."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/abdelhakrazi-flutter-bloc-clean-architecture-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "flutter", "bloc", "clean architecture"]
---

# Flutter BLoC Clean Architecture - Setup Guide

**Source:** [abdelhakrazi/flutter-bloc-clean-architecture-skill](https://www.skills.sh/abdelhakrazi/flutter-bloc-clean-architecture-skill) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 22 stars, Apache-2.0 license, `main` branch, last pushed 2026-01-29, SKILL.md at the repo root plus an examples/ tree of working code samples.
**Category:** Flutter app architecture and BLoC state management
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

abdelhakrazi/flutter-bloc-clean-architecture-skill is a compact agent skill that enforces BLoC state management and Clean Architecture layering for Flutter apps. Its runtime contract is a single SKILL.md at the repo root, backed by a small examples/ tree (a feature-first earnings feature and shared data and widget layers).

The skill's rules are strict and explicit: no business logic in widgets, no hardcoded colors, no magic numbers, and a fixed UI to BLoC to Repository to Datasource to Backend flow.

## Installation

```bash
npx skills add https://github.com/abdelhakrazi/flutter-bloc-clean-architecture-skill --skill flutter-bloc-development
```

Or clone the repo and add the skill folder to your AI coding assistant manually. The SKILL.md and examples/ are the whole payload.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| flutter-bloc-development | 388 | Enforce BLoC state management and Clean Architecture layers in Flutter: feature-first folders, data layer separation, design-system constants and error handling rules. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Flutter apps decay fastest through architectural drift: business logic creeping into widgets, hardcoded colors, magic numbers, and SDK calls outside the data layer. This skill turns those failure modes into a hard contract an agent enforces on every change.

Its decision tree routes each task to the right layer (new feature, new widget, data integration, or refactor), and its refactor mode flags the specific violations rather than giving general advice. For a Hermes agent, that means a Flutter codebase stays layered and consistent even as the agent makes many small edits.

The skill is small and self-contained: a single SKILL.md plus an examples tree, with no runtime beyond Flutter and BLoC, so it is trivial to install and safe to inspect before adopting.

## Usage

| You say | What happens |
|---|---|
| `Create a new earnings screen.` | Scaffolds a feature folder with BLoC, data layer and view files per the decision tree. |
| `Add a new widget to this feature.` | Places it in feature/view/widgets/ or shared/widgets/ and uses design-system constants. |
| `Wire this screen to the API.` | Adds a datasource and repository and connects them through the BLoC. |
| `Refactor this screen.` | Flags hardcoded colors, business logic in widgets and direct SDK calls. |
| `What's wrong with my BLoC?` | Checks for missing Loading states, missing Equatable and improper error handling. |

## Verification

Probe the skill before installing. The SKILL.md returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/abdelhakrazi/flutter-bloc-clean-architecture-skill/main/SKILL.md | head -20
```

The frontmatter name is flutter-bloc-development; examples/earnings/ shows the feature-first structure in action.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| flutter-bloc-development | Warn | Pass | Pass |

The sample covers 1 of 1 indexed listings. flutter-bloc-development carries Warn on the Gen Agent Trust Hub, and Pass on Socket and Snyk.

## Limitations

- Snapshot data, verified 2026-12-16: 388 combined installs across 1 indexed listing; 22 GitHub stars; Apache-2.0 license; last pushed 2026-01-29. Counts drift over time.
- Small project: 22 stars and last pushed early 2026; the SKILL.md is the whole runtime, so behavior is simple but maintainer cadence is unproven.
- The rules are opinionated (BLoC plus feature-first folders); they fit the author's structure and may need adjustment for your codebase.
- It enforces a design system, so adopting it presumes your app has (or will have) one.
- The Gen Agent Trust Hub returns Warn; re-check the skills.sh security page before production use.

## Related

- [Flutter ShadcnUI - Component Library Setup](/hermes/skills/catalog/nank1ro-flutter-shadcn-ui-setup)
- [Flutter Design Skills - Beautiful App UI Review Setup](/hermes/skills/catalog/kamranbekirovyz-skills-setup)
- [Flutter and Dart Skills - Architecture and Testing](/hermes/skills/catalog/dhruvanbhalara-skills-setup)
- [Flutter Skills - Reusable Flutter Engineering Skills](/hermes/skills/catalog/flutter-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Treat the SKILL.md as the source of truth; the examples/ tree is reference code, not the contract.
- Adopt the design-system constants early, or the refactoring checks will keep firing.
- Read the decision tree before a new feature so the agent picks feature vs shared placement correctly.
- The earnings example is a complete feature-first blueprint to copy from.
- Confirm your Flutter project uses BLoC before installing, since the rules assume it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
