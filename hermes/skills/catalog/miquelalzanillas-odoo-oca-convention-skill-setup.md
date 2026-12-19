---
title: "Odoo OCA Convention Skill - Setup Guide"
description: "miquelalzanillas/odoo-oca-convention-skill: 0.3K combined installs across 1 listing; develop and migrate Odoo modules to OCA conventions."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/miquelalzanillas-odoo-oca-convention-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "odoo", "oca", "openupgrade", "erp"]
---

# Odoo OCA Convention Skill - Setup Guide

**Source:** [miquelalzanillas/odoo-oca-convention-skill](https://www.skills.sh/miquelalzanillas/odoo-oca-convention-skill) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 4 stars, no LICENSE file, `main` branch, last pushed 2026-12-15; a single skill at `odoo-oca-developer/SKILL.md` with scripts, references and an OCA module template across 62 files.
**Category:** Odoo / ERP module development
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

The Odoo OCA Convention Skill is a single, focused agent skill for developing, migrating and maintaining Odoo modules (versions 14.0 through 19.0) following the Odoo Community Association (OCA) conventions. It covers creating new modules from the OCA template, migrating modules between versions with OpenUpgrade, extending core Odoo modules and validating OCA compliance.

The skill bundles a 406-line main guide, two reference files (OCA conventions at 342 lines and OpenUpgrade migration at 315 lines), three executable Python scripts and a complete copy of the official OCA module template. The scripts scaffold a new module, validate an existing module against OCA rules and check which OCA repositories and modules are migrated for a given version.

## Installation

The repository README documents the skill's structure and scripts but carries no `npx skills add` line. The skills.sh listing command is:

```bash
npx skills add miquelalzanillas/odoo-oca-convention-skill
```

The README notes the skill is also distributed as a packaged `.skill` file installed to `~/.copilot/skills/odoo-oca-developer.skill`. The bundled scripts run standalone: `python scripts/init_oca_module.py <name> --path <dir> --version 17.0` creates a module, `python scripts/validate_module.py <path>` checks structure, and `python scripts/check_oca_modules.py --version 19.0 <repos>` verifies migration status.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| odoo-oca-developer | 294 | Create, migrate (14.0-19.0) and maintain Odoo modules following OCA conventions, with templates and validation scripts. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Odoo modules have a strict directory and manifest structure, and the OCA conventions layer additional rules on top of the framework defaults: module naming, `__manifest__.py` requirements, XML conventions, installation hooks and security patterns. A general model scaffolding an Odoo module from memory will drift from those rules almost immediately, which is exactly the gap this skill fills by shipping the official OCA template as a copyable asset.

The migration reference is the other high-value piece. Moving a module between Odoo versions with OpenUpgrade involves pre/post migration scripts, field and table renames, data transformation and value mapping, and the skill documents those patterns alongside working validation tools. The check script closes the loop by reporting which OCA repositories have a version branch and which modules are installable or migration candidates.

For a Hermes agent that does Odoo work, the practical value is the template and the scripts, both of which are plain Python and Markdown and work outside any specific agent runtime.

## Usage

| You say | What happens |
|---|---|
| "Create a new Odoo 17 module" | Runs init_oca_module.py with the OCA template to scaffold a complete module. |
| "Migrate this module from Odoo 16 to 19" | Uses the OpenUpgrade migration reference for pre/post migration and rename patterns. |
| "Does my module follow OCA conventions?" | Uses validate_module.py to check structure, naming and manifest compliance. |
| "Extend the event module following OCA rules" | Uses the skill's module-structure guidance to extend core Odoo modules. |
| "Which of these OCA repos are migrated to 19.0?" | Runs check_oca_modules.py to verify branches and installable modules. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/miquelalzanillas/odoo-oca-convention-skill/main/odoo-oca-developer/SKILL.md | head -12
```

The URL returns 200. After installing, run `python scripts/validate_module.py <path>` against a known module to confirm the validation script executes in your environment.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| odoo-oca-developer | Warn | Warn | Pass |

The sample covers 1 of 1 indexed listings. The single listing carries Warn on both the Gen Agent Trust Hub and Socket, with a Pass on Snyk and no Fails. The skill bundles three Python scripts and a module template, so review the scripts and re-check the security page before running them against a production Odoo instance.

## Limitations

- Snapshot data, verified 2026-12-18: 294 combined installs across 1 indexed listing; 4 GitHub stars; no LICENSE file; last pushed 2026-12-15. Counts drift over time.
- The repository has no LICENSE file, so treat the skill as unlicensed until the author clarifies terms rather than assuming a permissive default.
- The skill is a single-listing source with a small install base and a low-activity repository, so it is unproven at scale.
- The Gen Agent Trust Hub and Socket both flag Warn; the bundled scripts should be reviewed before execution.
- The README documents a packaged `.skill` file installed under `~/.copilot/skills/`; the skills CLI path may install it differently.

## Related

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start every new module from the bundled OCA template rather than writing the directory structure by hand; it encodes the naming and layout rules.
- Use validate_module.py as a pre-commit style check before submitting a module to OCA review.
- For migrations, read the OpenUpgrade reference alongside the target version's field-rename notes; the two together resolve most mapping questions.
- Confirm licensing with the author before redistributing or building on the skill, since the repo ships no LICENSE file.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
