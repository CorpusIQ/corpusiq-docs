---
title: "Craft - Design Engineering Concepts"
description: "gustavo-fior/craft: 0.9K combined installs across 1 indexed listing; a small collection of design engineering concepts for interfaces that feel right."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/craft-setup/"
robots: "index,follow"
last_updated: "2026-12-09"
tags: ["hermes skill", "agent skill", "skill setup", "design engineering", "ui craft", "typography"]
---

# Craft - Setup Guide

**Source:** [gustavo-fior/craft](https://www.skills.sh/gustavo-fior/craft) via skills.sh - 0.9K combined installs across 1 indexed listing; first seen December 9, 2026 (Dec 9 morning sweep)

**GitHub:** [gustavo-fior/craft](https://github.com/gustavo-fior/craft), 460 stars, no license file (GitHub metadata reads None; the README states MIT), branch main, last pushed 2026-10-15, not archived. The skill is skills/craft-design-engineering/SKILL.md with four references/ files (color, layout, motion, typography); the rest of the repo is a Next.js site with content/ MDX concepts and interactive src/components/demos.

**Category:** Design engineering concepts for typography, color, layout, motion, sound, and data.

**Quality Tier:** 🟡 Yellow. 3 Pass, 0 Warn, 0 Fail across 1 sampled skill; the repo ships no LICENSE file, so confirm the terms before reuse.

Craft is a small collection of design engineering concepts, live at craft.gustavofior.com, covering the details that make interfaces feel right: typography, color, layout, motion, sound, and data. It is a reference to read while building or reviewing UI components, hover and press states, borders, shadows, radius, icons, numbers, charts, and animations.

The single skill, craft-design-engineering, distills the site's concepts into an agent skill with four reference files, while the repo itself is a fully static Next.js site where each concept is an MDX file with an interactive demo. Reach for it when someone asks for polish, craft, or taste, or to make something "feel better".

## Installation

```bash
npx skills add gustavo-fior/craft
```

Or clone into your agent's skills directory:

```bash
git clone https://github.com/gustavo-fior/craft ~/.claude/skills/craft
```

The site itself runs with bun install and bun dev; concepts are added as .mdx files under content/<section>/.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| craft-design-engineering | 912 | Reference design engineering concepts for typography, color, layout, motion, sound, and data when building or reviewing UI components. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Craft is a compact, well-sourced reference of the small decisions that separate a finished interface from a default one - nested border radius, optical alignment, tabular numbers, curve smoothing, and shadows-not-borders - each grounded in a live interactive demo rather than asserted. That is a useful pattern for Hermes agents: instead of a large ruleset, it is a lookup table of specific techniques keyed by the thing being built (a button press, a chart, a scroll fade). The concepts are platform-agnostic design-engineering facts, so they compose with any generator rather than competing with one.

## Usage

| You say | What happens |
|---|---|
| Make this component feel better | The skill pulls the relevant concept (hover restraint, button press, easing) with its live demo as reference. |
| Review my UI for craft | It checks borders, shadows, radius, icons, and numbers against the concept library. |
| How should I round these nested cards | It applies the nested-border-radius concept instead of a uniform radius. |
| Add hover sounds to my app | It references interface-sfx and layering-sounds with the synthesized sound recipes. |
| Make my chart feel alive | It points at living-charts and curve-smoothing for data details. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/gustavo-fior/craft/main/skills/craft-design-engineering/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/gustavo-fior/craft
```

The SKILL.md and the skills.sh source page both resolve (both return 200).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-09) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| craft-design-engineering | Pass | Pass | Pass |

The single sampled listing passes all three auditors. 1 of 1 listings sampled. Note the repo ships no LICENSE file; the README states MIT, so confirm the terms before reuse.

## Limitations

- Snapshot data, verified 2026-12-09: 912 combined installs across 1 indexed listing; 460 GitHub stars; no license file; last pushed 2026-10-15. Counts drift over time.
- The repo ships no LICENSE file; GitHub metadata reads None and the README states MIT, so the license should be confirmed before reuse.
- The skill is a reference collection, not a generator: it supplies concepts and demos and expects the agent to apply them.
- The bundled fonts (Inter and Redaction) keep their own licenses (SIL OFL).
- Security verdicts are sampled on 1 of 1 listings.

## Related

- [Emil Kowalski Skills - Design Engineering Suite Setup](/hermes/skills/catalog/emilkowalski-skills-setup)
- [Checklist Design Skills - UI Review Checklists Setup](/hermes/skills/catalog/checklist-design-skills-setup)
- [Unslop - AI-Looking UI Redesign Skill Setup](/hermes/skills/catalog/heydamir-unslop-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the live site at craft.gustavofior.com to browse concepts before asking the agent to apply one.
- Ground each change in the matching concept name (nested-border-radius, optical-alignment, tabular-nums) so the reasoning is auditable.
- Treat the reference as a lookup table: pull the concept for the thing being built, not the whole library.
- Add a concept by dropping an .mdx file into content/<section>/ with title, description, section, order, and publishedAt frontmatter.
- Confirm the license before reuse; the repo has no LICENSE file even though the README states MIT.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
