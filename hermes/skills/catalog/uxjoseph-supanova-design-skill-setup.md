---
title: "Supanova Design Skill - Landing Page Setup"
description: "uxjoseph/supanova-design-skill: 1.0K combined installs across 4 listings; premium landing-page design skills that stop generic AI slop output."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/uxjoseph-supanova-design-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "landing pages", "design", "html"]
---

# Supanova Design Skill - Setup Guide

**Source:** [uxjoseph/supanova-design-skill](https://www.skills.sh/uxjoseph/supanova-design-skill) via skills.sh - 1.0K combined installs across 4 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 414 stars, no LICENSE file, `main` branch, last pushed 2026-03-17, root-level SKILL.md files in `taste-skill`, `redesign-skill`, `soft-skill` and `output-skill` with 20 files.
**Category:** Landing page design
**Quality Tier:** 🟡 Yellow. 4 of 4 sampled skills, 3 scanners each: 12 Pass, 0 Warn, 0 Fail.

Supanova Design Skill is a four-skill collection that gives an AI design taste, stopping the generic, slop landing pages LLMs default to and producing premium, agency-level pages instead. It is powered by supanova.dev and based on Leonxlnx's taste-skill.

The four skills map to the four indexed listings: supanova-design-engine (taste-skill) generates premium landing pages from scratch, supanova-redesign-engine upgrades an existing page, supanova-premium-aesthetic defines the expensive detail layer, and supanova-full-output forces complete HTML output with no placeholders. The README and configuration values are Korean-first.

## Installation

The README documents a manual path: copy the chosen SKILL.md into the project and reference it from the AI editor (for example `@SKILL.md` in Cursor). The skills.sh listing command is:

```bash
npx skills add uxjoseph/supanova-design-skill
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| supanova-premium-aesthetic | 285 | Define the premium detail layer: fonts, spacing, shadows, card structure, animation and Korean typography standards. |
| supanova-design-engine | 268 | Generate a premium, conversion-optimized landing page as standalone HTML with Tailwind CDN. |
| supanova-redesign-engine | 221 | Upgrade an existing landing page by auditing generic AI patterns and applying the premium standards. |
| supanova-full-output | 211 | Force complete HTML output, blocking placeholders, skeletons and truncated output. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

This collection is a direct fix for the "AI slop" failure mode: an LLM asked for a landing page defaults to a generic template. The skills encode a concrete aesthetic bar (fonts, spacing, shadows, motion, Korean typography) and, crucially, an output-enforcement skill that blocks truncated or placeholder output.

The four-skill split is a clean separation of concerns for design work: generate from scratch, upgrade in place, refine the detail layer, and enforce completeness. A Hermes agent can compose them by task instead of loading one monolithic prompt.

For builders, the config-block pattern is worth copying: DESIGN_VARIANCE, MOTION_INTENSITY, VISUAL_DENSITY and LANDING_PURPOSE are four numeric dials the agent reads before generating, so the output style is tunable without rewriting the skill.

## Usage

| You say | What happens |
|---|---|
| "Design a landing page for my SaaS" | Uses supanova-design-engine to generate a standalone HTML page with Tailwind CDN. |
| "Upgrade my current landing page" | Uses supanova-redesign-engine to audit the page and apply the highest-impact fixes. |
| "Make it feel like a $150k agency page" | Uses supanova-premium-aesthetic to apply the premium detail layer. |
| "Stop truncating the output" | Uses supanova-full-output to force a complete HTML file with no placeholders. |
| "Generate a top-quality new page" | Composes design-engine plus premium-aesthetic plus full-output for the full stack. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/uxjoseph/supanova-design-skill/main/taste-skill/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/uxjoseph/supanova-design-skill/main/output-skill/SKILL.md | head -12
```

The first command should show `name: supanova-design-engine` in the frontmatter, and the second `name: supanova-full-output`, confirming the folder-to-listing mapping.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| supanova-premium-aesthetic | Pass | Pass | Pass |
| supanova-design-engine | Pass | Pass | Pass |
| supanova-redesign-engine | Pass | Pass | Pass |
| supanova-full-output | Pass | Pass | Pass |

All four sampled listings pass all three scanners. The skills are prompt-only guidance with no bundled runtime code, so the residual risk is low; note the output relies on Tailwind CDN, Pretendard and Iconify at page runtime.

## Limitations

- Snapshot data, verified 2026-12-22: 985 combined installs across 4 indexed listings; 414 GitHub stars; no LICENSE file; last pushed 2026-03-17. Counts drift over time.
- The README says the project follows the original taste-skill's license, but the tree ships no LICENSE file and GitHub reports no license.
- The README and configuration values are Korean-first; the English surface is the SKILL.md frontmatter and body.
- Generated pages depend on the Tailwind CDN, Pretendard font and Iconify Solar icons, so they need those CDNs at runtime.

## Related

- [Design Taste Skill - Anti-Slop Frontend Design](/hermes/skills/catalog/h3nryprod01-design-taste-setup)
- [AI Design Components - Full-Stack Skill Suite Setup](/hermes/skills/catalog/ai-design-components-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [Frontend Design - Dark-First UI Aesthetic Skill](/hermes/skills/catalog/frontend-design-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pair taste-skill (design-engine) with output-skill (full-output) for a new page, and add soft-skill (premium-aesthetic) when top quality matters.
- Tune the four config values at the top of taste-skill (DESIGN_VARIANCE, MOTION_INTENSITY, VISUAL_DENSITY, LANDING_PURPOSE) before generating.
- Reference the SKILL.md directly in Cursor with @SKILL.md, exactly as the README shows.
- Treat standalone HTML plus Tailwind CDN as the default output, not a React or Next.js app.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
