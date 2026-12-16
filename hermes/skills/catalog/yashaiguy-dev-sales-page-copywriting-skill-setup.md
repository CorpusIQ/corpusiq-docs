---
title: "Sales Page Copywriting - Hostile Validation Setup"
description: "yashaiguy-dev/sales-page-copywriting-skill: 0.5K combined installs across 1 listing; sales page copy tested by five hostile personas."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/yashaiguy-dev-sales-page-copywriting-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "copywriting", "sales page", "conversion"]
---

# Sales Page Copywriting - Setup Guide

**Source:** [yashaiguy-dev/sales-page-copywriting-skill](https://www.skills.sh/yashaiguy-dev/sales-page-copywriting-skill) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 9 stars, MIT license, `main` branch, last pushed 2026-02-11, SKILL.md under `skills/sales-page-copywriting/SKILL.md` with `bin/install.js` and `package.json`.
**Category:** Sales page copywriting (hostile validation methodology)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

`yashaiguy-dev/sales-page-copywriting-skill` is a single skill that generates battle-tested sales page copy through hostile validation. It captures the product's positioning, generates seven website sections (hero, problems, solution, benefits, social proof, FAQ, CTA), then tests the copy against five skeptical visitor personas across 25 validation angles and rebuilds it until approval criteria are met. Only the polished final copy is output; the internal validation process stays hidden.

## Installation

The README documents three install paths. Skills CLI (all supported IDEs):

```bash
npx skills add yashaiguy-dev/Sales-Page-Copywriting-Skill --global --yes
```

Direct npm (Claude only):

```bash
npx @yashaiguy/sales-page-copywriting
```

Manual: clone the repo and run `node bin/install.js`. After install, restart the IDE; the skill is available as `/sales-page-copywriting`. Requires Node.js 14 or higher.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| sales-page-copywriting | 510 | Generate battle-tested sales page copy through hostile validation; output only polished final copy. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The hostile validation method separates copy generation from scrutiny: five personas (the 8-second scanner, comparison tab hoarder, burned cynic, confused bouncer, and justified procrastinator) each probe the copy through five layers, for 25 angles. Critical failures (three or more reviewers object) and high-priority issues (two or more) force a rebuild, so the output carries objection immunity rather than a first draft.

For agent pipelines, one skill captures the whole loop from product DNA to implementation guidance, including A/B test variations, mobile hierarchy, and character counts. The skill also forces useful inputs: psychographic audience, real differentiation, and actual customer objections, which is where agent copy usually falls short.

## Usage

| You say | What happens |
|---|---|
| "/sales-page-copywriting" | The skill gathers five inputs (product, problem, audience, differentiation, conversion goal), then outputs polished copy. |
| "Write sales page copy for my SaaS" | Captures product DNA and generates the seven website sections. |
| "I need copy that survives scrutiny" | Runs the copy against five hostile personas across 25 validation angles. |
| "What changed after validation?" | The validation summary lists objections found, critical failures addressed, and high-priority improvements. |
| "Give me the full implementation kit" | Adds A/B test variations, mobile hierarchy, visual priorities, tone guidelines, and character counts. |

## Verification

Probe the skill before installing. The SKILL.md returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/yashaiguy-dev/sales-page-copywriting-skill/main/skills/sales-page-copywriting/SKILL.md | head -12
```

The SKILL.md lives on the `main` branch under `skills/sales-page-copywriting/`. The repo also ships QUICKSTART.md and an npm install script at `bin/install.js`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| sales-page-copywriting | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings. All three scanners returned Pass for the single listing; there are no Warn or Fail cells.

## Limitations

- Snapshot data, verified 2026-12-16: 510 combined installs across 1 indexed listing; 9 GitHub stars; MIT license; last pushed 2026-02-11. Counts drift over time.
- The skill outputs only final copy; the validation reasoning and iteration cycles are not shown.
- Output quality tracks input specificity; vague product descriptions produce weaker copy.
- Direct npm install targets Claude locations only; use the skills CLI for other IDEs.
- Last pushed in February 2026, so the skill has been static for several months.

## Related

- [Copywriting Skills - Direct Response Ads and Pages Setup](/hermes/skills/catalog/robpalmer99-claude-code-copywriting-skills-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [Anti-Slop - AI Copywriting Quality Skill](/hermes/skills/catalog/anti-slop-setup)
- [AI Marketing Skills - Growth, SEO and Content Ops Setup](/hermes/skills/catalog/ericosiu-ai-marketing-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Feed the skill real competitor examples and actual customer objections; output quality tracks input specificity.
- Let the interactive flow ask its five questions rather than pasting a wall of text up front.
- Read the validation summary to see which objections were fixed before you ship the copy.
- Restart the IDE after install so `/sales-page-copywriting` registers.
- Check `node --version` (needs 14 or higher) if the install fails.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
