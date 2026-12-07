---
title: "Noartem Skills - shadcn-vue and Laravel Setup"
description: "noartem/skills: 2.7K combined installs across 31 listings; Laravel 11/12 and Vue 3 agent skills with a shadcn-vue component library and UI baseline."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/noartem-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "laravel", "vue", "shadcn-vue"]
---

# Noartem Skills - Setup Guide

**Source:** [noartem/skills](https://www.skills.sh/noartem/skills) via skills.sh - 2.7K combined installs across 31 indexed listings; first seen December 7, 2026 (Dec 7 morning sweep)

**GitHub:** [noartem/skills](https://github.com/noartem/skills), 13 stars, no LICENSE file, branch main, last pushed 2026-11-29, not archived. Each skill is one SKILL.md under skills/; the shadcn-vue skill also bundles components/, references/ and scripts/ for the Vue/Nuxt component library, and agents/ holds subagent definitions.

**Category:** Laravel and Vue 3 agent skills - Laravel 11/12 conventions (PHP 8.1+), Vue 3 + Vite + TypeScript, Tailwind CSS, and a large shadcn-vue component library.

**Quality Tier:** 🟠 Orange. 21 Pass, 1 Warn, 2 Fail across 8 sampled skills; at least one skill fails a scanner.

noartem/skills is a collection of agent skills for Laravel and Vue, with 31 indexed listings on skills.sh. The suite targets Laravel 11/12 conventions with PHP 8.1+, a Vue 3 + Vite + TypeScript baseline and Tailwind CSS v3+. The flagship is shadcn-vue, a large component library built on Reka UI and Tailwind, with per-component docs plus references and scripts for theming, dark mode, data tables and CLI usage.

The repository is a clean-room framework: its README credits upstream sources (JustSteveKing/laravel-api-skill, laravel/claude-code, jpcaparas/superpowers-laravel, obra/superpowers, ibelick/ui-skills and unovue/shadcn-vue) and states that no code was directly vendored unless explicitly noted. It also states upstream licenses were not verified, and the repository carries no LICENSE file. Skills follow the SKILL.md format with frontmatter and Sources sections.

## Installation

The README installs via the skills CLI:

```bash
npx skills add noartem/skills
```

Optionally add Vue skills from onmax/nuxt-skills:

```bash
npx skills add onmax/nuxt-skills # reka-ui, vite, vue, vueuse
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| shadcn-vue | 919 | shadcn-vue for Vue/Nuxt with Reka UI components and Tailwind: accessible UI, Auto Form, data tables, charts and dark mode. |
| laravel-performance-caching | 85 | Use framework caches and value/query caching to reduce work; add tags, locks and invalidation strategies. |
| laravel-internationalization-and-translation | 84 | Build with i18n from day one using translation helpers, JSON files, Blade integration and locale management. |
| laravel-config-env-storage | 84 | Portable storage config across S3/R2/MinIO with optional CDN, env toggles, path-style endpoints and URL generation. |
| laravel-task-scheduling | 82 | Schedule tasks with safety; use withoutOverlapping, onOneServer and visibility settings for cron. |
| laravel-iterating-on-code | 82 | Refine AI-generated code through feedback: point out errors, identify gaps, show changes and reference style guides. |
| laravel-interfaces-and-di | 80 | Use interfaces and dependency injection to decouple code; bind implementations in the container. |
| laravel-template-method-and-plugins | 78 | Stabilize workflows with Template Method or Strategy; extend by adding classes instead of editing core logic. |
| baseline-ui | 61 | Enforces an opinionated UI baseline to prevent AI-generated interface slop. |

The remaining 22 indexed listings range from 49 to 59 installs.

## Why This Matters for Hermes Agents

This suite gives an agent Laravel and Vue guidance shaped as small, loadable skills rather than one large prompt. The Laravel skills are granular and idiomatic: caching strategy, eager loading, task scheduling with withoutOverlapping and onOneServer, migrations and factories, transactions, policies, rate limiting and dependency injection. The shadcn-vue skill is the standout, carrying a full component library with Reka UI primitives, Auto Form, data tables and charts, plus references for dark mode, theming and the CLI. baseline-ui adds a UI-quality gate that keeps generated interfaces from drifting into slop, which pairs naturally with the component library. The value is version-targeted guidance (Laravel 11/12, Vue 3) that an agent can cite, plus a clean-room sourcing note that flags the license situation before you adopt anything.

## Usage

| You say | What happens |
|---|---|
| "Add a shadcn-vue dialog to this page" | shadcn-vue supplies the Reka UI component docs and setup references. |
| "Cache this expensive query" | laravel-performance-caching applies framework caches with tags and invalidation. |
| "Translate my app into two locales" | laravel-internationalization-and-translation wires JSON files and locale management. |
| "Make this cron task safe" | laravel-task-scheduling adds withoutOverlapping and onOneServer. |
| "Refine this AI-generated controller" | laravel-iterating-on-code points out errors, gaps and desired changes. |
| "Stop the sloppy UI output" | baseline-ui enforces an opinionated baseline against interface slop. |
| "Decouple this class from its dependency" | laravel-interfaces-and-di binds an implementation in the container. |

## Verification

```bash
# Review the shadcn-vue contract before installing
curl -fsSL https://raw.githubusercontent.com/noartem/skills/main/skills/shadcn-vue/SKILL.md | head -n 12
# Review the UI baseline skill
curl -fsSL https://raw.githubusercontent.com/noartem/skills/main/skills/baseline-ui/SKILL.md | head -n 12
```

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| shadcn-vue | Fail | Pass | Warn |
| laravel-performance-caching | Pass | Pass | Pass |
| laravel-internationalization-and-translation | Fail | Pass | Pass |
| laravel-config-env-storage | Pass | Pass | Pass |
| laravel-task-scheduling | Pass | Pass | Pass |
| laravel-iterating-on-code | Pass | Pass | Pass |
| laravel-interfaces-and-di | Pass | Pass | Pass |
| laravel-template-method-and-plugins | Pass | Pass | Pass |

shadcn-vue fails the Gen Agent Trust Hub scanner and carries a Snyk Warn; laravel-internationalization-and-translation also fails Gen Agent Trust Hub. Review both before production use. The repository also carries no LICENSE file.

## Limitations

- Snapshot data, verified December 7, 2026: 2,713 combined installs across 31 indexed listings; 13 GitHub stars; no LICENSE file; last pushed 2026-11-29. Counts drift over time.
- The repository has no LICENSE file, and its README states upstream licenses were not verified; treat it as source-available rather than a standard permissive license.
- Index-vs-tree name drift: the index lists laravel-filesystem-uploads, laravel-laravel-prompting-patterns and laravel-rate-limiting, while the tree names them laravel-filesystem-uploads-and-urls, laravel-prompting-patterns and laravel-rate-limiting-and-throttle.
- The security scanners sampled 8 of the 31 indexed listings; the other 23 carry no verdict.
- Compatibility targets Laravel 11/12 and Vue 3; older versions need component API and Tailwind adjustments.

## Related

- [Laravel Boost - Laravel AI Development Setup](/hermes/skills/catalog/laravel-boost-setup)
- [Hairyf Skills - Vue, Nuxt and Tooling Collection](/hermes/skills/catalog/hairyf-skills-setup)
- [Vue Ecosystem Skills - Version-Aware Vue Context](/hermes/skills/catalog/vue-ecosystem-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with shadcn-vue if you build Vue or Nuxt interfaces; it is the most-installed skill by a wide margin.
- Treat the Laravel skills as targeted recipes and load only the one matching your task.
- Pair baseline-ui with the component library to keep generated UI from drifting into slop.
- Confirm the upstream license situation before redistributing anything, since the repo has no LICENSE file.
- On Laravel 10 or Vue 2, expect to adjust component APIs and Tailwind configuration.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
