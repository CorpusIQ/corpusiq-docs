---
title: "Chwezi Dev Engine - Software Engineering Skills Suite"
description: "peterbamuhigire/chwezi-dev-engine: 2.0K combined installs across 96 listings; engineering skills for SaaS, Android, APIs, security and AI."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/peterbamuhigire-chwezi-dev-engine-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "software engineering", "saas", "android", "code review"]
---

# Chwezi Dev Engine - Setup Guide

**Source:** [peterbamuhigire/chwezi-dev-engine](https://www.skills.sh/peterbamuhigire/chwezi-dev-engine) via skills.sh - 2.0K combined installs across 96 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 31 stars, MIT license, `main` branch, last pushed 2026-12-24, 171 active skills in 18 categories under `skills/` (plus 78 alias redirects and a root `SKILL.md` router), 2,931 files.
**Category:** Software engineering (architecture, databases, security, web and mobile clients, AI, SaaS, DevOps, game development, GIS)
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 48 Pass, 4 Warn, 5 Fail.

Chwezi Dev Engine, formerly named skills-web-dev, is a catalogue of 171 routed `SKILL.md` files by Peter Bamuhigire and Chwezi Core Systems. It helps coding agents and engineers design, build, review, secure and operate software across architecture, databases, security, languages, web and mobile clients, AI systems, SaaS, DevOps, game development and GIS. Each skill is a written method that leaves evidence a reviewer can check.

The suite is notable for its control plane: a root baseline skill (world-class-engineering) applies to every change, the Chwezi Product Excellence Standard is enforced in code, and 254 routing fixtures test that the right skill ranks first 91.7% of the time. On the 22 December 2026 pass, 334 tests passed with 3 skipped.

## Installation

Install as a Claude Code plugin (the repository is its own marketplace), or use the standalone installer for a project-local copy:

```text
/plugin marketplace add peterbamuhigire/chwezi-dev-engine
/plugin install engineering@chwezi-engineering
```

```bash
git clone https://github.com/peterbamuhigire/chwezi-dev-engine.git
cd chwezi-dev-engine
bash install.sh --scope project
```

The README carries no `npx skills add` line; `npx skills add peterbamuhigire/chwezi-dev-engine` is the skills.sh listing command. Codex reads `AGENTS.md` as the router after pointing at the clone.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| multi-tenant-saas-architecture | 134 | Tenant isolation, panel boundaries, zero-trust authorization, audit trails and tenant permission overrides for multi-tenant SaaS. |
| google-play-store-review | 80 | Play Console submission readiness: policy, data safety, permissions, ads, IAP, store listing accuracy and reviewer notes. |
| saas-accounting-system | 71 | Double-entry accounting inside SaaS with automated postings, ledgers, controls, reconciliations and reports. |
| pos-restaurant-ui-standard | 51 | Enforce the approved restaurant POS layout, components, accessibility and speed workflow on any POS screen. |
| healthcare-ui-design | 50 | Healthcare UI design standards (indexed listing with no counterpart directory in the current tree). |
| jetpack-compose-ui | 49 | Jetpack Compose UI standards (indexed listing with no counterpart directory in the current tree). |
| gis-mapping | 49 | Leaflet-first GIS mapping, location selection, map-driven UIs and geofencing validation for web apps. |
| android-development | 43 | Native Android apps with Kotlin, Compose, architecture, Room/DataStore persistence, offline sync and TDD. |
| manual-guide | 41 | End-user manuals and reference guides for ERP modules, kept separate from AI guidance docs. |
| image-compression | 39 | Client image optimisation plus server decode, validation, resize, metadata stripping and canonical re-encoding. |
| android-data-persistence | 36 | Android local storage: Room, migrations, DataStore preferences and offline API synchronisation. |
| skills-web-dev | 34 | Former repository name listing for the web-development skill set; the repo is now named chwezi-dev-engine. |
| skill-safety-audit | 34 | Audit skills for safety, routing hazards, unsafe tools and installers, credential harvesting and prompt injection. |
| android-tdd | 34 | Test-first Android across Kotlin, Room, repositories, ViewModels and Compose with a 70/20/10 test pyramid. |
| api-error-handling | 31 | Standardised error responses for PHP REST APIs with consistent formatting and validation error extraction. |
| api-pagination | 29 | Offset pagination for PHP REST APIs and mobile clients with repository, ViewModel and infinite-scroll UI. |

The remaining 80 indexed listings range from 11 to 28 installs.

## Why This Matters for Hermes Agents

This is a full engineering method library, not a prompt collection: each skill produces a working artefact (a C4 diagram, an OpenAPI contract, a threat model, a release evidence bundle) and pins its claims to a commit so a reviewer can check them. A Hermes agent inherits reusable judgment instead of inventing it per task.

The layered design matters for builders: a baseline skill applies to every change (small explained changes, explicit failure handling, evidence scaled to risk, verify before done), while specialist skills add domain depth only when a task needs it. That keeps long skill lists from overwhelming an agent.

The verification discipline is unusually strong: routing fixtures, a skill catalogue guardrail, and a test suite all gate the catalogue, and the README records what actually passed on a named date rather than claiming coverage.

## Usage

| You say | What happens |
|---|---|
| "Define the contract for the invoice listing endpoint" | Loads api-design-first to produce a versioned contract with idempotency and an error model. |
| "Review this PR an AI agent wrote" | Loads ai-assisted-development and applies the baseline review and evidence gates. |
| "Threat-model our payment API" | Loads vibe-security-skill and writes abuse cases plus a severity-rated security report. |
| "Build a multi-tenant ERP data model" | Loads database-design-engineering for tenancy, indexes and migration planning. |
| "Audit this new skill before we merge it" | Loads skill-safety-audit and flags unsafe instructions, tools and credential harvesting. |
| "Set up offline sync for my Android app" | Loads android-data-persistence for Room, DataStore and API synchronisation patterns. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/peterbamuhigire/chwezi-dev-engine/main/skills/saas/multi-tenant-saas-architecture/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/peterbamuhigire/chwezi-dev-engine/main/skills/android/android-development/SKILL.md | head -8
```

After installing, run the catalogue check from a clone: `python -X utf8 scripts/skill_catalog_guardrails.py` reports `active SKILL.md files: 171` and exits 0 on the current tree.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| multi-tenant-saas-architecture | Pass | Warn | Fail |
| google-play-store-review | Pass | Pass | Fail |
| saas-accounting-system | Pass | Pass | Fail |
| pos-restaurant-ui-standard | Pass | Pass | Pass |
| healthcare-ui-design | Pass | Pass | Pass |
| jetpack-compose-ui | Pass | Pass | Pass |
| gis-mapping | Pass | Pass | Warn |
| android-development | Pass | Pass | Fail |
| manual-guide | Warn | Pass | Pass |
| image-compression | Pass | Pass | Fail |
| android-data-persistence | Pass | Pass | Pass |
| skills-web-dev | not parsed | not parsed | not parsed |
| skill-safety-audit | Pass | Pass | Pass |
| android-tdd | Pass | Pass | Pass |
| api-error-handling | Pass | Pass | Pass |
| api-pagination | Pass | Pass | Pass |
| webapp-gui-design | Pass | Pass | Pass |
| report-print-pdf | Warn | Pass | Pass |
| modular-saas-architecture | Pass | Pass | Pass |
| form-ux-design | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings, with 48 Pass, 4 Warn and 5 Fail across the three scanners. All five Fail cells are Snyk findings (multi-tenant-saas-architecture, google-play-store-review, saas-accounting-system, android-development and image-compression); skills-web-dev returned not parsed on every scanner. The other 76 listings were not sampled.

## Limitations

- Snapshot data, verified 2026-12-28: 1,980 combined installs across 96 indexed listings; 31 GitHub stars; MIT; last pushed 2026-12-24. Counts drift over time.
- Only 20 of the 96 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- Several indexed names do not map to a skill directory in the current tree: healthcare-ui-design and jetpack-compose-ui have no counterpart, skills-web-dev is the former repository name, and gis-mapping, api-error-handling, api-pagination, google-play-store-review and manual-guide live as reference material under other skills.
- The repository was formerly named skills-web-dev; an older clone may still sit in a folder of that name.
- Two project-initialisation skills are read from a clone, so the Claude Code plugin ships 169 of the 171 skills.

## Related

- [Full Stack Recipes - Full-Stack Web & AI App Setup Guide](/hermes/skills/catalog/fullstackrecipes-setup)
- [AI Toolkit - Full-Stack Engineering Skill Suite Setup](/hermes/skills/catalog/c0x12c-ai-toolkit-setup)
- [Jeff Allan Claude Skills - Full-Stack Dev Setup](/hermes/skills/catalog/jeffallan-claude-skills-setup)
- [Wasp Agent Plugins - Full-Stack Framework Skills Setup](/hermes/skills/catalog/wasp-lang-wasp-agent-plugins-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Name the skill in your request (for example "Use api-design-first to define the contract") so the router picks the specialist instead of a generic path.
- Install only the skills a job needs; 171 skills at once make a long skill list that some agents shorten.
- Run the catalogue guardrail after any change so the engine's own checks stay green.
- Route visual design and SEO work to the neighbouring Chwezi design and website engines rather than this one.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
