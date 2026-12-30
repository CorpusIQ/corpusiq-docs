---
title: "Android Skills - Material 3 Expressive Setup"
description: "albermonte/android-skills: 0.7K combined installs across 1 listing; Material 3 Expressive design references for Android UI/UX."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/albermonte-android-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "android", "material 3", "ui design"]
---

# Android Skills - Setup Guide

**Source:** [albermonte/android-skills](https://www.skills.sh/albermonte/android-skills) via skills.sh - 0.7K combined installs across 1 indexed listing; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 10 stars, no LICENSE file, `main` branch, last pushed 2026-12-28, one skill at `skills/material-3-expressive/SKILL.md` with 65 reference files, Compose examples and a refresh script, 75 files.
**Category:** Android UI/UX design reference (Material 3 Expressive components, tokens and Compose examples)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

albermonte/android-skills packages Material 3 Expressive (M3E) design references for Android UI/UX into a single agent skill. It bundles component token specifications, foundation tokens for color, typography, shape, motion and elevation, and Jetpack Compose examples for designing expressive Android interfaces.

The repository is reference-heavy: 65 reference files cover M3E components and foundation systems, plus Wear OS guidance and expressive patterns. References refresh weekly through a GitHub Actions workflow.

## Installation

```bash
npx skills add Albermonte/android-skills
```

Load the skill at `skills/material-3-expressive/SKILL.md`, start from the index at `references/m3-expressive-specs-tokens-index.md`, and use the output template at `references/m3-component-token-output-template.md`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| material-3-expressive | 673 | Design or review Android UI/UX with Material 3 Expressive: select expressive component tokens, and define expressive hierarchy, motion, color, shape and typography. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Android UI decisions are easy to get subtly wrong because Material 3 Expressive has precise component token names, foundation scales and motion physics that are tedious to memorize. This skill gives a Hermes agent a searchable reference set so it can look up tokens like `md.comp.button.*` instead of approximating them.

The reference structure maps cleanly onto agent workflow: an index file lists every spec, a token index points at component and foundation tokens, and an output template shapes the answer so the agent returns a consistent, reviewable design brief.

For builders shipping Compose apps, the value is consistency: the skill distinguishes design decisions from implementation-only work, and it explicitly stays out of non-Android platforms and non-UI tasks, so a Hermes agent does not overreach into unrelated work.

## Usage

| You say | What happens |
|---|---|
| "Design an expressive home screen for my Compose app" | The agent loads the M3E component and foundation references and proposes tokens and structure. |
| "Review my Android UI against expressive guidance" | The agent checks the design against M3 Expressive hierarchy, motion, color and shape guidance. |
| "What are the button component tokens?" | The agent looks up the `md.comp.button.*` token specs from the reference files. |
| "Add a carousel to this screen" | The agent pulls the M3 carousel specs and token guidance for the component. |
| "Give me an output template for this component" | The agent uses the bundled token output template to structure the response. |
| "Set up expressive motion for my navigation" | The agent applies the motion foundation tokens and physics guidance. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/albermonte/android-skills/main/skills/material-3-expressive/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| material-3-expressive | Pass | Pass | Pass |

The single sampled skill carries Pass across all three scanners, with no Warn or Fail cells.

## Limitations

- Snapshot data, verified 2026-12-29: 673 combined installs across 1 indexed listing; 10 GitHub stars; no LICENSE file; last pushed 2026-12-28. Counts drift over time.
- The repository has no LICENSE file; the README asks readers to see individual reference files for source attribution, and component specs are derived from Material Design.
- The skill is design and review focused; it does not handle non-Android platforms, non-UI Android tasks, or implementation-only requests.
- References are refreshed by a weekly GitHub Actions job, so the bundled specs can drift from the latest Material guidance between runs.

## Related

- [Claude Android Ninja - Kotlin and Jetpack Compose Setup](/hermes/skills/catalog/drjacky-claude-android-ninja-setup)
- [Compose Skill Suite - Jetpack Compose Audit and Authoring](/hermes/skills/catalog/hamen-compose-skill-setup)
- [Mobile App Design Standards - iOS and Android UI Setup](/hermes/skills/catalog/awesome-skills-mobile-app-design-setup)
- [Android Agent Skills - Kotlin and Compose Setup](/hermes/skills/catalog/krutikjain-android-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start from the token index file so lookups hit the right spec instead of a stale summary.
- Use the bundled component-token output template so design answers stay consistent and reviewable.
- Treat the reference files as the source of truth; they refresh weekly and may outpace this snapshot.
- Keep design work and implementation separate; the skill is for design decisions, not code-only changes.
- Note there is no LICENSE file before redistributing or vendoring the references.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
