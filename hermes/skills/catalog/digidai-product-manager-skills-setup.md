---
title: "Product Manager Skills - PM Workflow Skill Setup"
description: "digidai/product-manager-skills: 0.7K combined installs across 2 listings; a PM skill for SaaS metrics, PRD review, roadmap planning and discovery."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/digidai-product-manager-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "product management", "saas metrics", "prd", "roadmap"]
---

# Product Manager Skills - Setup Guide

**Source:** [digidai/product-manager-skills](https://www.skills.sh/digidai/product-manager-skills) via skills.sh - 0.7K combined installs across 2 indexed listings; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 214 stars, NOASSERTION license (GitHub metadata; the README badge declares CC BY-NC-SA 4.0), `main` branch, last pushed 2026-04-12, a single root SKILL.md with knowledge, templates and examples folders, 46 files.
**Category:** Product management (SaaS metrics, PRD review, roadmap planning, discovery, career coaching)
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 1 Warn, 1 Fail.

digidai/product-manager-skills turns Claude Code, Codex, Cursor and Windsurf into a product manager that diagnoses SaaS metrics, critiques PRDs, plans roadmaps, runs discovery and coaches PM career transitions. It ships seven knowledge domains, 12 templates and 40+ frameworks with an opinionated interaction style that labels assumptions and names tradeoffs. The content is human-readable markdown you can inspect line by line, with optional helper scripts for manual maintenance and zero automatic runtime execution.

## Installation

For Claude Code or OpenClaw:

```bash
clawhub install product-manager-skills
```

For Codex, Cursor, Windsurf and GitHub-based skill loaders:

```bash
npx skills add Digidai/product-manager-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| product-manager-skills | 746 | The PM operator: diagnoses SaaS metrics, critiques PRDs, plans roadmaps, runs discovery and coaches PM transitions. |
| product-manager | 1 | Indexed listing with no distinct skill directory in the current tree; the repo ships a single SKILL.md named product-manager-skills. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Most AI PM tooling produces polished but generic output. This skill is built for repeat workflows where rigor matters: it turns a vague feature request into problem framing, measurable outcomes and a usable PRD, and it diagnoses SaaS health from raw metrics rather than returning generic advice like "improve retention." For builders, the value is a reusable, opinionated operator that labels assumptions and names tradeoffs instead of hedging with "it depends." The career-coaching and PLG-growth knowledge domains extend it beyond product execution into strategy, so the same skill covers a founder's and a senior PM's workflow.

## Usage

| You say | What happens |
|---|---|
| "Analyze these SaaS metrics" | Runs the SaaS health diagnostic: churn, ARPA, LTV:CAC and payback with a concrete diagnosis. |
| "Review my PRD draft" | Critiques framing, missing metrics, solution smuggling and delivery risk like a strong PM peer. |
| "Plan my roadmap" | Pressure-tests prioritization against evidence and flags where stakeholder requests outweigh it. |
| "Coach me to a Director role" | Diagnoses gaps and builds a concrete 90-day action plan. |
| "Run discovery for this feature" | Structures a discovery plan and interview guide. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/digidai/product-manager-skills/main/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/digidai/product-manager-skills/main/README.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| product-manager-skills | Pass | Warn | Fail |
| product-manager | Pass | Pass | Pass |

The sample covers all 2 indexed listings, with 4 Pass, 1 Warn and 1 Fail. The Warn and Fail cells both land on product-manager-skills (Socket Warn, Snyk Fail). The skill is pure markdown plus an optional manual update check.

## Limitations

- Snapshot data, verified 2026-12-28: 747 combined installs across 2 indexed listings; 214 GitHub stars; NOASSERTION license; last pushed 2026-04-12. Counts drift over time.
- GitHub metadata reports NOASSERTION while the README badge declares CC BY-NC-SA 4.0; confirm the terms before commercial redistribution.
- The product-manager listing (1 install) has no distinct skill directory in the tree.
- The skills.sh index lists 2 listings while the repo ships one SKILL.md, so listing count and file count differ.
- The Snyk Fail and Socket Warn cells sit on the primary product-manager-skills skill; review its security page before production use.

## Related

- [Value Realization - Product Value Analysis Skill Setup](/hermes/skills/catalog/done-0-value-realization-setup)
- [PLG Skills - Product-Led Growth Skill Suite Setup](/hermes/skills/catalog/skenetechnologies-plg-skills-setup)
- [Tenequm Skills - Software Product Agent Skills Setup](/hermes/skills/catalog/tenequm-skills-setup)
- [Founder Skills - B2B SaaS Go-to-Market Setup](/hermes/skills/catalog/firatcand-founder-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with the three documented workflows: SaaS diagnostic, PRD review and Director coaching.
- Paste the example prompts from STARTER-PROMPTS.md to see the intended interaction style.
- Treat templates as scaffolding; the thinking matters more than the format.
- Update manually only: clawhub update for Claude Code, npx skills update for Codex, Cursor and Windsurf.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
