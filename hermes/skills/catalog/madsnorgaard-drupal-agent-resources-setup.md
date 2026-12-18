---
title: "Drupal Agent Resources - Drupal 10/11 Skills Setup"
description: "madsnorgaard/drupal-agent-resources: 3.2K combined installs across 6 listings; Drupal 10/11 skills, agents and commands for DDEV and Docker work."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/madsnorgaard-drupal-agent-resources-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "drupal", "php", "ddev"]
---

# Drupal Agent Resources - Setup Guide

**Source:** [madsnorgaard/drupal-agent-resources](https://www.skills.sh/madsnorgaard/drupal-agent-resources) via skills.sh - 3.2K combined installs across 6 indexed listings; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 55 stars, no LICENSE file, `main` branch, last pushed 2026-11-05, 6 skills at `.claude/skills/<name>/SKILL.md` plus 1 agent and 5 commands (20 files).
**Category:** Drupal / PHP development
**Quality Tier:** 🟡 Yellow. 6 of 6 sampled skills, 3 scanners each: 17 Pass, 1 Warn, 0 Fail.

drupal-agent-resources encodes Drupal 10/11 development expertise into reusable Claude Code resources, built on the agr package manager by Kasper Junge. It ships six skills (Drupal development, security, migration, Commerce 9-to-10, DDEV, Docker Compose), one code-review agent and five slash commands.

The project bets on Drupal's maturity: two decades of consistent APIs and coding standards make it unusually well suited to AI-assisted development. The resources push agents toward drupal.org contrib modules before custom code, and the security skill auto-activates when an agent writes forms, controllers or queries.

## Installation

The README installs resources with the `agr` package manager, which auto-detects resource type:

```bash
uv tool install agr
agr add madsnorgaard/drupal-agent-resources/drupal-expert
agr add madsnorgaard/drupal-agent-resources/drupal-security
agr add madsnorgaard/drupal-agent-resources/drupal-migration
agr add madsnorgaard/drupal-agent-resources/drupal-commerce-9-to-10
agr add madsnorgaard/drupal-agent-resources/ddev-expert
agr add madsnorgaard/drupal-agent-resources/docker-local
```

Add the review agent with `agr add madsnorgaard/drupal-agent-resources/drupal-reviewer`, and each slash command with its own path (drush-check, module-scaffold, config-export, security-audit, performance-check). Try a resource without installing via `agrx <resource>`, and manage installs with `agr list` and `agr remove <name>`. The README carries no `npx skills` line; the skills.sh listing command is `npx skills add madsnorgaard/drupal-agent-resources`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| drupal-expert | 1,349 | Drupal 10/11 development: modules, themes, hooks, services, configuration and migrations. |
| drupal-security | 1,069 | Auto-activates on forms, controllers and queries to prevent XSS, SQL injection and access bypass. |
| ddev-expert | 456 | DDEV local development: commands, Xdebug, custom services and performance tuning. |
| drupal-migration | 153 | D7-to-D10 migrations, CSV imports, JSON API imports and custom migration plugins. |
| docker-local | 74 | Custom Docker Compose patterns for non-DDEV local environments. |
| drupal-commerce-9-to-10 | 57 | Drupal Commerce 9-to-10 upgrade runbook, Commerce/Stripe blockers and schema recovery. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

Drupal's API surface is large and old, and the difference between correct and subtly wrong code is a security bug. The security skill auto-activates when an agent writes forms, controllers or queries, which is the right trigger model for a framework where XSS and SQL injection are the constant risk.

The resources encode coding standards directly: phpcs with drupal/coder, PSR-4 autoloading, dependency injection over static service calls, and PHP 8.2+ features. An agent following them produces code that survives a Drupal core review.

The agr distribution model is worth noting for skill authors: one package manager installs skills, agents and commands from a single repo path, with auto-detected resource type and an --overwrite flag for updates.

## Usage

| You say | What happens |
|---|---|
| "Build a custom module" | drupal-expert applies Drupal coding standards, dependency injection, hooks and cache metadata. |
| "Review this module for security issues" | The drupal-reviewer agent checks security, standards, performance and dependency injection compliance. |
| "/module-scaffold my_module" | Generates a new module with best-practice structure. |
| "/security-audit modules/custom/" | Audits a path for security vulnerabilities. |
| "Migrate this Drupal 7 site to Drupal 10" | drupal-migration guides the D7-to-D10 migration path. |
| "/drush-check" | Runs health checks on the Drupal site. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/madsnorgaard/drupal-agent-resources/main/.claude/skills/drupal-expert/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/madsnorgaard/drupal-agent-resources/main/.claude/skills/drupal-security/SKILL.md | head -12
```

After installing, verify resources landed with `agr list`, and confirm the skill directories are present under `~/.claude/skills/`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| drupal-expert | Pass | Pass | Warn |
| drupal-security | Pass | Pass | Pass |
| ddev-expert | Pass | Pass | Pass |
| drupal-migration | Pass | Pass | Pass |
| docker-local | Pass | Pass | Pass |
| drupal-commerce-9-to-10 | Pass | Pass | Pass |

The sample covers all 6 indexed listings. Every skill passes the Gen Agent Trust Hub and Socket; drupal-expert carries a Snyk Warn and the other five pass Snyk. No Fails.

## Limitations

- Snapshot data, verified 2026-12-17: 3,158 combined installs across 6 indexed listings; 55 GitHub stars; no LICENSE file; last pushed 2026-11-05. Counts drift over time.
- The repo metadata reports no LICENSE file even though the README states MIT; treat licensing as unresolved until a LICENSE file lands.
- Resources assume Drupal 10.3+/11, PHP 8.2+ and a Composer-based structure; older or non-Composer setups are out of scope.
- The distribution tool (agr) is separate from skills.sh; the npx path is a listing convenience and does not install the agents or commands.
- Local development is DDEV-first; non-DDEV projects need the docker-local skill instead.

## Related

- [Drupal Claude Skills - Drupal Development Setup](/hermes/skills/catalog/drupal-claude-skills-setup)
- [Drupal AI - Drupal 11 Toolkit Setup](/hermes/skills/catalog/drupal-ai-setup)
- [Drupal Canvas Skills - Code Components Setup](/hermes/skills/catalog/drupal-canvas-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install drupal-security first; it auto-activates on the code paths most likely to introduce vulnerabilities.
- Try a resource with agrx before committing to an install.
- Re-run agr add <resource> --overwrite to pull updates to an already-installed resource.
- Check drupal.org for an existing contrib module before writing custom code, which the skills themselves recommend.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
