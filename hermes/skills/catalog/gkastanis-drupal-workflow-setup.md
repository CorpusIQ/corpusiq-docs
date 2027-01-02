---
title: "Drupal Workflow - Claude Code Drupal Plugin Setup"
description: "gkastanis/drupal-workflow: 1.0K combined installs across 19 listings; Claude Code plugin with 19 Drupal skills, 4 agents and 10 commands."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gkastanis-drupal-workflow-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "drupal", "php", "cms"]
---

# Drupal Workflow - Setup Guide

**Source:** [gkastanis/drupal-workflow](https://www.skills.sh/gkastanis/drupal-workflow) via skills.sh - 1.0K combined installs across 19 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 19 stars, no LICENSE file, `main` branch, last pushed 2026-04-15, skills under `skills/<skill>/SKILL.md` plus `agents/`, `commands/` and `hooks/`, 140 files.
**Category:** Drupal development for Claude Code, including hooks, services, config, testing and semantic code discovery.
**Quality Tier:** 🟡 Yellow. 19 of 19 sampled skills, 3 scanners each: 51 Pass, 6 Warn, 0 Fail.

drupal-workflow is a Claude Code plugin for Drupal 10/11 development that bundles 19 skills, 4 specialized agents, 10 slash commands and a live workflow optimizer called the Magic Loop Autopilot. The autopilot classifies tasks, detects drift with weighted scoring, escalates interventions and self-tunes from session replay data, so the plugin adapts to how a developer actually works.

The skills cover the Drupal knowledge an agent otherwise gets wrong: hooks, services and dependency injection, config management, caching, entity API and security patterns, plus a semantic documentation layer that maps business logic to code by Logic ID and feature code. A verification skill gates completion so work is tested before it is claimed done.

## Installation

Install as a local Claude Code plugin:

```bash
claude --plugin-dir ./drupal-workflow
```

An npm package path is planned (`npm install drupal-workflow`) but not yet released. Requirements are the Claude Code CLI, DDEV, a Drupal 10+ or 11+ project and PHP 8.2+. The skills.sh listing command is `npx skills add gkastanis/drupal-workflow`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| twig-templating | 53 | Twig template patterns, filters, theme suggestions and component architecture for Drupal 10/11. |
| drupal-hook-patterns | 52 | OOP hooks, form alters, entity hooks and legacy bridges for Drupal 10/11. |
| drupal-conventions | 52 | Loads Drupal conventions for translations, CSS and error handling on demand. |
| drupal-config-management | 52 | Config split, config ignore, environments and import/export workflows for Drupal 10/11. |
| drupal-testing | 51 | Practical testing with curl smoke tests, drush eval and test scripts to verify implementations. |
| drupal-service-di | 51 | Service definitions, dependency injection and interface design for Drupal 10/11. |
| drupal-security-patterns | 51 | OWASP prevention, access control, input sanitization and XSS protection for Drupal 10/11. |
| drupal-rules | 51 | Core Drupal development rules covering code quality, security, services and testing. |
| drupal-delegation | 51 | Dispatches specialized Drupal agents in parallel to execute an implementation plan. |
| drupal-coding-standards | 51 | PHPCS, PHPStan, naming conventions and code style enforcement for Drupal 10/11. |
| drupal-brainstorming | 51 | Explores requirements, constraints and design options before implementing a Drupal feature. |
| writing-plans | 51 | Writes comprehensive implementation plans assuming the engineer has zero codebase context. |
| verification-before-completion | 51 | Gates completion by validating that work actually functions before it is claimed done. |
| drupal-entity-api | 50 | Field types, entity CRUD, view modes and content modeling for Drupal 10/11. |
| drupal-caching | 50 | Cache bins, tags, contexts, invalidation and external caching for Drupal 10/11. |
| structural-index | 50 | Generates a dependency graph from services, routing, hooks and plugins for blast-radius queries. |
| semantic-docs | 50 | Navigates business-logic-to-code mappings by Logic ID, feature code or entity schema. |
| discover | 50 | Docs-first codebase discovery that returns Logic IDs and file paths before Glob or Grep. |
| autopilot-tuner | 50 | Analyzes autopilot effectiveness and tunes the plugin from real session data. |

No indexed listings fall below the threshold; all 19 appear above.

## Why This Matters for Hermes Agents

Drupal has a steep, convention-heavy learning curve, and generic coding agents produce subtly wrong Drupal: they ignore hooks, misuse the service container, or hand back untested claims. This plugin packages that knowledge as consultable skills, so a Hermes agent grounded in it writes idiomatic Drupal instead of porting generic PHP patterns.

The semantic documentation layer is the interesting architectural bet for builders: it maps business logic to code with Logic IDs and feature codes, so an agent can answer "where is authentication implemented" without scanning the whole tree. The structural index goes further and builds a dependency graph for blast-radius analysis before a change.

The verification gate closes the loop that most workflows skip: a dedicated skill refuses to mark work complete until smoke tests, drush checks and config validation actually pass, which counters the untested-claim failure mode.

## Usage

| You say | What happens |
|---|---|
| "Implement a new hook for this form" | Loads drupal-hook-patterns and writes the OOP hook or form alter idiomatically. |
| "Set up config split for staging" | Loads drupal-config-management and applies the split and ignore pattern. |
| "Where is authentication handled in this codebase?" | Loads semantic-docs and returns the Logic ID and file paths. |
| "Add a service with dependency injection" | Loads drupal-service-di and registers the service with the right interfaces. |
| "Verify my module before we call it done" | Loads verification-before-completion and runs smoke tests plus drush checks. |
| "Plan the feature before writing code" | Loads drupal-brainstorming and produces a decision record before implementation. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/gkastanis/drupal-workflow/main/skills/twig-templating/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/gkastanis/drupal-workflow/main/skills/drupal-rules/SKILL.md | head -8
```

After installing, confirm the plugin directory is on the Claude Code plugin path and check the skills appear. Note the repository has not been pushed since 2026-04-15.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| twig-templating | Pass | Pass | Pass |
| drupal-hook-patterns | Pass | Pass | Pass |
| drupal-conventions | Pass | Pass | Pass |
| drupal-config-management | Pass | Pass | Pass |
| drupal-testing | Pass | Pass | Warn |
| drupal-service-di | Pass | Pass | Pass |
| drupal-security-patterns | Pass | Pass | Pass |
| drupal-rules | Warn | Pass | Pass |
| drupal-delegation | Pass | Pass | Pass |
| drupal-coding-standards | Pass | Pass | Pass |
| drupal-brainstorming | Pass | Pass | Pass |
| writing-plans | Pass | Pass | Pass |
| verification-before-completion | Pass | Pass | Pass |
| drupal-entity-api | Pass | Pass | Pass |
| drupal-caching | Pass | Pass | Pass |
| structural-index | Pass | Pass | Warn |
| semantic-docs | Warn | Pass | Pass |
| discover | Pass | Pass | Warn |
| autopilot-tuner | Pass | Pass | Warn |

All 19 indexed listings were sampled, with 51 Pass and 6 Warn and no Fail across the three scanners. The Warn cells land on drupal-testing, structural-index, discover and autopilot-tuner (Snyk) and drupal-rules and semantic-docs (Gen Agent Trust Hub).

## Limitations

- Snapshot data, verified 2027-01-02: 968 combined installs across 19 indexed listings; 19 GitHub stars; no LICENSE file; last pushed 2026-04-15. Counts drift over time.
- The repository has not been pushed since 2026-04-15, so it may lag current Drupal 10/11 minor releases.
- No LICENSE file means reuse terms are unspecified; review before adopting it into a commercial pipeline.
- The npm package path is documented as future work and is not yet published, so install is via the local plugin directory.
- The plugin targets Claude Code specifically; other agents would use the skills.sh listing path instead.

## Related

- [Drupal Claude Skills - Drupal Development Setup](/hermes/skills/catalog/drupal-claude-skills-setup)
- [Drupal AI - Drupal 11 Toolkit Setup](/hermes/skills/catalog/drupal-ai-setup)
- [Drupal Agent Resources - Drupal 10/11 Skills Setup](/hermes/skills/catalog/madsnorgaard-drupal-agent-resources-setup)
- [Drupal Canvas Skills - Code Components Setup](/hermes/skills/catalog/drupal-canvas-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run discover before Glob or Grep on a Drupal codebase; it returns Logic IDs and paths with fewer tokens.
- Keep drupal-rules always consulted when writing Drupal code; it is the core rule set the other skills defer to.
- Generate the structural index early and refresh it before blast-radius analysis of a change.
- Use drupal-delegation only after planning, when independent tasks are ready to dispatch in parallel.
- Treat the Magic Loop Autopilot as a tuner, not a driver: review its escalation decisions rather than accepting them blind.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
