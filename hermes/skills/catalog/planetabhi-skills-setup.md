---
title: "Planetabhi Skills - Design Craft and Writing Setup"
description: "planetabhi/skills: 0.7K combined installs across 9 listings; design-craft skills for responsive UI, motion, keyboard accessibility and writing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/planetabhi-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "responsive design", "accessibility", "motion", "writing"]
---

# Planetabhi Skills - Setup Guide

**Source:** [planetabhi/skills](https://www.skills.sh/planetabhi/skills) via skills.sh - 0.7K combined installs across 9 indexed listings; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 1 star, NOASSERTION license, `main` branch, last pushed 2026-11-17, one skill per folder under `skills/<name>/SKILL.md` with a `reference/` subfolder, 82 files.
**Category:** Web design craft (responsive design, motion, accessibility) and writing (docs, prose).
**Quality Tier:** 🟡 Yellow. 9 of 9 sampled skills, 3 scanners each: 26 Pass, 1 Warn, 0 Fail.

planetabhi/skills is a small set of design-craft Agent Skills by @planetabhi. The skills cover responsive design, web UI motion, keyboard accessibility and hand-drawn SVG, plus writing aids (a docs style guide, a self-editing checklist and lyrical prose) and a ship gate that reviews a UI diff before commit.

The README is a short text file that lists eight skills and one install command. skills.sh indexes nine listings: the extra listing, ship-ui, has no directory in the current tree and no README entry. Each skill is one folder under skills/ with a reference/ subfolder of rule files.

## Installation

Install every skill with one command:

```bash
npx skills add planetabhi/skills
```

The README carries no per-skill command or plugin instructions; the single all-skills command is all it documents.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| responsive-design | 119 | Content-first, mobile-first CSS that works across screen sizes and input methods. |
| writing-checklist | 113 | Guided self-editing checklist that turns a rough draft into clear, punchy prose. |
| docs-style-guide | 113 | Applies and reviews a writing style guide for product docs and tutorials. |
| keyboard-accessibility | 100 | Keyboard-only operation for interactive UI, targeting WCAG 2.2 Level AA. |
| motion-design | 94 | Dependency-free, Baseline-first web UI motion with the Web Animations and View Transitions APIs. |
| ship-this | 69 | Reviews a UI diff for design-craft regressions, then writes the commit message and PR description. |
| lyrical-prose | 22 | Rewrites or generates English text in a lyrical, contemplative prose style. |
| ship-ui | 18 | Indexed listing with no directory in the current tree and no README entry. |
| hand-drawn-svg | 12 | Turns SVG icons and path data into a hand-drawn, sketchy look with the kalakar package. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

Design craft is where most "it works but feels off" feedback lands, and the checks are concrete: a layout that breaks on a phone, an animation that ignores reduced motion, a dropdown that traps the keyboard, prose that drifts between voices. This suite packages those checks as small skills an agent can load per task, each with a reference file of rules rather than prose opinions.

The ship gate is the useful glue for builders: ship-this reviews the diff for accessibility, motion, responsive and visual drift before anything is committed, and writes the commit message and pull request description to match the repository's conventions. That makes it a last line of defense in a design-to-build-to-ship pipeline.

The accessibility and motion skills are explicitly Baseline-first and framework-agnostic, so they apply to vanilla CSS as well as React, and they target WCAG 2.2 AA rather than a vendor's idea of polish.

## Usage

| You say | What happens |
|---|---|
| "Make this layout work on phones and tablets" | responsive-design applies content-first, mobile-first CSS across breakpoints. |
| "Animate this card entrance" | motion-design builds Baseline-first motion with reduced-motion fallbacks. |
| "Audit this UI for keyboard access" | keyboard-accessibility checks tab order, focus and widget keys to WCAG 2.2 AA. |
| "Review my writing before I send it" | writing-checklist runs the draft against intent and reader. |
| "Ship this UI change" | ship-this reviews the diff for regressions and writes the commit and PR text. |
| "Make this icon look hand-drawn" | hand-drawn-svg renders a sketchy SVG via the kalakar package. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/planetabhi/skills/main/skills/responsive-design/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/planetabhi/skills/main/skills/keyboard-accessibility/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| responsive-design | Pass | Pass | Pass |
| writing-checklist | Pass | Pass | Pass |
| docs-style-guide | Pass | Pass | Pass |
| keyboard-accessibility | Pass | Pass | Pass |
| motion-design | Pass | Pass | Pass |
| ship-this | Pass | Pass | Pass |
| lyrical-prose | Pass | Pass | Pass |
| ship-ui | Pass | Pass | Pass |
| hand-drawn-svg | Pass | Pass | Warn |

The sample covers all 9 indexed listings, with 26 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn cell is hand-drawn-svg under Snyk; every other cell is Pass.

## Limitations

- Snapshot data, verified 2026-12-27: 660 combined installs across 9 indexed listings; 1 GitHub star; NOASSERTION; last pushed 2026-11-17. Counts drift over time.
- ship-ui is indexed but has no directory in the current tree and no README entry; treat its provenance as unresolved.
- The repository ships a LICENSE file, but GitHub reports the license as NOASSERTION (no recognized SPDX identifier); licensing is unclear.
- keyboard-accessibility carries no frontmatter description in the repository snapshot; its Use For cell above is grounded in the skill's own SKILL.md reference map (WCAG 2.2 AA keyboard rules).
- With one star and nine listings this is a small personal suite; review the rules before adopting them as project standards.

## Related

- [Responsive Craft Skill - Responsive Design Setup](/hermes/skills/catalog/kylezantos-responsive-craft-setup)
- [Accessibility Skills - WCAG 2.2 Agent Skill Suite Setup](/hermes/skills/catalog/mgifford-accessibility-skills-setup)
- [Inclusive Design Skills - Accessibility Design Setup](/hermes/skills/catalog/inclusive-design-skills-setup)
- [AccessLint Skills - WCAG 2.2 Accessibility Audit Suite Setup](/hermes/skills/catalog/accesslint-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run ship-this as the last gate in the design-to-build-to-ship pipeline; it reviews the diff before anything is committed.
- Use keyboard-accessibility on any interactive UI, not just a11y audits; never ship an element that cannot be operated by keyboard alone.
- Prefer motion-design for simple animations: it is Baseline-first and dependency-free, so it adds no framework weight.
- Treat writing-checklist as the self-edit pass and docs-style-guide as the product-docs consistency pass.
- hand-drawn-svg supports deterministic seeds, so the same input reproduces the same sketchy output.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
