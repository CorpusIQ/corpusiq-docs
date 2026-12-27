---
title: "Odoo Skills - Addon and OCA Migration Setup"
description: "mart337i/odoo-skills: 1.0K combined installs across 21 listings; agent skills for Odoo addon development, OCA migration and report design."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mart337i-odoo-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "odoo", "oca migration", "erp"]
---

# Odoo Skills - Setup Guide

**Source:** [mart337i/odoo-skills](https://www.skills.sh/mart337i/odoo-skills) via skills.sh - 1.0K combined installs across 21 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 93 stars, no LICENSE file, `main` branch, last pushed 2026-12-20, 21 skills each in `skills/<name>/SKILL.md` with references, 134 files.
**Category:** Odoo addon engineering, OCA migration, QWeb/PDF report design, plus generic grilling and codebase-orientation skills
**Quality Tier:** 🟡 Yellow. 20 of 21 sampled skills, 3 scanners each: 44 Pass, 4 Warn, 0 Fail.

Odoo Skills is an Odoo-focused suite of agent skills with a small set of generic engineering workflows. Odoo work is full of sharp edges: version-specific ORM APIs, XML load order, record rules, sudo() boundaries, multi-company behavior and OCA migration conventions, all of which generic agents routinely miss. The repo gives an agent a practical operating manual for those details.

It covers version-specific reference guides for Odoo 17 through 20, OCA migration for [MIG] pull requests, QWeb/PDF report design and migration, OWL frontend work, web security and testing, code tracing, test writing and idea gates, plus generic plan grilling, architecture review and codebase orientation.

## Installation

```bash
npx github:mart337i/odoo-skills
```

Install one target with `npx github:mart337i/odoo-skills --target claude` or `--target opencode`. The installer copies all skills into `~/.claude/skills` and `~/.config/opencode/skills`, backing up same-named skills first. For local development, `git clone https://github.com/mart337i/odoo-skills.git` then `./scripts/link-skills.sh`. The skills.sh listing command is `npx skills add mart337i/odoo-skills`; the README itself carries the `npx github:` installer instead.

Optionally expose `ODOO_SOURCE`, `ODOO_BASE_COMMAND` and `ODOO_TOOL_README` so agents inspect framework code and local setup docs instead of relying on memory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| odoo-owl | 94 | Build, review, debug and migrate Odoo OWL frontend code: components, templates, reactivity, hooks and assets. |
| odoo-test-writer | 72 | Create Odoo tests with TransactionCase, HttpCase, Form helper, mocks, tags, access tests and coverage patterns. |
| odoo-code-review | 70 | Review Odoo code for correctness, security, performance, migrations, tests, manifests and coding guidelines. |
| odoo-20.0 | 69 | Odoo 20 reference guides for actions, controllers, data, decorators, fields, models, OWL and views. |
| odoo-code-tracer | 57 | Trace execution through controllers, buttons, cron jobs, model methods, overrides, computes and security checks. |
| odoo-migration | 54 | End-to-end OCA module migration for [MIG] pull requests, with version tips from 8.0 through 20.0. |
| odoo-19.0 | 54 | Odoo 19 reference guides for version-specific actions, fields, models, views and testing. |
| odoo-18.0 | 52 | Odoo 18 reference guides for version-specific actions, fields, models and OWL guidance. |
| odoo | 49 | General Odoo addon development: exploration, debugging, architecture review, manifest/docs sync and views. |
| odoo-17.0 | 48 | Odoo 17 reference guides for version-specific actions, fields, models, views and testing. |
| odoo-idea-gates | 46 | Validate whether an Odoo module, addon or app idea should exist before implementation. |
| odoo-grill-me | 45 | Stress-test Odoo plans before implementation: addon boundaries, models, security, UI flows and migration. |
| improve-codebase-architecture | 45 | Find deepening opportunities that make a codebase more testable, navigable and modular. |
| zoom-out | 42 | Get a higher-level map of unfamiliar code and how the modules and callers fit together. |
| grill-with-docs | 42 | Stress-test plans against project domain language, CONTEXT.md and ADRs, updating docs as decisions settle. |
| grill-me | 42 | Stress-test generic plans and designs by asking one high-leverage question at a time. |

The remaining 5 indexed listings range from 29 to 35 installs.

## Why This Matters for Hermes Agents

Odoo addons fail in version-specific ways: a generic agent guesses the version, treats Odoo like plain Python and XML, and mixes migration cleanup with feature changes. This suite converts those failure modes into checks: detect the version from branch and manifests, read security CSVs and record rules, ask before database-touching commands, and keep OCA migration compatibility work separate from behavior changes.

The suite's discipline is concrete and transferable: detect the environment first, trace execution paths when behavior depends on call chains, write tests at the behavior seam, and verify at that seam instead of with generic static checks. Hermes agents working in any ERP-adjacent codebase benefit from the same structure.

The version-reference split (17.0 through 20.0 as separate skills) keeps each reference small and loadable on demand, which is a clean pattern for any long-lived framework with multiple major versions.

## Usage

| You say | What happens |
|---|---|
| "Add a portal endpoint for PDF downloads" | Loads odoo-web-security guidance and checks portal ownership, CSRF, access rights and sudo() safety first. |
| "Write tests for this module" | Loads odoo-test-writer and produces TransactionCase or HttpCase tests at the right seam. |
| "Migrate this addon to Odoo 20" | Loads odoo-migration and runs the OCA migration workflow toward a [MIG] pull request. |
| "Trace this button to its model method" | Loads odoo-code-tracer and maps the call chain through overrides, computes and side effects. |
| "Is this Odoo module worth building" | Loads odoo-idea-gates and validates the idea against existing alternatives and demand. |

## Verification

Confirm the general skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mart337i/odoo-skills/main/skills/odoo/SKILL.md | head -10
```

After installing, reload the agent and confirm the skills appear; set `ODOO_SOURCE` when you have a local Odoo source checkout.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| odoo-owl | Pass | Pass | Warn |
| odoo-test-writer | Pass | Pass | Pass |
| odoo-code-review | Pass | Pass | Warn |
| odoo-20.0 | not parsed | not parsed | not parsed |
| odoo-code-tracer | Pass | Pass | Pass |
| odoo-migration | Pass | Pass | Warn |
| odoo-19.0 | not parsed | not parsed | not parsed |
| odoo-18.0 | not parsed | not parsed | not parsed |
| odoo | Pass | Pass | Pass |
| odoo-17.0 | not parsed | not parsed | not parsed |
| odoo-idea-gates | Pass | Pass | Pass |
| odoo-grill-me | Pass | Pass | Pass |
| improve-codebase-architecture | Pass | Pass | Pass |
| zoom-out | Pass | Pass | Pass |
| grill-with-docs | Pass | Pass | Pass |
| grill-me | Pass | Pass | Pass |
| odoo-web-security | Pass | Pass | Pass |
| odoo-web-testing | Pass | Pass | Pass |
| odoo-website | Pass | Pass | Pass |
| odoo-report-migration | Pass | Pass | Warn |

The sample covers 20 of 21 indexed listings with 44 Pass, 4 Warn and 0 Fail across the three scanners. The four Warn cells land on odoo-owl, odoo-code-review, odoo-migration and odoo-report-migration. Four version-reference skills (odoo-17.0 through odoo-20.0) returned "not parsed" from all three scanners, so those rows carry no verdict.

## Limitations

- Snapshot data, verified 2026-12-26: 1,034 combined installs across 21 indexed listings; 93 GitHub stars; no LICENSE file; last pushed 2026-12-20. Counts drift over time.
- No LICENSE file in the repo; treat it as source with unspecified terms before commercial reuse.
- Four version-reference skills (odoo-17.0, 18.0, 19.0, 20.0) have no parsed security verdict.
- OpenUpgrade workflows are out of scope; the migration skill covers normal OCA module migration only.
- The installer is npm-based (`npx github:`) rather than the skills CLI, and it copies into two agent skill directories.

## Related

- [Odoo OCA Convention Skill - Setup Guide](/hermes/skills/catalog/miquelalzanillas-odoo-oca-convention-skill-setup)
- [Odoo Agent Skills - Version-Aware Odoo Development Setup](/hermes/skills/catalog/unclecatvn-agent-skills-setup)
- [FinanceSkills - Accounting and Audit Skill Suite Setup](/hermes/skills/catalog/financeskills-setup)
- [Qonto Skills - AI Finance Skills Marketplace Setup](/hermes/skills/catalog/qonto-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Detect the Odoo version from branch and manifests before applying any version-specific reference.
- Set `ODOO_BASE_COMMAND` and `ODOO_TOOL_README` so the agent reads your local setup before proposing commands.
- Ask before database-touching commands; the skills are built to pause there.
- Use version-specific references only for the majors you actually run (17 through 20).
- Keep migration cleanup separate from feature changes to avoid tangled OCA pull requests.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
