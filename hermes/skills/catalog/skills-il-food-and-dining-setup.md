---
title: "Food and Dining Skills - Israeli Food Industry Setup"
description: "skills-il/food-and-dining: 0.2K combined installs across 3 listings; Israeli grocery prices, restaurant ops and food compliance skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/skills-il-food-and-dining-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "restaurant", "grocery", "compliance", "israel"]
---

# Food and Dining Skills - Setup Guide

**Source:** [skills-il/food-and-dining](https://www.skills.sh/skills-il/food-and-dining) via skills.sh - 0.2K combined installs across 3 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 5 stars, MIT license, `master` branch, last pushed 2026-11-27, one folder per skill with a SKILL.md, a Hebrew SKILL_HE.md and references (46 files).
**Category:** Food industry and restaurant operations
**Quality Tier:** 🟢 Green. 3 of 3 sampled skills, 3 scanners each: 9 Pass, 0 Warn, 0 Fail.

Food and Dining Skills is part of Skills IL, a curated collection of agent skills for Israeli developers. This repo packages three skills for the Israeli food industry: supermarket price comparison from the mandatory Price Transparency Law data feeds, food business regulatory compliance, and restaurant operations across delivery platforms.

Each skill ships an English SKILL.md, a Hebrew SKILL_HE.md, and references with domain checklists and platform guides. The grocery skill also bundles a Python parser for the chain-specific price XML feeds. The three skills are deliberately scoped so they do not overlap: compliance handles licensing and kashrut, restaurant ops handles daily delivery-platform work, and grocery handles price intelligence.

## Installation

The README installs a specific skill through the Claude Code CLI, or clones the whole repo:

```bash
claude install github:skills-il/food-and-dining/israeli-restaurant-ops
```

```bash
git clone https://github.com/skills-il/food-and-dining.git
```

The README carries no `npx skills add` line, so the skills.sh listing command is:

```bash
npx skills add skills-il/food-and-dining
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| israeli-grocery-price-intelligence | 171 | Access and compare Israeli supermarket prices using Price Transparency Law data feeds. |
| israeli-food-business-compliance | 3 | Guide Israeli food business licensing, kashrut, health ministry and labeling rules. |
| israeli-restaurant-ops | 2 | Optimize menus, pricing and daily operations for Israeli delivery platforms. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

This is a small, focused example of domain skills done right: each skill covers one job, names its trigger phrases in both English and Hebrew, and explicitly says what not to use it for. The compliance skill routes licensing and kashrut questions away from the restaurant-ops skill, which keeps the agent from mixing regulatory advice into operational advice.

The grocery skill is the most technically interesting. It reads the XML feeds that Israeli supermarket chains publish under the Price Transparency Law, parses them chain by chain, and supports cross-chain comparison and shopping list optimization. For a builder, it shows how to wrap a real, legally mandated public data source behind an agent skill.

The Hebrew SKILL_HE.md variants and platform guides make the skills usable for Hebrew-speaking end users and for the specific delivery platforms (Wolt, 10bis, Mishlocha) that dominate the Israeli market.

## Usage

| You say | What happens |
|---|---|
| "Compare Shufersal and Rami Levy prices" | The grocery skill parses the chain feeds and compares prices. |
| "What does kashrut certification involve?" | The compliance skill walks the Rabbanut application process. |
| "Optimize my menu for Wolt" | restaurant-ops reviews menu copy and pricing with commission awareness. |
| "Draft a reply to this customer review" | restaurant-ops writes a review response. |
| "What are the red and green food label rules?" | The compliance skill explains front-of-package warning labels. |
| "Optimize my shopping list" | The grocery skill ranks the list against current chain prices. |
| "What is the 18% VAT rule for food?" | The compliance skill explains the tax rule. |

## Verification

Confirm the skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/skills-il/food-and-dining/master/israeli-grocery-price-intelligence/SKILL.md | head -12
```

After cloning, confirm the three skill folders and their Hebrew variants are present, and that the grocery parser exists:

```bash
ls israeli-grocery-price-intelligence israeli-food-business-compliance israeli-restaurant-ops
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| israeli-grocery-price-intelligence | Pass | Pass | Pass |
| israeli-food-business-compliance | Pass | Pass | Pass |
| israeli-restaurant-ops | Pass | Pass | Pass |

The sample covers all 3 indexed listings, and every skill passes all three scanners. The repo also ships its own security-scan workflow and a Snyk gate script under .github, and carries a SECURITY.md.

## Limitations

- Snapshot data, verified 2026-12-21: 176 combined installs across 3 indexed listings; 5 GitHub stars; MIT license; last pushed 2026-11-27. Counts drift over time.
- The repo uses a `master` default branch, not `main`; keep `master` in any raw URL or clone.
- The skills target Israeli law and platforms (Wolt, 10bis, Mishlocha, the Price Transparency Law); they do not generalize to other markets or non-food retail.
- restaurant-ops is scoped to daily delivery-platform operations, not cooking recipes, meal planning or compliance.
- The grocery parser depends on the chains' published XML feeds, which can change or lag the real shelf prices.

## Related

- [Borghei Claude Skills - 385 Business Skill Library](/hermes/skills/catalog/borghei-claude-skills-setup)
- [Claude Office Skills Suite - Business Document Skills](/hermes/skills/catalog/claude-office-skills-suite-setup)
- [DarkMatter Claude Mods - Operations Skills Collection Setup](/hermes/skills/catalog/darkmatter-claude-mods-setup)
- [Freelance Motion Skills - Brief, Price, Deliver Setup](/hermes/skills/catalog/freelance-motion-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pick the skill by job: grocery for prices, compliance for licensing and kashrut, restaurant-ops for daily delivery-platform work.
- Use the Hebrew SKILL_HE.md variants for Hebrew-speaking end users or Hebrew trigger phrases.
- For price intelligence, feed the parser the chain-specific XML rather than scraping a website.
- Clone the repo when you need the references and scripts alongside the skills; `claude install` pulls a single skill.
- Treat the grocery feeds as a snapshot: re-pull them before making a pricing decision.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
