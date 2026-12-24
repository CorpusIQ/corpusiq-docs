---
title: "Batu Skills - UI Craft and Motion for Web Apps Setup"
description: "batuhankarasakal/skills: 2.4K combined installs across 30 listings; zero-dependency UI craft and motion skills for building polished web interfaces."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/batuhankarasakal-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "ui craft", "motion design", "frontend"]
---

# Batu Skills - Setup Guide

**Source:** [batuhankarasakal/skills](https://www.skills.sh/batuhankarasakal/skills) via skills.sh - 2.4K combined installs across 30 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 137 stars, MIT license, `main` branch, last pushed 2026-12-24, 30 skills under `skills/<name>/SKILL.md`, each shipping a zero-dependency runtime, a CSS file and a checker script, 169 files.
**Category:** UI craft / interface motion and interaction details (zero-dependency web UI runtimes)
**Quality Tier:** 🟠 Orange. 20 of 30 sampled skills, 3 scanners each: 54 Pass, 5 Warn, 1 Fail.

Batu's skills (batuhankarasakal/skills) is a collection of 30 design-and-build micro-skills for web interfaces. Each one takes a single interaction problem, from drag physics and chart motion to UX writing and letter casing, and turns it into a precise recipe plus a zero-dependency runtime and a checker that scans a codebase for the classic misses.

The skills read like a distilled craft playbook: buttons that sink and spring back, bottom sheets that follow the finger and close on a flick, skeletons shaped exactly like their content, and tables that sort without redrawing. Because every runtime is dependency-free, the agent can paste working CSS and JavaScript into a project without pulling a framework along.

## Installation

Install the full suite from the skills.sh listing:

```bash
npx skills add batuhankarasakal/Skills
```

Or install a single skill:

```bash
npx skills add batuhankarasakal/Skills --skill ui-casing
```

The repository is also a Claude Code plugin marketplace:

```text
/plugin marketplace add batuhankarasakal/Skills
/plugin install batu-skills@batu-skills
```

For Codex, invoke an installed skill with `$your-skill-name`; for Claude Code, use `/your-skill-name`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| responsive-strategy | 150 | Make a product work at every size from the content out, with content-based breakpoints and container queries. |
| ux-writing | 148 | Write and review interface copy like a senior content designer, with a copy linter and checker. |
| table-behaviors | 127 | Make data tables behave like a crafted product: sticky headers, sorting, resizing and a keyboard grid. |
| dimensional-icons | 127 | Generate a consistent set of Airbnb-style 3D icons and animate them with a web component. |
| perceived-speed | 102 | Make a product feel fast with skeletons, spinners, optimistic updates and image reveal. |
| line-illustrations | 99 | Draw Linear-style monochrome line illustrations as JSON path geometry rendered to SVG. |
| interaction-states | 99 | Make every control answer the user at every moment: hover, press, focus, loading and errors. |
| date-craft | 99 | Make date and time input understand people: natural-language parsing and a range calendar. |
| surface-morph | 96 | Make surfaces open from where they came from, with correct transform-origin and shared elements. |
| text-motion | 93 | Make text that changes feel crafted: rolling digits, hero swaps and streaming reveal. |
| drag-physics | 92 | Make anything you drag follow the finger 1:1 with momentum, springs and snap points. |
| editor-craft | 90 | Make a rich-text editor feel like Notion or Linear: slash menu, toolbar, mentions and markdown. |
| focus-flow | 86 | Make a product fully usable from the keyboard, with focus that always lands somewhere sensible. |
| ui-casing | 85 | Keep the letter case of UI text consistent, find the convention, and fix strings that break it. |
| chart-motion | 85 | Make charts move with the data instead of redrawing, with a zero-dependency SVG runtime. |
| toast-stack | 83 | Make notifications feel crafted: stacking, fan-out, timers, promise toasts and undo. |

The remaining 14 indexed listings range from 27 to 81 installs.

## Why This Matters for Hermes Agents

Interface details are where hand-written frontend code most often falls apart, and they are hard to encode as general rules. These skills turn each detail into a concrete, reviewable recipe, so a Hermes agent producing UI code can follow one instead of improvising hover timing, focus rings or drag physics from memory.

The checker scripts are the part most agents should reuse directly. A skill like perceived-speed does not just describe good loading states; its checker measures real CLS and LCP in headless Chrome and finds images without dimensions and spinners that flash. Wiring that kind of verification into a build loop catches the regressions that demos never show.

For a builder, the suite is also a catalogue of testable micro-behaviors. You can install only the skills a project needs and leave the other twenty-five out of context, which keeps prompt overhead low while still covering the motion, accessibility and copy details that decide whether an interface feels finished.

## Usage

| You say | What happens |
|---|---|
| "Make my dashboard charts stop jumping on range change" | Loads chart-motion and applies axis and line transitions that move with the data. |
| "Fix the copy in this signup flow" | Loads ux-writing and rewrites buttons, errors and empty states like a content designer. |
| "This bottom sheet feels laggy" | Loads drag-physics and replaces the listeners with momentum-based snapping. |
| "Add Airbnb-style icons to my tab bar" | Loads dimensional-icons and generates and animates a consistent 3D icon set. |
| "Make this page feel faster without touching the server" | Loads perceived-speed and adds skeletons, delayed spinners and optimistic updates. |
| "Audit this table component" | Loads table-behaviors and flags div tables, missing aria-sort and blank-on-refetch. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/batuhankarasakal/skills/main/skills/ui-casing/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/batuhankarasakal/skills/main/skills/chart-motion/SKILL.md | head -12
```

After installing, read a skill's frontmatter `description` to confirm the trigger wording, and run its `check-<name>.mjs` script against your codebase to see the misses it finds.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| responsive-strategy | Pass | Pass | Pass |
| ux-writing | Pass | Pass | Warn |
| table-behaviors | Pass | Pass | Pass |
| dimensional-icons | Pass | Pass | Pass |
| perceived-speed | Pass | Pass | Warn |
| line-illustrations | Pass | Pass | Warn |
| interaction-states | Pass | Pass | Pass |
| date-craft | Pass | Pass | Pass |
| surface-morph | Pass | Pass | Pass |
| text-motion | Pass | Pass | Pass |
| drag-physics | Pass | Pass | Pass |
| editor-craft | Pass | Warn | Fail |
| focus-flow | Pass | Pass | Pass |
| ui-casing | Pass | Pass | Warn |
| chart-motion | Pass | Pass | Pass |
| toast-stack | Pass | Pass | Pass |
| media-controls | Pass | Pass | Pass |
| resizable-panels | Pass | Pass | Pass |
| marquee-select | Pass | Pass | Pass |
| smart-guides | Pass | Pass | Pass |

The sample covers 20 of 30 indexed listings, with 54 Pass, 5 Warn and 1 Fail. Every skill passes Gen Agent Trust Hub; the flags are Socket and Snyk only. editor-craft carries the single Fail (Snyk) and a Socket Warn, and four skills carry a Snyk Warn (ux-writing, perceived-speed, line-illustrations, ui-casing). These are prompt-and-CSS skills with zero-dependency runtimes, so the risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 2,389 combined installs across 30 indexed listings; 137 GitHub stars; MIT; last pushed 2026-12-24. Counts drift over time.
- Fourteen of the 30 indexed listings sit below the 83-install cutoff and are summarized in the tail line rather than described per-skill.
- Each skill ships its own zero-dependency runtime, so a project that installs many skills carries several overlapping helper libraries.
- The skills are opinionated recipes tuned to a specific craft standard; they are not framework components and expect you to paste and adapt.
- The repository organization is inspired by Jakub Krehel's skills, but the skill content is original to this author.

## Related

- [Julianromli Skills - Frontend and Product Craft](/hermes/skills/catalog/julianromli-ai-skills-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Auto-Editor Skills - Video & Audio Editing Setup](/hermes/skills/catalog/auto-editor-setup)
- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills a project needs; carrying all 30 duplicates runtimes and bloats context.
- Run each skill's checker script in CI, not just during development, to catch regressions early.
- Pair focus-flow with interaction-states and ux-writing for a keyboard-and-copy pass in one sweep.
- Use chart-motion and perceived-speed together on dashboards; the two cover most loading and data-change jank.
- Read each SKILL.md frontmatter description before relying on a skill, since the trigger wording is what loads it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
