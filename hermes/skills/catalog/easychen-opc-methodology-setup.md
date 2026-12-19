---
title: "OPC Methodology - One-Person Business Skills Setup"
description: "easychen/opc-methodology: 2.0K combined installs across 9 listings; one-person business skills from niche positioning to conversion loops."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/easychen-opc-methodology-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "one-person business", "business model", "solopreneur"]
---

# OPC Methodology - Setup Guide

**Source:** [easychen/opc-methodology](https://www.skills.sh/easychen/opc-methodology) via skills.sh - 2.0K combined installs across 9 indexed listings; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 17,200 stars, NOASSERTION license (the book is CC-BY-NC-SA 4.0), `master` branch, last pushed 2026-04-23, nine skills at `skills/opc-*/SKILL.md` with per-skill reference docs and `agents/openai.yaml` files (243 files).
**Category:** One-person business and solopreneur methodology
**Quality Tier:** 🟡 Yellow. 9 of 9 sampled skills, 3 scanners each: 27 Pass, 0 Warn, 0 Fail.

OPC Methodology is the agent skill set that accompanies Easy (easychen)'s One-Person Business Methodology book, second edition. The nine skills walk a founder through the whole one-person company workflow: business model design, niche positioning, resource audit, value proposition, MVP design, conversion loop, dashboard review and asset operations, with an orchestrator that sequences them. The repo is a popular (17,200 stars) reference for non-technical people building solo businesses, side projects, media or digital products.

The repo README is the book itself and carries no skills install command; the skill set has its own website at opc-skills.ft07.com. Each skill writes user-confirmed outputs into an `opc-doc/` directory so the stages chain together.

## Installation

The repo README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add easychen/opc-methodology
```

The book is published under CC-BY-NC-SA 4.0: attribution required, non-commercial use only, and derivatives must keep the same license.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| opc-business-model-design | 236 | Designing a viable business model with Lean Canvas and a simplified Business Model Canvas. |
| opc-niche-positioning | 231 | Finding and positioning a viable niche via market mapping and customer segmentation. |
| opc-orchestrator | 225 | Sequencing the full one-person company workflow across all OPC skills, reading prior outputs from opc-doc/. |
| opc-mvp-designer | 225 | Defining the smallest viable experiment and MVP for a chosen opportunity. |
| opc-dashboard-review | 219 | Reviewing operating health with lightweight metrics, bottleneck analysis and stop-loss logic. |
| opc-resource-audit | 218 | Inventorying founder resources across 8 categories including experience, network, skills, channels and constraints. |
| opc-value-proposition | 217 | Designing value propositions for candidate customer segments and picking the strongest. |
| opc-conversion-loop | 215 | Designing the conversion loop from reach to lead capture to purchase. |
| opc-asset-ops | 215 | Turning repeatable one-person company outputs into compounding assets. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

A one-person business is a full funnel compressed into one operator, and an agent that jumps to "build the product" skips the positioning, audit and value-proposition work that determines whether the product is worth building. These skills give the agent a staged map with explicit prerequisites: resource-audit feeds niche-positioning, which feeds value-proposition, and the orchestrator reads prior outputs from `opc-doc/` so nothing is re-asked.

The skills are also disciplined about interaction, asking one question at a time and presenting multiple options instead of one answer, which keeps a non-technical founder in control. Builders running their own products or advising clients get a repeatable, stage-gated workflow rather than a stream of unstructured advice.

## Usage

| You say | What happens |
|---|---|
| "Help me design a business model" | opc-business-model-design works through Lean Canvas options. |
| "What niche should I target?" | opc-niche-positioning maps and segments candidate markets. |
| "What have I got to work with?" | opc-resource-audit inventories founder resources across 8 categories. |
| "Design the MVP" | opc-mvp-designer defines the smallest viable experiment. |
| "How do I turn visitors into customers?" | opc-conversion-loop designs reach, lead capture and purchase. |
| "Review how my business is doing" | opc-dashboard-review applies metrics and stop-loss logic. |

## Verification

Confirm the skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/easychen/opc-methodology/master/skills/opc-orchestrator/SKILL.md | head -8
```

Each of the nine skills lives at `skills/opc-<name>/SKILL.md` with reference docs and an `agents/openai.yaml` alongside.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| opc-business-model-design | Pass | Pass | Pass |
| opc-niche-positioning | Pass | Pass | Pass |
| opc-orchestrator | Pass | Pass | Pass |
| opc-mvp-designer | Pass | Pass | Pass |
| opc-dashboard-review | Pass | Pass | Pass |
| opc-resource-audit | Pass | Pass | Pass |
| opc-value-proposition | Pass | Pass | Pass |
| opc-conversion-loop | Pass | Pass | Pass |
| opc-asset-ops | Pass | Pass | Pass |

The sample covers 9 of 9 indexed listings. All three scanners return Pass on every skill; the skills are prompt-and-reference documentation with no executable code.

## Limitations

- Snapshot data, verified 2026-12-19: 2,001 combined installs across 9 indexed listings; 17,200 GitHub stars; NOASSERTION license (CC-BY-NC-SA 4.0 per the README); last pushed 2026-04-23. Counts drift over time.
- Skill descriptions are written for Codex ("Use when Codex needs to"); other agents can read the SKILL.md layer.
- The book and skills are Chinese-first; non-Chinese readers rely on the reference files and the skill instructions.
- The README carries no install command; installation goes through the skills.sh listing.
- The book license is non-commercial share-alike; check the terms before building derivative content.

## Related

- [Product Skills - UX Design & Product Management Setup](/hermes/skills/catalog/product-skills-setup)
- [Checklist Design Skills - UI Review Checklists Setup](/hermes/skills/catalog/checklist-design-skills-setup)
- [Claude Cortex - Multi-Model Development Orchestration](/hermes/skills/catalog/claude-cortex-setup)
- [Ane Work Package - Research and Ops Skills Setup](/hermes/skills/catalog/gasserane-personal-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let opc-orchestrator drive; it reads prior outputs from `opc-doc/` and keeps the workflow staged.
- Run opc-resource-audit early; niche-positioning and value-proposition check its output as a prerequisite.
- Every skill writes confirmed outputs into `opc-doc/`, so the chain composes without re-asking.
- The skills ask one question at a time; answer fully to avoid repeated prompts.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
