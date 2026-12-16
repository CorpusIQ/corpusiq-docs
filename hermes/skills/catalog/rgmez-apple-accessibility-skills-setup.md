---
title: "Apple Accessibility Skills - SwiftUI and AppKit Audit Setup"
description: "rgmez/apple-accessibility-skills: 1.2K combined installs across 3 listings; accessibility audit skills for SwiftUI, UIKit, and AppKit."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rgmez-apple-accessibility-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "accessibility", "swiftui", "apple"]
---

# Apple Accessibility Skills - Setup Guide

**Source:** [rgmez/apple-accessibility-skills](https://www.skills.sh/rgmez/apple-accessibility-skills) via skills.sh - 1.2K combined installs across 3 indexed listings; first seen Dec 15, 2026 (evening sweep)
**GitHub:** 34 stars, MIT license, `main` branch, last pushed 2026-11-14, skill directories under `skills/` with platform checklists and adapter docs.
**Category:** Apple accessibility auditing
**Quality Tier:** 🟢 Green. 3 of 3 sampled skills, 3 scanners each: 9 Pass, 0 Warn, 0 Fail.

`rgmez/apple-accessibility-skills` ships three audit skills for Apple UI frameworks: SwiftUI, UIKit, and AppKit. Each returns P0/P1/P2 findings with patch-ready fixes and manual verification steps.

The skills cover VoiceOver, Voice Control, Switch Control, keyboard navigation, and Dynamic Type, plus semantic labels, traits, grouping, reading order, and custom actions, and WWDC26 / OS 27 readiness for resizable layouts, iPhone Mirroring, Liquid Glass, and non-touch interaction paths. The suite is the only one in this batch with a fully clean security scan.

## Installation

Install one skill per platform audit with the skills.sh CLI:

```bash
npx skills add rgmez/apple-accessibility-skills@swiftui-accessibility-auditor
npx skills add rgmez/apple-accessibility-skills@uikit-accessibility-auditor
npx skills add rgmez/apple-accessibility-skills@appkit-accessibility-auditor
```

List what is installed and refresh:

```bash
npx skills list rgmez/apple-accessibility-skills
npx skills update
```

Cursor users can clone the repo and point at `skills/` as the skill source, applying one platform skill per audit.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| swiftui-accessibility-auditor | 472 | Audit SwiftUI views on iOS, iPadOS, and macOS for VoiceOver, Dynamic Type, keyboard focus, and semantic structure issues, returning P0/P1/P2 findings with patch-ready fixes. |
| appkit-accessibility-auditor | 361 | Audit macOS AppKit interfaces for VoiceOver, keyboard navigation, focus order, and semantic structure issues, returning P0/P1/P2 findings with patch-ready fixes. |
| uikit-accessibility-auditor | 328 | Audit UIKit screens on iOS and iPadOS for VoiceOver, Dynamic Type, Voice Control, Switch Control, and semantic structure issues, returning P0/P1/P2 findings with patch-ready fixes. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Most accessibility bugs are not caused by bad intentions; they happen because semantics are implicit, review focus stays on visuals, and nobody writes down what must stay usable with assistive tech. These skills turn that gap into a repeatable audit.

A Hermes agent told to "make this screen accessible" gets a severity-ranked findings list plus minimal, localized fixes instead of generic best-practice advice. The skills are explicit about non-goals: no architecture rewrites, no re-styling for preference, and no blind accessibility-modifier additions, which keeps the change surface small and reviewable.

Each skill pairs its findings with a platform checklist and manual verification steps, so the output is not just code but a verification path. For a builder audience, the clean green scan across all three scanners is a signal that the skills themselves carry no flagged supply-chain risk.

## Usage

| You say | What happens |
|---|---|
| "Audit this SwiftUI view for accessibility" | swiftui-accessibility-auditor returns P0/P1/P2 findings, patch-ready snippets, and a manual checklist. |
| "Audit this UIKit screen for accessibility" | uikit-accessibility-auditor returns severity-ranked findings with patch-ready changes and manual verification steps. |
| "Audit this AppKit window" | appkit-accessibility-auditor checks VoiceOver, keyboard navigation, focus order, and semantic structure. |
| "Check for VoiceOver issues in this view" | The auditor flags missing labels, traits, and reading-order problems. |
| "Apply only P0 and P1 fixes" | The skill keeps fixes minimal and localized, leaving copy and layout untouched unless accessibility requires it. |

## Verification

Probe the skills before installing. All three SKILL.md files and the README return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/rgmez/apple-accessibility-skills/main/skills/swiftui-accessibility-auditor/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/rgmez/apple-accessibility-skills/main/skills/appkit-accessibility-auditor/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/rgmez/apple-accessibility-skills/main/skills/uikit-accessibility-auditor/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/rgmez/apple-accessibility-skills/main/README.md | head -20
```

Each skill lives at `skills/<name>/SKILL.md` with a `checklist.md` and a `references/apple-updates.md`. Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| swiftui-accessibility-auditor | Pass | Pass | Pass |
| appkit-accessibility-auditor | Pass | Pass | Pass |
| uikit-accessibility-auditor | Pass | Pass | Pass |

The sample covers 3 of 3 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 1,161 combined installs across 3 indexed listings; 34 GitHub stars; MIT; last pushed 2026-11-14. Counts drift over time.
- The skills audit and propose fixes; they do not rewrite architecture or restyle UI, and every finding still needs manual verification.
- The suite is small and Apple-only: three skills for SwiftUI, UIKit, and AppKit, with no coverage of web or cross-platform accessibility.
- Findings are only as good as the screen you point them at, so run one audit per real screen rather than treating it as a static linter.

## Related

- [Inclusive Design Skills - Accessibility Design Setup](/hermes/skills/catalog/inclusive-design-skills-setup)
- [Prisma Labs Apple Skills - iOS 26 and SwiftUI Setup](/hermes/skills/catalog/prisma-labs-apple-skills-setup)
- [Apple Design Skill - HIG Review Across Frameworks](/hermes/skills/catalog/apple-design-skill-setup)
- [SwiftUI Pro - Apple UI Development Skill](/hermes/skills/catalog/twostraws-swiftui-pro-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Apply only P0 and P1 findings first, then validate with the matching checklist.md.
- Run one audit request per real screen rather than auditing a whole project in a single pass.
- Keep fixes minimal and localized; do not change copy or layout unless accessibility requires it.
- Use the routing helper in AGENTS.md to pick the right framework skill before starting.
- Read docs/review-red-flags.md before reviewing generated findings so known anti-patterns are caught early.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
