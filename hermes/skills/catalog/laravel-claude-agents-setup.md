---
title: "Laravel Claude Agents - Laravel Skills and Subagents Setup"
description: "iserter/laravel-claude-agents: 3.3K combined installs across 18 indexed listings; Laravel subagents and skills for Eloquent, testing and APIs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/laravel-claude-agents-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "laravel", "php", "claude code"]
---

# Laravel Claude Agents - Setup Guide

**Source:** [iserter/laravel-claude-agents](https://www.skills.sh/iserter/laravel-claude-agents) via skills.sh - 3.3K combined installs across 18 indexed listings; first seen 2026-12-03 (Dec 3, 2026 evening sweep)

**GitHub:** [iserter/laravel-claude-agents](https://github.com/iserter/laravel-claude-agents), 48 stars, MIT license, branch main, last pushed 2026-04-19, not archived. Ten subagents ship under agents/ and fifteen skills under skills/, plus a .claude-plugin/ marketplace manifest.

**Category:** Laravel and PHP development - Claude Code subagents and skills for Eloquent, testing, APIs, security, performance and debugging

**Quality Tier:** 🟢 Green. 18 of 18 skills sampled: 54 Pass, 0 Warn, 0 Fail verdicts across the three scanners. MIT license, and last pushed 2026-04-19 (not archived).

iserter/laravel-claude-agents is a community suite of Claude Code subagents and skills for Laravel development. It ships ten subagents (laravel-architect, eloquent-specialist, laravel-security-auditor, laravel-performance-optimizer and more) plus fifteen skills covering Eloquent, TDD, validation, queues, caching, events and feature flags.

The suite is organised around Laravel patterns, with two generic Superpowers-derived skills (systematic-debugging-laravel and brainstorming-laravel) indexed alongside their in-tree Laravel counterparts (laravel-systematic-debugging and laravel-brainstorming). Fifteen skills ship in the current skills/ tree; three of the 18 indexed listings have no SKILL.md there.

## Installation

Install the Claude Code plugin (recommended):

```bash
/plugin install --source github iserter/laravel-claude-agents
```

Or add it through the marketplace:

```bash
/plugin marketplace add iserter/laravel-claude-agents
/plugin install laravel-claude-agents
```

Claude Code loads agents and skills directly from the plugin; no files are added to your project. For teams that prefer vendored files committed to the repo, the Composer route copies agents and skills into .claude/:

```bash
composer require --dev iserter/laravel-claude-agents:dev-main
php artisan claude-agents:publish
```

Pass --force to overwrite existing files. The Composer route requires PHP 8.1+ and Laravel 10/11/12.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| eloquent-best-practices | 1,322 | Eloquent ORM best practices: query optimization, relationships and N+1 avoidance |
| laravel-tdd | 390 | Red-green-refactor TDD with Pest PHP and database testing with factories |
| laravel-blade-component-patterns | 123 | Class-based and anonymous Blade components, slots and attribute bags |
| laravel-systematic-debugging | 112 | Four-phase systematic debugging for Laravel; root cause before fixes |
| api-resource-patterns | 110 | API resource patterns; no counterpart in the current skills/ tree |
| laravel-validation-patterns | 107 | Form Requests, custom rules, conditional and array validation |
| laravel-queue-patterns | 104 | Job batching, chaining, middleware and retry strategies |
| laravel-authorization-patterns | 103 | Gates, Policies, middleware auth and Blade directives |
| laravel-brainstorming | 101 | Refine rough ideas into Laravel designs before writing code |
| laravel-caching-strategies | 100 | Cache tags, atomic locks, flexible cache and invalidation |
| laravel-api-resource-patterns | 100 | Resource transformation, collection handling and conditional attributes |
| laravel-middleware-patterns | 95 | Before/after and terminable middleware, groups and parameters |
| laravel-event-driven-architecture | 92 | Events and listeners, queued listeners, subscribers and model events |
| laravel-task-scheduling | 92 | Schedules, frequency constraints, overlap prevention and monitoring hooks |
| laravel-notification-patterns | 91 | Multi-channel delivery, mail and database notifications, queueing |
| laravel-feature-flags | 89 | Pennant feature flags, A/B testing, scoping and gradual rollouts |
| systematic-debugging-laravel | 82 | Superpowers-derived systematic debugging; no counterpart in the current skills/ tree |
| brainstorming-laravel | 79 | Superpowers-derived brainstorming; no counterpart in the current skills/ tree |

All 18 indexed listings appear in the table above. Three of them (api-resource-patterns, systematic-debugging-laravel and brainstorming-laravel) have no SKILL.md in the current skills/ tree; their descriptions come from the skills.sh index.

## Why This Matters for Hermes Agents

Laravel is an opinionated framework, and these skills encode its idioms so an agent writes idiomatic Laravel instead of generic PHP. eloquent-best-practices alone covers N+1 prevention, query optimization and relationship pitfalls, the mistakes that most often degrade a Laravel app. laravel-tdd keeps an agent inside the Pest red-green-refactor loop, and the breadth of the suite (validation, queues, authorization, events, caching, scheduling, notifications, feature flags) means one install covers most of a typical app's surface. The subagents add role-specific personas such as architect, reviewer and security auditor, which pair well with the pattern skills. The two Superpowers-derived listings also show a reusable pattern: generic debugging and brainstorming workflows dropped into a Laravel context.

## Usage

| You say | What happens |
|---|---|
| "Ask the laravel-architect to design the authentication system" | The architect subagent proposes a schema and pattern plan for auth |
| "Have eloquent-specialist optimize the user queries" | The Eloquent specialist flags N+1 queries and suggests relationship fixes |
| "Create a RESTful API for blog posts with authentication" | laravel-api-developer scaffolds resources with Sanctum and rate limiting |
| "Optimize the dashboard query performance" | laravel-performance-optimizer reviews queries, caching and queues |
| "Write the test first for this feature" | laravel-tdd drives Pest red-green-refactor with factories |
| "Review this controller for security issues" | laravel-security-auditor checks auth, CSRF and XSS against OWASP Top 10 |

## Verification

After install, Claude Code detects the agents and skills automatically (no files are added to your project). Review a SKILL.md before relying on it:

```bash
curl -sL https://raw.githubusercontent.com/iserter/laravel-claude-agents/main/skills/eloquent-best-practices/SKILL.md
```

The three index-only listings (api-resource-patterns, systematic-debugging-laravel, brainstorming-laravel) have no SKILL.md in the current tree; check their skills.sh pages instead.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-03) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| eloquent-best-practices | Pass | Pass | Pass |
| laravel-tdd | Pass | Pass | Pass |
| laravel-blade-component-patterns | Pass | Pass | Pass |
| laravel-systematic-debugging | Pass | Pass | Pass |
| api-resource-patterns | Pass | Pass | Pass |
| laravel-validation-patterns | Pass | Pass | Pass |
| laravel-queue-patterns | Pass | Pass | Pass |
| laravel-authorization-patterns | Pass | Pass | Pass |
| laravel-brainstorming | Pass | Pass | Pass |
| laravel-caching-strategies | Pass | Pass | Pass |
| laravel-api-resource-patterns | Pass | Pass | Pass |
| laravel-middleware-patterns | Pass | Pass | Pass |
| laravel-event-driven-architecture | Pass | Pass | Pass |
| laravel-task-scheduling | Pass | Pass | Pass |
| laravel-notification-patterns | Pass | Pass | Pass |
| laravel-feature-flags | Pass | Pass | Pass |
| systematic-debugging-laravel | Pass | Pass | Pass |
| brainstorming-laravel | Pass | Pass | Pass |

Across the 18 sampled skills there are 54 Pass cells and no Warn or Fail.

## Limitations

- Snapshot data, verified 2026-12-03: 3,292 combined installs across 18 indexed listings; 48 GitHub stars; MIT license; last pushed 2026-04-19. Counts drift over time.
- Fifteen skills ship in the current skills/ tree, but 18 listings are indexed; api-resource-patterns, systematic-debugging-laravel and brainstorming-laravel have no SKILL.md in the current tree.
- systematic-debugging-laravel and brainstorming-laravel are generic Superpowers-derived workflows rather than Laravel-specific skills.
- The Composer route requires PHP 8.1+ and Laravel 10/11/12; the plugin route adds no files to your project.
- Last push was 2026-04-19, so the suite has been dormant for several months before this snapshot.

## Related

- [Laravel Boost - Laravel AI Development Setup](/hermes/skills/catalog/laravel-boost-setup)
- [Superpowers Laravel - Laravel Skills for Claude Code Setup](/hermes/skills/catalog/superpowers-laravel-setup)
- [Spatie Guidelines - Laravel and PHP Standards](/hermes/skills/catalog/spatie-guidelines-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the plugin route for a clean setup; choose the Composer route only when you want agents and skills committed to the repo.
- Lean on the subagents for role-specific work (architect, reviewer, auditor) and the skills for pattern-level guidance.
- Run eloquent-best-practices before any Eloquent work to catch N+1 queries early.
- For the three index-only listings, install by name via skills.sh and re-check the repo before relying on them.
- Requires PHP 8.1+ and Laravel 10/11/12 for the Composer route.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
