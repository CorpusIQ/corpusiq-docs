---
title: "design.how - Design Systems and UI Skills Setup"
description: "arla6ka/design.how: 5.8K combined installs across 86 listings; design systems, UI review, token mapping, and motion visuals for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/arla6ka-design-how-setup/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skill setup", "design systems", "ui review", "design tokens", "motion"]
---

# design.how - Setup Guide

**Source:** [arla6ka/design.how](https://www.skills.sh/arla6ka/design.how) via skills.sh - 5.8K combined installs across 86 indexed listings; first seen December 8, 2026 (Dec 8 morning sweep)

**GitHub:** [arla6ka/design.how](https://github.com/arla6ka/design.how), 669 stars, MIT license, branch main, last pushed 2026-11-18, not archived. The 1,319-file tree ships 85 SKILL.md files: nine core skills under skills/<name>/SKILL.md, four shadcn design systems under systems/<name>/SKILL.md (Glaze, Lime, Quartz, Sodium), and 72 visual vault skills under vault/<name>/skill/SKILL.md, plus per-skill references/, scripts/, evals/ and assets/.

**Category:** Design systems, UI review, token mapping, and visual and motion generation skills for coding agents.

**Quality Tier:** 🟠 Orange. 26 Pass, 9 Warn, 1 Fail across 12 sampled skills; migrate-design-system carries a Snyk Fail.

arla6ka/design.how is a design-toolkit repo for coding agents, published from design.how. It installs every skill into Claude Code, Cursor, Codex, or any agent that reads Agent Skills. The nine core skills cover the design-system lifecycle: design-system-boss is the entry point that reads an app and runs the others in order, and build-design-system, migrate-design-system, token-mapping, component-docs and ui-review handle building, migrating, token auditing, documenting and reviewing. make-font, make-motion and make-logo stand on their own for generating a font, a motion graphics video, or a logo.

The design-system skills share one glossary and one taste file (defaults for bans, widths and voice) that ship inside build-design-system, so you install it next to any skill you add alone. Four opinionated systems (Glaze for AI products, Lime for consumer apps, Quartz for AI agents and developer tools, Sodium for infrastructure and data tools) each install with shadcn and bring their own skill. The 72-skill vault covers text and motion visuals an agent can build into a page.

## Installation

```bash
npx skills@latest add https://design.how
```

The same set installs from GitHub with `npx skills@latest add arla6ka/design.how`. Install individual skills with `--skill`, keeping build-design-system for the shared glossary and taste file:

```bash
npx skills@latest add arla6ka/design.how --skill build-design-system --skill ui-review
```

Vault visuals install one at a time from their own URL:

```bash
npx skills add https://design.how/vault/warp-type
```

In Claude Code they also install as a plugin:

```text
/plugin marketplace add arla6ka/design.how
/plugin install design-system-skills@design-how
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| build-design-system | 779 | Build a design system, or one phase of it, from the UI an app already ships: extract tokens, add states, replace hardcoded colors. |
| ui-review | 765 | Critique a screen, flow, prototype or running build, accessibility included, and rank what is broken. |
| token-mapping | 754 | Report how hardcoded style values map onto the project's existing design tokens; it never edits. |
| design-system-boss | 744 | Run vague whole-app design system asks on an app that already ships UI; picks a playbook and runs the others in order. |
| component-docs | 741 | Write one component's documentation entry from its code, stories and real call sites. |
| migrate-design-system | 733 | Move an app onto an existing design system: rollouts, adoption audits, moving screens onto components. |

The remaining 80 indexed listings range from 7 to 225 installs.

## Why This Matters for Hermes Agents

design.how turns the full design-system lifecycle into skills an agent can execute in order, with design-system-boss as the router that picks the right playbook for a vague ask. The token-mapping and component-docs split is worth copying: one skill that reports drift between hardcoded values and tokens, and another that documents a component from real call sites, so neither overreaches. ui-review bakes accessibility into the review pass instead of treating it as a separate check. For builders who ship agent-facing UIs, the four shadcn systems plus the vault are a ready reference for components and text and motion effects an agent can drop into a page. The main friction is toolchain: make-font and make-logo need Python with native dependencies, and build-design-system and migrate-design-system need Playwright and a Chromium for screenshots, so those skills are heavier to run than the CSS-only ones.

## Usage

| You say | What happens |
|---|---|
| Our UI is a mess, fix it | design-system-boss reads the app, picks a playbook, and runs the other skills in order, ending with one flow migrated and a CI check. |
| Check this page before I ship | ui-review critiques the screen or flow, accessibility included, and ranks what is broken. |
| Are we using our tokens here | token-mapping reports how hardcoded colors and values map onto existing design tokens; it never edits. |
| Extract tokens from the app | build-design-system builds one phase of a system from the shipped UI, extracting tokens and adding states. |
| Migrate the app to our design system | migrate-design-system moves screens onto the existing system and audits adoption. |
| Make me a logo | make-logo builds a logo book of six directions from shapes, open fonts, and Are.na references. |
| Make a launch video for this | make-motion roasts the idea, scripts it in beats, and renders an MP4 in Remotion with music made in code. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/arla6ka/design.how/main/README.md | head -40
curl -sL https://raw.githubusercontent.com/arla6ka/design.how/main/skills/build-design-system/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/arla6ka/design.how
```

The README, the build-design-system SKILL.md, and the skills.sh source page all resolve (the two raw paths and the source page return 200).

## Security

skills.sh verdicts for sampled skills (verified December 8, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| build-design-system | Pass | Pass | Warn |
| ui-review | Pass | Pass | Warn |
| token-mapping | Pass | Pass | Pass |
| design-system-boss | Pass | Pass | Warn |
| component-docs | Pass | Pass | Pass |
| migrate-design-system | Pass | Pass | Fail |
| make-font | Pass | Pass | Warn |
| make-logo | Pass | Warn | Warn |
| make-motion | Pass | Pass | Warn |
| ai-lights | Pass | Pass | Pass |
| design-review | Pass | Pass | Warn |
| quartz | Pass | Pass | Warn |

26 of 36 verdict cells pass; the non-Pass cells are one Socket Warn (make-logo), eight Snyk Warns, and one Snyk Fail (migrate-design-system). Only 12 of the 86 listings were sampled.

## Limitations

- Snapshot data, verified December 8, 2026: 5,785 combined installs across 86 indexed listings; 669 GitHub stars; MIT license; last pushed 2026-11-18. Counts drift over time.
- The index and the tree diverge in layout: listings are indexed under flat names, but the files live in three different trees (skills/, systems/, vault/), so the skills.sh listing name and the in-repo path are not always the same shape.
- make-font and make-logo pull in a long native dependency list (fonttools, uharfbuzz, skia-pathops, resvg-py, potrace for make-logo); build-design-system and migrate-design-system need Playwright plus a Chromium or Chrome for screenshots.
- Only 12 of 86 listings carry a skills.sh security verdict; the other 74 are unscanned.
- The shared glossary and taste file ship inside build-design-system, so a single-skill install of ui-review or token-mapping does not carry the shared conventions unless you add build-design-system too.

## Related

- [Design Project Skills - Design Systems and A11y Setup](/hermes/skills/catalog/thedesignproject-agent-skills-setup)
- [Inclusive Design Skills - Accessibility Design Setup](/hermes/skills/catalog/inclusive-design-skills-setup)
- [Color Expert - Color Science for Design Agents](/hermes/skills/catalog/meodai-color-expert-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with design-system-boss for vague whole-app asks; it picks the playbook and runs the other skills in order.
- Install build-design-system alongside any skill you add alone, since it ships the shared glossary.md and taste.md.
- Replace taste.md with your own file to carry your team's bans, widths, and voice defaults.
- Keep Node 18+ and a Chromium ready before running build-design-system or migrate-design-system, which take screenshots.
- In Claude Code, install the plugin instead of a flat copy so it follows the repo as it updates.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
