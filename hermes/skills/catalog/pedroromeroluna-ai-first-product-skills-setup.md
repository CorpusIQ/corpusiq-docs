---
title: "AI First Product Skills - Product Discovery Suite Setup"
description: "pedroromeroluna/ai-first-product-skills: 1.9K combined installs across 13 listings; discovery, metrics, PRD, visual design, CPO and CTO skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pedroromeroluna-ai-first-product-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "product management", "product discovery", "prd", "product strategy"]
---

# AI First Product Skills - Setup Guide

**Source:** [pedroromeroluna/ai-first-product-skills](https://www.skills.sh/pedroromeroluna/ai-first-product-skills) via skills.sh - 1.9K combined installs across 13 indexed listings; first seen Dec 31, 2026 (morning sweep)
**GitHub:** 6 stars, MIT license, `main` branch, last pushed 2026-10-20, one SKILL.md per skill under `skills/<name>/`, 16 files.
**Category:** Product discovery and management (discovery pipeline, metrics, PRD, visual design, CPO and CTO crafts)
**Quality Tier:** 🟡 Yellow. 13 of 13 sampled skills, 3 scanners each: 29 Pass, 10 Warn, 0 Fail.

AI First Product Skills turns the product craft into small installable agent skills. The suite indexes 13 listings covering the discovery chain (from a vague problem to the strategic layer), the measurement layer, visual specification, and the standing CPO and CTO crafts. The GitHub README counts 11 skills, while skills.sh indexes 13 and the tree carries 13 SKILL.md folders.

Every skill runs on its own, in any project, with a small blast radius and a real deliverable file in the current folder. The discovery skills form a chain where each station leaves written output for the next one to read; nothing enforces the order and nothing activates on its own.

## Installation

Install the whole suite or one skill by name:

```bash
npx skills add pedroromeroluna/ai-first-product-skills
npx skills add pedroromeroluna/ai-first-product-skills --skill product-strategy
```

Skills land in `.agents/skills/` of the current project, with a link in `.claude/skills/`, where any harness that reads the Agent Skills standard picks them up.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| synthetic-users | 156 | Pilot the research guide against synthetic personas, marking every trait as evidence, public data or assumption, to find broken questions before real fieldwork. |
| product-metrics | 151 | Build the measurement layer: a candidate North Star, the lever tree, one metric per hypothesis, and antimetrics that trip an alarm when crossed. |
| ux-research | 150 | Design one research round against the riskiest hypothesis and write the Research Plan. |
| market-research | 150 | Size the opportunity with secondary research and write the Market Brief with cited TAM/SAM/SOM. |
| ideation-engine | 150 | Run DIVERGE to prepare the workshop and CONVERGE to write the Value Map and the prototype brief. |
| product-strategy | 149 | Run the socratic discovery interview that separates symptom from cause and writes the Discovery Brief. |
| prd | 149 | Interview the operator and write the strategic layer of a product into the node context. |
| insight-engine | 149 | Converge the raw answers of real fieldwork into the Insight Brief. |
| cto | 149 | The standing craft of a CTO: four-step technical answers with live-verified state of the art. |
| visual-designer | 148 | Specify a visual piece screen by screen or slide by slide as a dated document. |
| product-builder-resolver | 146 | Route a request to the right skill of the suite instead of guessing. |
| cpo | 146 | The standing craft of a CPO: four-step strategic answers under four golden rules. |
| grill | 139 | Pressure the facts behind a claim before a decision closes. |

No indexed listings fall below the table cutoff; all 13 appear above.

## Why This Matters for Hermes Agents

Product work with an agent often stalls because the reasoning is ad hoc and the deliverable disappears into a chat. This suite packages the craft as task-scoped skills, so a Hermes agent runs a defined discovery interview, a metric gate, or a four-step CPO answer instead of improvising. Each skill leaves a dated, written deliverable (a Discovery Brief, a Research Plan, an Insight Brief, a PRD) that the next station reads, which makes the reasoning auditable.

The standing crafts matter for solo and non-developer builders: cpo and cto answer with a diagnosis, at least two options with tradeoffs, and a clear stance, and the CTO verifies the state of the art live before opining. The discovery chain separates symptom from cause before any solution space is opened, and synthetic-users finds broken questions before real fieldwork spends time and money. Install only the skills a job needs; each one is small and independent.

## Usage

| You say | What happens |
|---|---|
| "Help me figure out what to build" | product-strategy runs the discovery interview and writes a Discovery Brief. |
| "Size this market" | market-research writes a Market Brief with cited TAM/SAM/SOM. |
| "Test my interview guide before I use it" | synthetic-users pilots the guide against synthetic personas and writes the revised script. |
| "Write the PRD" | prd interviews the operator and writes the strategic layer into the node context. |
| "Design the dashboard" | visual-designer specifies the piece screen by screen as a dated document. |
| "Pick a North Star metric" | product-metrics builds the measurement layer and writes a Metric Brief. |
| "Act as my CTO on this" | cto answers in four steps with live-verified models and prices. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/pedroromeroluna/ai-first-product-skills/main/skills/product-strategy/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/pedroromeroluna/ai-first-product-skills/main/skills/cpo/SKILL.md | head -8
```

After installing, check the skill is present under `.agents/skills/` and read its SKILL.md for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| synthetic-users | Pass | Warn | Warn |
| product-metrics | Pass | Warn | Warn |
| ux-research | Pass | Pass | Pass |
| market-research | Pass | Pass | Warn |
| ideation-engine | Pass | Pass | Warn |
| product-strategy | Pass | Pass | Pass |
| prd | Pass | Warn | Pass |
| insight-engine | Pass | Pass | Warn |
| cto | Pass | Pass | Pass |
| visual-designer | Pass | Pass | Warn |
| product-builder-resolver | Pass | Warn | Pass |
| cpo | Pass | Pass | Pass |
| grill | Pass | Pass | Pass |

The sample covers 13 of 13 indexed listings, with 29 Pass, 10 Warn and 0 Fail across the three scanners. Every Gen Agent Trust Hub cell is Pass; the ten Warn cells sit on Socket (four) and Snyk (six), with no Fail cells.

## Limitations

- Snapshot data, verified 2026-12-31: 1,932 combined installs across 13 indexed listings; 6 GitHub stars; MIT; last pushed 2026-10-20. Counts drift over time.
- The GitHub README counts 11 skills while skills.sh indexes 13 listings, so the suite size differs by source.
- The grill skill is indexed and present in the tree but is not walked through in the GitHub README body.
- Skills land in `.agents/skills/` with a `.claude/skills/` link; nothing activates on its own, so a skill runs only when named.
- The CPO, CTO and pipeline skills assume the AI First OS brain, where deliverables land in a node context rather than a loose file.

## Related

- [Product Manager Skills - PM Workflow Skill Setup](/hermes/skills/catalog/digidai-product-manager-skills-setup)
- [Vlad Mocanu Skills - Agent Team and PRD Workflow Setup](/hermes/skills/catalog/vtmocanu-skills-setup)
- [Hyperskills - Review, Research and Orchestration Skills](/hermes/skills/catalog/hyperskills-setup)
- [Startup Validation Skills - Design, Pitch and Positioning](/hermes/skills/catalog/startup-validation-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; each is small and independent.
- Run product-strategy first to separate symptom from cause before market-research or ux-research.
- Use synthetic-users before real fieldwork to find broken questions; it validates nothing on its own.
- Load product-builder-resolver when you do not know which skill a request needs.
- Keep cpo and cto loaded as standing context for strategy and technical calls.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
