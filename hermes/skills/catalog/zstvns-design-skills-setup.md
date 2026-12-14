---
title: "Design Skills - Brand Strategy and Creative Direction Setup"
description: "Setup guide for zstvns/design-skills: 2.8K combined installs across 11 listings; brand audit, strategy, logo and creative direction skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/zstvns-design-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "brand strategy", "creative direction", "logo design"]
---

# Design Skills - Brand Strategy and Creative Direction Setup

**Source:** [zstvns/design-skills](https://www.skills.sh/zstvns/design-skills) via skills.sh - 2.8K combined installs across 11 indexed listings; first seen December 2026 (Dec 14, 2026 morning sweep)

**GitHub:** 85 stars, MIT license, `main` branch, last pushed 2026-12-14. Eleven skills live under `skills/<name>/SKILL.md`, each with an `evals/evals.json` and a `references/` folder, plus a worked `examples/magister/` brand run and a Claude Code plugin under `.claude-plugin/`.

**Category:** Designer's craft (brand audit, strategy, creative direction and logo)

**Quality Tier:** 🟠 Orange. 11 of 11 sampled skills, 3 scanners each: 24 Pass, 7 Warn, 2 Fail.

zstvns/design-skills is a suite of eleven agent skills that cover the designer's craft end to end: brand diagnosis and audit, brand strategy, creative direction, art direction, logo design, design-system foundations, and application across web, collateral, motion and product film. Every skill reads from and writes to a shared `.agents/brand.md` context document, so the agent never re-explains the brand's colors, type or direction.

The suite works with Claude Code, Codex, Cursor and other Agent Skills hosts, with no required dependencies. Skills know their own sequence and hand off to each other, starting from the `brand` diagnostic front door, so a single install covers a complete design pipeline rather than a loose bag of tools.

## Installation

Any agent via the skills CLI:

```bash
npx skills add zstvns/design-skills --all
```

Or a single skill:

```bash
npx skills add zstvns/design-skills --skill brand
```

Claude Code via the plugin marketplace:

```
/plugin marketplace add zstvns/design-skills
/plugin install designskills@designskills
```

Drop `--all` to choose skills and agents interactively, `-a claude-code` to target just one agent, or `-g` for a user-level install. `npx skills update` pulls later versions. There are no required dependencies: every skill runs as-is, and a ChatGPT or Gemini subscription makes the imagery generators faster.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| collateral-design | 339 | Apply the brand system to decks, one-pagers, social posts, ads and print pieces. |
| design-principles | 321 | Universal principles behind strong visual design, inherited by the other skills. |
| creative-direction | 320 | Turn brand strategy into the concrete visual system: color, type, composition, imagery. |
| brand | 299 | Entry point that gathers existing brand assets from a URL and writes the shared brand context doc. |
| brand-strategy | 282 | Coach a team through what the brand should feel like and the concepts it can flex within. |
| logo-design | 268 | Design or critique a logo against the Simple, Appropriate, Distinct bar. |
| motion-design | 240 | Build UI motion with intent, applying the twelve principles of animation in custom code. |
| web-design | 237 | Apply the brand system to a live, conversion-focused website built in custom code. |
| art-direction | 228 | Turn creative direction into on-brand imagery: photography, illustration, icons, pattern. |
| product-film | 138 | Make product films in code with Remotion: launch videos, hero loops, promo and social cuts. |
| design-system | 119 | Turn the approved system into agent-enforced design-system foundations and self-checks. |

No indexed listings fall below the threshold; all 11 appear above.

## Why This Matters for Hermes Agents

The designer's craft is usually a chain of manual judgment calls that an agent cannot reproduce without a shared context document. These skills compress that into a build pipeline: brand runs the diagnostic, strategy and creative direction define the system, then logo, imagery, design-system and application skills ship it. The shared `.agents/` documents mean an agent never re-asks for colors, type or direction, which is where most agent design work falls apart.

Each skill also knows its own sequence and hands off to the next, so an operator does not have to memorize the map. For a Hermes agent, this turns "make our brand on-brand" from a vague request into a routed, verifiable build with a finished logo, imagery library and live site.

## Usage

| You say | What happens |
|---|---|
| "Run a brand audit on our site" | brand crawls the site, gathers assets, scores a nine-category audit and returns a Revolution, Evolution or Optimization verdict. |
| "What should our brand feel like?" | brand-strategy coaches the team through emotional target, muses and creative concepts, then records the reasoning. |
| "Pick our colors and fonts" | creative-direction translates the strategy into color, type, composition and imagery as one coherent visual system. |
| "Design or critique our logo" | logo-design judges the mark against Simple, Appropriate, Distinct and ships locked asset files. |
| "Make our photos and illustrations on-brand" | art-direction finds reference images, writes a tight spec, produces assets and files an approved imagery library. |
| "Build our landing page" | web-design applies the visual system to a live, conversion-focused site in custom code, giving the copy its emphasis. |
| "Add hover and scroll motion" | motion-design builds micro-interactions and transitions with weight and restraint, not fade-up-on-everything. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/zstvns/design-skills/main/skills/brand/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| collateral-design | Pass | Pass | Warn |
| design-principles | Pass | Pass | Warn |
| creative-direction | Pass | Pass | Fail |
| brand | Pass | Pass | Warn |
| brand-strategy | Pass | Pass | Warn |
| logo-design | Pass | Pass | Warn |
| motion-design | Pass | Pass | Pass |
| web-design | Pass | Pass | Fail |
| art-direction | Pass | Pass | Warn |
| product-film | Pass | Pass | Pass |
| design-system | Pass | Pass | Warn |

The sample covers 11 of 11 indexed listings.

## Limitations

- Snapshot data, verified Dec 14, 2026: 2,791 combined installs across 11 indexed listings; 85 GitHub stars; MIT license; last pushed 2026-12-14. Counts drift over time.
- Two skills carry a Snyk Fail (creative-direction, web-design) and seven carry a Snyk Warn (collateral-design, design-principles, brand, brand-strategy, logo-design, art-direction, design-system); all Gen Agent Trust Hub and Socket verdicts are Pass.
- Security verdicts cover all 11 indexed listings, but the Fail and Warn cells are scanner flags on the skills.sh security pages, not a review of this snapshot's code.
- Install counts are small per skill (119 to 339), so individual skills carry limited community signal on their own.
- The brand entry point crawls a site and follows its links to social and press, so point it only at domains you are authorized to scan.
- No required dependencies, but a connected generator (for example a ChatGPT or Gemini subscription) speeds up art-direction; without one it falls back to treated free stock.

## Related

- [Design Team Skills - Creative Roles Setup](/hermes/skills/catalog/pablostanley-designteam-app-setup)
- [Pete K Agent Skills - UI Development and Tuning Setup](/hermes/skills/catalog/petekp-agent-skills-setup)
- [Liuchiawei Agent Skills - Frontend and 3D Craft Setup](/hermes/skills/catalog/liuchiawei-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start at brand; it is the diagnostic front door that routes you to strategy, identity or application.
- Install --all for the full run, or a single skill (for example brand) to start and add more as repeat jobs surface.
- Keep your .agents/ context documents; every skill reads them first so the agent never re-explains the brand.
- Read examples/magister/ to see one brand taken through every skill before you start your own run.
- Follow the sequence: brand-strategy before creative-direction, then logo-design and art-direction before the application skills.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
