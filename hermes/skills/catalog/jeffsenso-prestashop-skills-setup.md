---
title: "PrestaShop Skills - Module Development Setup"
description: "jeffsenso/prestashop-skills: 0.3K combined installs across 1 listing; PrestaShop 8.x/9.x module development skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jeffsenso-prestashop-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "prestashop", "e-commerce", "php"]
---

# PrestaShop Skills - Setup Guide

**Source:** [jeffsenso/prestashop-skills](https://www.skills.sh/jeffsenso/prestashop-skills) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 6 stars, MIT license, `main` branch, last pushed 2026-12-08, one skill at `skills/prestashop-module-development/SKILL.md` plus an embedded `ps9-core-ai` sub-skill tree (168 files).
**Category:** E-commerce development / PrestaShop
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 1 Warn, 1 Fail.

PrestaShop Module Development Tools packages a complete workflow for building modern PrestaShop 8.x and 9.x modules as a single agent skill. The publisher, jeffsenso, covers the full lifecycle: modern Symfony-based architecture with dependency injection, the mandatory installer pattern, the grid system, forms, translations, cart rules, console commands, security, and conversion of legacy code to current standards.

The single indexed listing is the tip of a much larger tree. Inside the skill, a `ps9-core-ai` directory carries dozens of nested sub-skills, one per PrestaShop component and domain: CQRS command and query generation, grid definitions, form types, Twig templates, Behat and Playwright tests, and a step-by-step legacy-to-Symfony migration orchestrator. The README notes the skill is company-neutral and self-contained, with project-specific conventions meant to live in a separate steering layer.

## Installation

The README documents the skill's features and usage but carries no install command; the skills.sh listing command is:

```bash
npx skills add jeffsenso/prestashop-skills
```

The repo layout also drops directly into an agent skills directory: `skills/prestashop-module-development/` contains the SKILL.md plus its `references/`, `scripts/` and the `ps9-core-ai/` sub-skill tree, so it can be copied or symlinked into a harness skills root.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| prestashop-module-development | 253 | Complete PrestaShop 8.x/9.x module development with modern Symfony and CQRS architecture. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

PrestaShop module development is convention-heavy: installers, hooks, grids, translatable forms and the legacy-to-Symfony split are easy to get subtly wrong, and the official docs are split across 8.x and 9.x. A skill that encodes those conventions lets a Hermes agent generate a module skeleton, wire a form and grid, or run a migration audit without holding all of that in context.

The embedded sub-skill tree is the interesting design. Rather than one giant prompt, the skill organizes knowledge per component and per domain, each with a CONTEXT.md and its own SKILL.md, so an agent loads just the slice it needs. The legacy-to-Symfony migration orchestrator is the standout: nine steps from audit to removal, with feature-flag routing and generated artifacts at each stage.

There is a governance angle too. The README is explicit that the skill stays company-neutral and self-contained, and that project-specific conventions belong in a separate steering layer loaded alongside it. That separation of generic capability from local policy is exactly how a shared skill should be written for reuse across teams.

## Usage

| You say | What happens |
|---|---|
| "Create a new PrestaShop module" | Scaffolds a module with the installer, config and modern architecture. |
| "Migrate the AdminProductsController to Symfony" | Runs the step-by-step migration orchestrator from audit to general availability. |
| "Create CQRS commands for Product" | Sets up the domain layer, commands, queries and handler interfaces. |
| "Build the listing grid for Category" | Creates the grid definition, query builder and service registration. |
| "Add a Symfony form for Customer" | Generates the form type, data handling and Twig templates. |
| "Write Behat scenarios for Order" | Produces the feature file and step definitions for the domain. |
| "Modernize this legacy module" | Audits the legacy controller and object model and plans the conversion. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jeffsenso/prestashop-skills/main/skills/prestashop-module-development/SKILL.md | head -12
```

After installing, ask the skill to scaffold a small module and confirm it emits the installer class, the module config and a hook registration rather than only prose.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| prestashop-module-development | Warn | Pass | Fail |

The sample covers 1 of 1 indexed listings. The single listing carries a Warn on the Gen Agent Trust Hub, a Pass on Socket and a Fail on Snyk. The skill generates PHP that runs inside a storefront, so review generated modules and the skill's own scripts before shipping to a live shop.

## Limitations

- Snapshot data, verified 2026-12-20: 253 combined installs across 1 indexed listing; 6 GitHub stars; MIT license; last pushed 2026-12-08. Counts drift over time.
- The skill carries a Snyk Fail and a Gen Agent Trust Hub Warn, and the repo is small and young at 6 stars; treat it as community code pending your own review.
- One indexed listing fronts a very large embedded tree; the nested ps9-core-ai sub-skills are not individually listed on skills.sh, so their install counts and verdicts are unknown.
- The README gives no install command, so installation relies on the skills.sh listing or manual copy into a harness skills directory.
- Generated code targets PrestaShop 8.x and 9.x conventions; output should be reviewed against the exact core version of the shop being extended.

## Related

- [Developer Kit - Java and TypeScript Skill Suite Setup](/hermes/skills/catalog/developer-kit-setup)
- [Esri Developer Agent Skills - ArcGIS Development Setup](/hermes/skills/catalog/esri-developer-agent-skills-setup)
- [Magento 2 Agent Skills - Adobe Commerce Suite](/hermes/skills/catalog/magento2-agent-skills-setup)
- [MuleSoft DX Skills - Anypoint Integration Setup](/hermes/skills/catalog/mulesoft-dx-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load only the sub-skill you need; the per-component and per-domain SKILL.md files keep context small.
- Keep project-specific conventions in a separate steering layer, as the README recommends, instead of editing the shared skill.
- Use the migration orchestrator's generated manifest as the single source of truth before creating any Symfony code.
- Read `ps9-core-ai/GOTCHAS.md` and `MULTISTORE.md` before touching multistore or edge-case behavior.
- Register feature flags during migration so legacy and Symfony controllers can route side by side until removal.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
