---
title: "Flutter Design Skills - Beautiful App UI Review Setup"
description: "kamranbekirovyz/skills: 1.2K combined installs across 2 listings; Flutter UI design improvement and everyday UI essentials skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kamranbekirovyz-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "flutter", "dart", "ui design"]
---

# Flutter Design Skills - Setup Guide

**Source:** [kamranbekirovyz/skills](https://www.skills.sh/kamranbekirovyz/skills) via skills.sh - 1.2K combined installs across 2 indexed listings; first seen Dec 15, 2026 (evening sweep)
**GitHub:** 145 stars, no LICENSE file, `main` branch, last pushed 2026-11-30, skill directories at the repo root (`flutter-improve-design/` and `flutter-ui-essentials/`).
**Category:** Flutter / Dart UI design skills
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

`kamranbekirovyz/skills` ships two Flutter skills distilled from six years of building Flutter apps (80+ mobile apps plus web and desktop). One reviews Flutter code for UI/UX improvements and writes an implementation plan; the other encodes the everyday UI details to get right on a first draft.

The author publishes companion write-ups for each skill at FlutterPro.Design, and a roadmap lists more skills planned (animations, theming, accessibility, performance, web, localization, home widget, app size), so the suite is expected to grow.

## Installation

The README documents per-skill installs through the skills CLI:

```bash
npx skills add kamranbekirovyz/skills --skill flutter-improve-design
```

Then run `/flutter-improve-design` in your Flutter project. For the essentials skill:

```bash
npx skills add kamranbekirovyz/skills --skill flutter-ui-essentials
```

Then run `/flutter-ui-essentials` in your Flutter project before asking for a screen.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| flutter-improve-design | 1,028 | Review Flutter code to find UI/UX improvements and write an implementation plan for the ones you pick. |
| flutter-ui-essentials | 174 | Everyday Flutter UI details to get right: text fields and forms, dates and numbers, missing values, network images, lists and scrolling, and tap areas. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Flutter UI correctness is mostly small, repeatable details: the right keyboard per field, dates formatted for humans, images that load without layout jumps, lists that do not hide under the system bar. Encoding those as a skill means an agent applies them on the first draft instead of discovering each one through review churn.

The review skill separates planning from execution: use a strong model to find UI/UX issues and write the plan, then a cheaper model to carry it out. That split is directly useful for cost-conscious agent pipelines.

For builders, the repo is also a clean example of small, single-purpose skills that a roadmap can grow without breaking earlier ones.

## Usage

| You say | What happens |
|---|---|
| "Review this Flutter screen and suggest improvements" | flutter-improve-design finds UI/UX issues and writes an implementation plan for the ones you pick. |
| "/flutter-improve-design" | The skill reviews the project's Flutter code and drafts a plan for the fixes you choose. |
| "/flutter-ui-essentials" | The skill applies everyday UI details before you ask for a screen. |
| "Build me a sign-up form in Flutter" | flutter-ui-essentials covers text fields, forms, dates and numbers and missing values. |
| "Add a scrolling list to this screen" | flutter-ui-essentials handles lists, scrolling and tap areas so content does not hide under the system bar. |

## Verification

Probe the skills before installing. Both SKILL.md files return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/kamranbekirovyz/skills/main/flutter-improve-design/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/kamranbekirovyz/skills/main/flutter-ui-essentials/SKILL.md | head -12
```

Skills live at the repo root as `flutter-improve-design/` and `flutter-ui-essentials/`, each with a SKILL.md; flutter-improve-design also carries DETAILS.md and PLAN-TEMPLATE.md. Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| flutter-improve-design | Pass | Pass | Warn |
| flutter-ui-essentials | Pass | Pass | Pass |

The sample covers 2 of 2 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 1,202 combined installs across 2 indexed listings; 145 GitHub stars; no LICENSE file; last pushed 2026-11-30. Counts drift over time.
- The repo has no LICENSE file, so treat it as source-available rather than under a stated open-source license.
- Two skills only; the roadmap (animations, theming, accessibility, performance, web, localization, home widget, app size) is not shipped yet.
- The skills are opinionated by design, encoding the author's own Flutter preferences rather than a neutral reference.
- Install is per-skill with `--skill`; the README documents no whole-repo install command.

## Related

- [VGV AI Flutter Plugin - Flutter and Dart Skills Setup](/hermes/skills/catalog/vgv-ai-flutter-plugin-setup)
- [Juparave Dotfiles - Flutter Riverpod Expert Setup](/hermes/skills/catalog/juparave-dotfiles-setup)
- [Flutter Skills - Complete Flutter and Dart Delivery Setup](/hermes/skills/catalog/thienqo-flutter-skills-setup)
- [Flutter Claude Skills - Testing and Security Setup](/hermes/skills/catalog/harishwarrior-flutter-claude-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run flutter-ui-essentials before asking for a screen so everyday details land in the first draft.
- Pair flutter-improve-design with a strong model for review and planning, then a cheaper one to execute the plan.
- Keep flutter-improve-design's PLAN-TEMPLATE.md handy to hand the plan to a second agent.
- Since the repo has no LICENSE file, review it before using it in client or commercial work.
- Watch the roadmap for the promised animation, theming and accessibility skills.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
