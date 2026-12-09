---
title: "Mobile Taste Skills - Anti-Slop React Native Design"
description: "draftbit/mobile-taste-skill: 1.2K combined installs across 6 indexed listings; anti-slop design taste for building React Native and Expo apps."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mobile-taste-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-09"
tags: ["hermes skill", "agent skill", "skill setup", "react native", "design taste", "mobile ui"]
---

# Mobile Taste Skills - Setup Guide

**Source:** [draftbit/mobile-taste-skill](https://www.skills.sh/draftbit/mobile-taste-skill) via skills.sh - 1.2K combined installs across 6 indexed listings; first seen December 9, 2026 (Dec 9 morning sweep)

**GitHub:** [draftbit/mobile-taste-skill](https://github.com/draftbit/mobile-taste-skill), 48 stars, NOASSERTION license (the README states MIT), branch main, last pushed 2026-07-02, not archived. Six skills live under skills/<name>/SKILL.md, with shared blocks and references under skills/_shared/; a .claude-plugin/ ships the marketplace.json and plugin.json.

**Category:** Anti-slop design taste for React Native and Expo apps.

**Quality Tier:** 🟢 Green. 18 Pass, 0 Warn, 0 Fail across 6 sampled skills; every sampled listing passes all three auditors.

mobile-taste-skill is a suite of six Claude Code skills from Draftbit that stops agents from generating the mobile UI everyone can spot: indigo gradients, five-tab bars with a floating FAB, white rounded card stacks, and emoji icons. It is a React Native adaptation inspired by the web-focused taste-skill, which explicitly leaves native mobile out of scope.

Every skill forces commitment before code: an App Read, a Nav Read, and three dials (DESIGN_EXPRESSION, MOTION_INTENSITY, VISUAL_DENSITY) with hard floors, persisted in a MOBILE-DESIGN.md file so later sessions stay consistent. The shared knowledge lives once in skills/_shared/: a slop-tell catalog, navigation references, a review rubric, and proven screen blocks.

## Installation

As a Claude Code plugin (all six skills):

```bash
claude plugin marketplace add draftbit/mobile-taste-skill
claude plugin install mobile-taste-skill
```

Manual:

```bash
git clone https://github.com/draftbit/mobile-taste-skill
cp -r mobile-taste-skill/skills/* ~/.claude/skills/
```

Installing a single skill manually? Copy skills/_shared/ alongside it - every skill reads its references from ../_shared/.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| mobile-taste | 246 | Build new screens, features, or apps that do not look AI-generated; commits to an App Read and Nav Read before writing code. |
| mobile-design-review | 203 | Audit an existing app's design - run the AI-tells grep checklist, a ten-category rubric, the Trunk Test, and produce impact-rated findings with a Design Score and AI Slop Score. |
| mobile-design-system | 198 | Propose and generate a design system - semantic color tokens, type scale, radius and spacing scales, then write the NativeWind or StyleSheet theme files. |
| mobile-redesign-screen | 195 | Audit-first redesign of one screen (or a 2-3 screen flow) with rated findings, atomic commits, and before/after screenshots. |
| mobile-redesign-app | 190 | Whole-app redesign in phases with checkpoints and a risk governor; the only skill allowed to propose navigation restructuring. |
| mobile-nav-plan | 184 | Plan navigation without building screens - tab structure, route tree, push/modal/sheet decisions, deep links, and an Android back plan. |

All 6 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

The suite encodes design taste as constraints an agent must satisfy rather than vibes it is told to trust. The App Read and Nav Read force the agent to decide what kind of app it is building and how its navigation hangs together before any code. The three dials with hard floors (44pt touch targets, reduced motion, UI-thread animation) make accessible and fast concrete rather than aspirational. The append-only slop-tell catalog with a runnable grep checklist is directly reusable: an agent can grep a codebase for the signatures instead of relying on its own eye. And the split into six single-purpose skills (build, audit, plan, system, one-screen redesign, whole-app redesign) is a routing pattern worth copying - each SKILL.md points to its siblings, so the agent routes itself to the right tool instead of doing everything in one.

## Usage

| You say | What happens |
|---|---|
| Build me a new settings screen | mobile-taste commits an App Read and Nav Read, then builds the screen with taste instead of default UI. |
| Audit my app's design | mobile-design-review runs the AI-tells grep checklist and ten-category rubric, then reports a Design Score and AI Slop Score. |
| Plan the navigation for my new app | mobile-nav-plan produces a Nav Read - tabs, route tree, modals, deep links, Android back - with no screens built. |
| Make this screen nicer | mobile-redesign-screen audits the one screen, modernizes it lever by lever, and commits atomically with before/after screenshots. |
| Give my app a design system | mobile-design-system proposes semantic tokens, a type scale, and spacing as a SAFE/RISK proposal, then writes the theme files. |
| Modernize the whole app | mobile-redesign-app phases the redesign with checkpoints and a risk governor. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/draftbit/mobile-taste-skill/main/skills/mobile-taste/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/draftbit/mobile-taste-skill/main/skills/mobile-design-review/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/draftbit/mobile-taste-skill
```

Both SKILL.md paths and the skills.sh source page resolve (all three return 200).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-09) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| mobile-taste | Pass | Pass | Pass |
| mobile-design-review | Pass | Pass | Pass |
| mobile-design-system | Pass | Pass | Pass |
| mobile-redesign-screen | Pass | Pass | Pass |
| mobile-redesign-app | Pass | Pass | Pass |
| mobile-nav-plan | Pass | Pass | Pass |

All 6 sampled listings pass all three auditors. 6 of 6 listings sampled.

## Limitations

- Snapshot data, verified 2026-12-09: 1,216 combined installs across 6 indexed listings; 48 GitHub stars; NOASSERTION license; last pushed 2026-07-02. Counts drift over time.
- GitHub reports the license as NOASSERTION; the README states MIT and the repo carries a LICENSE file, but confirm the terms before reuse.
- The suite defaults to Expo + Expo Router + NativeWind + React Native Reusables + Reanimated, with a stack map for Paper, HIG-native iOS, Tamagui, and plain StyleSheet; a project's existing config always wins, but the defaults may not match every stack.
- The slop-tell catalog and block library are append-only and curated by Draftbit; new tells arrive by pull request rather than on demand.
- Security verdicts are sampled on 6 of 6 listings; re-check the security pages on skills.sh before production use.

## Related

- [Margelo React Native Skills - Native Modules Setup](/hermes/skills/catalog/margelo-react-native-skills-setup)
- [Maestro Mobile Testing Skill - E2E Test Setup](/hermes/skills/catalog/tovimx-maestro-mobile-testing-skill-setup)
- [Unslop - AI-Looking UI Redesign Skill Setup](/hermes/skills/catalog/heydamir-unslop-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install as a Claude Code plugin (claude plugin install mobile-taste-skill) to get all six skills at once.
- When installing one skill manually, copy skills/_shared/ alongside it; every skill reads its references from ../_shared/.
- Let mobile-design-review be the first step on any existing app - its grep checklist finds slop tells faster than a from-scratch audit.
- Keep the MOBILE-DESIGN.md file in version control so other agents and later sessions stay on the same dials.
- For a new app, run mobile-nav-plan then mobile-design-system then mobile-taste, or just mobile-taste, which does light versions of both reads inline.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
