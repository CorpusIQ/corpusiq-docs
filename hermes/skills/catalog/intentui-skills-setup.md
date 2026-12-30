---
title: "Intent UI Skills - Component Convention Setup"
description: "intentui/skills: 0.2K combined installs across 1 listing; a skill that enforces Intent UI React component conventions."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/intentui-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "react", "component library", "ui conventions"]
---

# Intent UI Skills - Setup Guide

**Source:** [intentui/skills](https://www.skills.sh/intentui/skills) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 5 stars, no LICENSE file, `main` branch, last pushed 2026-06-14, a single `intentui/SKILL.md` with `rules/` for styling, forms, components, overlays, collections and CLI, 9 files.
**Category:** Frontend UI conventions (React and TypeScript component rules, semantic tokens, forms and overlays)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

intentui/skills enforces the Intent UI component library conventions when writing or reviewing React and TypeScript code. It pushes semantic color tokens over raw Tailwind colors, the intent variant prop over variant or color, and Intent UI components over raw HTML elements, plus correct form, overlay and collection patterns.

The skill ships a set of rule files covering styling, forms, components, overlays, collections and the shadcn CLI, so an agent gets the concrete patterns instead of guessing at the library's idioms.

## Installation

The GitHub README carries no `npx skills add` line; it describes the skill's rules and the shadcn CLI for installing missing components. The skills.sh listing command is:

```bash
npx skills add intentui/skills
```

The skill installs missing components from the registry through the shadcn CLI, which detects the package runner from the lockfile and reads the registry name from components.json, defaulting to @intentui.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| intentui | 193 | Enforce Intent UI conventions when writing or reviewing React components and UI code. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A component library only pays off if the code actually follows it, and the failure mode is mixed styles: some screens use semantic tokens, others raw Tailwind, some use Fieldset and others a div plus h1. This skill encodes those conventions as hard rules, so a Hermes agent writing React gets consistent, reviewable output without the human re-explaining the library each session.

The rules are specific enough to act on: never use raw Tailwind colors, use size-* instead of w-* h-* when equal, use cx for react-aria components and twMerge or twJoin for regular HTML, and use the intent prop for variants. Form and overlay composition get the same treatment, from Fieldset and FieldError to Modal, Sheet and Drawer subcomponents.

For an agent that writes code, the CLI rule is the practical bridge: when a component is missing from src/components/ui/, install it from the registry rather than hand-rolling markup, and never edit components.json.

## Usage

| You say | What happens |
|---|---|
| "Write a React form for me" | Loads intentui and uses Fieldset, Legend and FieldError instead of divs. |
| "Review this UI code" | Loads intentui and flags raw Tailwind colors and raw HTML elements. |
| "Add a modal to this page" | Loads intentui and composes Modal with its subcomponents. |
| "Fix my table rendering" | Loads intentui and uses items plus a render function instead of mapping. |
| "Install a missing component" | Loads intentui and fetches it from the registry via the shadcn CLI. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/intentui/skills/main/intentui/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| intentui | Pass | Pass | Pass |

The single indexed listing was sampled, with 3 Pass, 0 Warn and 0 Fail across the three scanners.

## Limitations

- Snapshot data, verified 2026-12-29: 193 combined installs across 1 indexed listing; 5 GitHub stars; no LICENSE file; last pushed 2026-06-14. Counts drift over time.
- No LICENSE file in the repository, so reuse terms are unclear.
- The single listing means no diversity of skill surface; everything rides on one SKILL.md plus its rule files.
- The skill is tied to the Intent UI library specifically, not a general React style guide.

## Related

- [affectUI - React UI for AI Agents Setup](/hermes/skills/catalog/flohoeller-affectui-setup)
- [Arco Design Skill - React and Vue Component Reference Setup](/hermes/skills/catalog/arco-design-arco-design-skill-setup)
- [Magic UI - Animated React Component Skill Setup](/hermes/skills/catalog/magicuidesign-magicui-setup)
- [Material UI Skills - React Component Library Setup](/hermes/skills/catalog/material-ui-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let the CLI install missing components instead of hand-writing them; it keeps the code aligned with the registry.
- Check semantic tokens first in review; raw Tailwind colors are the most common slip.
- Use the intent prop for variants, not variant or color, to keep components consistent.
- Keep NumberField and DatePicker for number and date inputs; the rules ban raw input types.
- Never edit components.json; the CLI manages it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
