---
title: "Swiss Design Skill - Swiss Style Tailwind System Setup"
description: "zeke/swiss-design-skill: 1.1K combined installs across 1 indexed listing; applies a Swiss International Style design system through Tailwind CSS."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/swiss-design-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-09"
tags: ["hermes skill", "agent skill", "skill setup", "design system", "tailwind", "swiss design"]
---

# Swiss Design Skill - Setup Guide

**Source:** [zeke/swiss-design-skill](https://www.skills.sh/zeke/swiss-design-skill) via skills.sh - 1.1K combined installs across 1 indexed listing; first seen December 9, 2026 (Dec 9 morning sweep)

**GitHub:** [zeke/swiss-design-skill](https://github.com/zeke/swiss-design-skill), 168 stars, MIT license, branch main, last pushed 2026-09-24, not archived. The skill lives under swiss-design/SKILL.md with references/ (components, design-system, prompting, tailwind-config); the rest of the repo is a demo website/ with inspiration imagery and a webreel preview.

**Category:** Swiss International Style design system applied through Tailwind CSS.

**Quality Tier:** 🟡 Yellow. 2 Pass, 1 Warn, 0 Fail across 1 sampled skill; swiss-design carries a Snyk Warn.

swiss-design-skill is a Swiss International Style design system for AI agents: grotesque typography, a rigorous grid, generous whitespace and restrained color, all expressed through Tailwind CSS. The skill implements IBM Plex Sans typography, a stone color palette, opacity-based hierarchy, a 12-column grid and generous whitespace.

It is a single listing with 1,105 installs. The design principles are explicit: grid first on a 12-column, 8px base unit; whitespace as structure with a py-24 minimum; opacity rather than hue for hierarchy; one accent color (Swiss red #C8102E by default, swappable for cobalt, golden or forest); and body text capped at a 60-character measure.

## Installation

```bash
npx skills add zeke/swiss-design-skill
```

Or clone and copy the skill directory manually:

```bash
gh repo clone zeke/swiss-design-skill
cp -r swiss-design-skill/swiss-design ~/.config/opencode/skills/
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| swiss-design | 1,105 | Apply a Swiss International Style design system via Tailwind CSS to style pages, clean up UI, and establish a structured grid and typography. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Swiss design is a system of constraints, which makes it unusually well-suited to an agent that needs a reproducible look without taste in the loop. swiss-design encodes the decisions as tokens and rules: opacity-based hierarchy (text-stone-900/70, never text-stone-500), a 12-column grid on an 8px base, one accent color, and a 60-character measure. An agent told to "make this look great" gets a concrete system to apply rather than a style to imitate. The references/ split the system into a token reference, component patterns, a paste-ready Tailwind config and prompting guidance for applying the system to existing pages, so the agent can load exactly the file it needs.

## Usage

| You say | What happens |
|---|---|
| Apply the swiss-design skill to this page | The agent applies IBM Plex Sans, the stone palette, opacity hierarchy, a 12-column grid and generous whitespace. |
| Clean up this UI using swiss design principles | It restructures the layout around the grid and whitespace rules rather than repainting colors. |
| Make this look great, use the Swiss style | It applies the full system, including the one-accent rule and the narrow measure. |
| Give me the Tailwind config for the system | It reads tailwind-config.md and produces a paste-ready config. |
| Restyle an existing page into the system | prompting.md guides applying the system onto current markup without a rewrite. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/zeke/swiss-design-skill/main/swiss-design/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/zeke/swiss-design-skill
```

The SKILL.md and the skills.sh source page both resolve (both return 200).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-09) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| swiss-design | Pass | Pass | Warn |

The single sampled listing passes Gen Agent Trust Hub and Socket; Snyk flags a warning. 1 of 1 listings sampled.

## Limitations

- Snapshot data, verified 2026-12-09: 1,105 combined installs across 1 indexed listing; 168 GitHub stars; MIT license; last pushed 2026-09-24. Counts drift over time.
- Snyk reports a warning on the listing, so re-check the security page before production use.
- The skill is a styling system, not a component library; it provides tokens and patterns rather than ready-made components.
- Typography defaults to IBM Plex Sans loaded from Google Fonts, which pulls a third-party font at runtime.
- The demo website and inspiration image set are separate from the skill and add weight to the repo.

## Related

- [Checklist Design Skills - UI Review Checklists Setup](/hermes/skills/catalog/checklist-design-skills-setup)
- [Emil Kowalski Skills - Design Engineering Suite Setup](/hermes/skills/catalog/emilkowalski-skills-setup)
- [Resend Design Skills - Brand Identity Assets Setup](/hermes/skills/catalog/resend-design-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install manually with cp -r into ~/.config/opencode/skills/ if you do not use the skills CLI.
- Start from the design-system.md token reference and the paste-ready tailwind-config.md rather than restyling by hand.
- Keep the one-accent rule: Swiss red is the default, but swap to cobalt, golden or forest per project.
- Apply opacity for hierarchy rather than switching hues, so the palette stays restrained.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
