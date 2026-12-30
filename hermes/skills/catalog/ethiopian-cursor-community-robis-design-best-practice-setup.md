---
title: "Robi Design Best Practice - UI Design Principles Skill Setup"
description: "ethiopian-cursor-community/robis-design-best-practice: 0.1K combined installs; Robi's UI design principles for beautiful, accessible interfaces."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ethiopian-cursor-community-robis-design-best-practice-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "ui design", "accessibility", "color theory"]
---

# Robi Design Best Practice - Setup Guide

**Source:** [ethiopian-cursor-community/robis-design-best-practice](https://www.skills.sh/ethiopian-cursor-community/robis-design-best-practice) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 3 stars, no LICENSE file, `main` branch, last pushed 2026-01-24, single skill at `robis-design-best-practice/SKILL.md` with an `examples.md`, 5 files.
**Category:** UI/UX design (color, spacing, border radius, shadows, animation, layout)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Robi's Design Best Practice skill teaches AI coding agents beautiful, accessible UI design principles, drawn from Robi's Bespoke UI presentation. It covers color theory (HSL, WCAG, halation), a 4px spacing system, concentric border radius, icon consistency, shadow alternatives for dark mode and smooth micro-interactions.

The skill lives under the ethiopian-cursor-community org, while the README installs it from the original author's repo. It pairs a SKILL.md checklist with an examples.md of Tailwind palettes, dark mode adjustments, spacing utilities and Framer Motion animation examples.

## Installation

```bash
npx skills add robimez/robi-design-best-practice
```

The README installs from the original author's repo (robimez). The skills.sh listing for this fork is `npx skills add ethiopian-cursor-community/robis-design-best-practice`. You can also add the skill folder manually to your `.cursor/skills/` directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| robis-design-best-practice | 109 | Apply Robi's UI design principles: low-saturation color, 4px spacing, concentric border radius, icon consistency, border-based dark mode and smooth micro-interactions. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

UI output from an agent tends to fail in predictable ways: oversaturated "purple internet" palettes, pure black and white, mixed icon weights and linear animations. This skill encodes the fixes (20-40% saturation, tinted blacks, consistent icon weights, cubic-bezier easings) as a checklist an agent can apply before shipping a component.

It also pushes accessibility first: WCAG AAA contrast, dual encoding and halation prevention, plus layout alternatives beyond tables and cards (Kanban, Bento, Timeline, Masonry). For a Hermes agent building interfaces, that turns "make it look nice" into concrete, testable rules.

## Usage

| You say | What happens |
|---|---|
| "Create a card component following Robi's design principles" | Applies low-saturation color, 4px spacing and consistent icons to the card. |
| "Review this UI for design best practices" | Checks contrast, spacing, icon weights and animation easings against the checklist. |
| "Generate a low-saturation palette for dark mode" | Produces tinted blacks and desaturated accents instead of pure colors. |
| "Help me fix the spacing in this component" | Normalizes spacing to the 4px system. |
| "Make my buttons and toasts feel premium" | Applies smooth easings and micro-interactions. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ethiopian-cursor-community/robis-design-best-practice/main/robis-design-best-practice/SKILL.md | head -8
```

After installing, confirm the skill landed in the agent's skills directory and read its frontmatter description.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| robis-design-best-practice | Pass | Pass | Pass |

The single sampled skill carries 3 Pass across the three scanners.

## Limitations

- Snapshot data, verified 2026-12-29: 109 combined installs across 1 indexed listing; 3 GitHub stars; no LICENSE file; last pushed 2026-01-24. Counts drift over time.
- The tree carries no LICENSE file, though the README states MIT; treat licensing as unresolved.
- This is a community fork; the README installs from the original author's repo (robimez) rather than this org.
- One indexed listing only, with a 2026-01-24 last push; recent activity is limited.

## Related

- [DesignSkills - Design Thinking for Agents Setup](/hermes/skills/catalog/abhsin-designskills-setup)
- [DesignTaste Skill - Real Inspiration for Agents Setup](/hermes/skills/catalog/ethanplusai-designtaste-setup)
- [Claude Code UI UX Skill - AI Design Intelligence Setup](/hermes/skills/catalog/nicohodt-claude-code-ui-ux-skill-setup)
- [Planetabhi Skills - Design Craft and Writing Setup](/hermes/skills/catalog/planetabhi-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Apply the checklist before shipping a component, not after; it catches oversaturation and mixed icon weights early.
- Keep saturation at 20-40% and tint blacks and whites to prevent halation.
- In dark mode, prefer borders and color shifts over shadows.
- Use smooth cubic-bezier easings instead of linear animations.
- Study Linear, Notion and Supabase (the resources the skill recommends) to develop taste.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
