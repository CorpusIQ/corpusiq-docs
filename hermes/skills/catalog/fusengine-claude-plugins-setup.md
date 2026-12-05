---
title: "Fusengine Claude Plugins - PHP and JS Plugin Suite Setup"
description: "fusengine/claude-plugins: 5,889 combined installs across 96 indexed listings; a Claude Code plugin suite of PHP and JavaScript framework skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/fusengine-claude-plugins-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "laravel", "nextjs", "tailwind", "claude code"]
---

# Fusengine Claude Plugins - Setup Guide

**Source:** [fusengine/claude-plugins](https://www.skills.sh/fusengine/claude-plugins) via skills.sh - 5,889 combined installs across 96 indexed listings; first seen 2026-12-05 (morning sweep).

**GitHub:** [fusengine/claude-plugins](https://github.com/Fusengine/claude-plugins), 36 stars, MIT license, branch main, last pushed 2026-11-17, not archived. 240 SKILL.md files under `plugins/<plugin>/skills/<name>/` in a 4,059-file tree.

**Category:** Framework Skills - PHP and JavaScript plugin suite for Claude Code.

**Quality Tier:** 🟠 Orange - 3 sampled skills carry Snyk Fail cells plus 12 Warn cells.

fusengine/claude-plugins is a Claude Code plugin ecosystem that turns Claude Code into a supervised, multi-agent development environment: expert agents write code, hooks enforce quality in real time, and skills inject framework-specific knowledge. The repo ships 28 plugins, 42 agents, and 240 skills (v1.40.12) under an MIT license, and skills.sh indexes 96 of those skills across 5,889 combined installs.

The indexed skills split between PHP (Laravel 13) and JavaScript (Next.js 16, React, Tailwind v4), with security and SEO sets alongside. Install demand is led by cve-research (355), laravel-blade (210), laravel-livewire (164), and laravel-architecture (148). Each skill is a plain SKILL.md with a "Use when" trigger plus a references/ directory, and the README documents a Claude Code marketplace install with /plugin marketplace add and /plugin install.

## Installation

```bash
# Add the Claude Code marketplace
/plugin marketplace add fusengine/agents

# Install the plugin set (framework experts, quality, productivity, ops)
/plugin install fuse-ai-pilot fuse-commit-pro fuse-laravel fuse-nextjs fuse-react fuse-astro fuse-swift-apple-expert fuse-solid fuse-tailwindcss fuse-design fuse-prompt-engineer fuse-shadcn-ui fuse-security fuse-changelog fuse-lessons fuse-tanstack-start fuse-typescript fuse-php fuse-rust fuse-go fuse-motion fuse-hermes fuse-devops fuse-statusline

# Run the setup (hooks + API keys + MCP servers)
~/.claude/plugins/marketplaces/fusengine-plugins/setup.sh
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cve-research | 355 | Checks a dependency or package version for known CVEs across OSV, GitHub Advisory, and NVD, with CVSS, CWE, and reachability verification before reporting a finding. |
| laravel-blade | 210 | Builds Blade templates with components, slots, layouts, and directives for views and reusable components. |
| laravel-livewire | 164 | Builds Livewire 4 reactive components on Laravel 13 (wire:model, actions, events, Volt, Folio) for reactive UI without JavaScript. |
| laravel-architecture | 148 | Structures Laravel projects into services, repositories, and actions with dependency injection and organized code layers. |
| nextjs-i18n | 109 | Implements i18n in Next.js 16 via next-intl or DIY dictionaries, locale routing, language switching, and formatters. |
| solid-php | 108 | Applies SOLID principles to Laravel 13 / PHP 8.3+ code, covering file size limits, interface placement, and PHPDoc enforcement. |
| laravel-testing | 89 | Tests controllers, services, and models, or drives TDD on Laravel 13 with Pest 5 / PHPUnit 13 (Pest 4 / PHPUnit 12 on PHP 8.3). |
| tailwindcss-v4 | 84 | Migrates projects from Tailwind v3 to v4, mapping @theme namespaces to generated utilities and looking up renamed or removed v3 utilities. |
| nextjs-shadcn | 84 | Builds UI components in the Next.js App Router with shadcn/ui: forms, dialogs, tables, toasts, and accessible components. |
| laravel-api | 82 | Creates API endpoints and transforms responses with API Resources, handling API authentication, rate limiting, and versioning. |
| nextjs-stack | 80 | Master reference for a full Next.js 16+ stack: Prisma 7, Better Auth, shadcn/ui, TanStack Form, and Zustand. |
| nextjs-zustand | 74 | Implements global state, stores, persist, and hydration in Next.js 16 App Router Client Components with Zustand v5. |
| laravel-auth | 72 | Implements user authentication, API tokens, social login, and authorization in Laravel 13. |
| nextjs-16 | 71 | Builds Next.js 16 apps with Turbopack, App Router, Cache Components, proxy.ts, and v15 migration guidance. |
| laravel-eloquent | 66 | Works with database models via Eloquent ORM, PHP attributes, relationships, queries, observers, and factories in Laravel 13. |

The remaining 81 indexed listings range from 42 to 65 installs.

## Why This Matters for Hermes Agents

For a Hermes agent builder this is a large, portable reference library rather than a single skill. The 240 skills live as plain SKILL.md files under `plugins/<plugin>/skills/<name>/`, each with a frontmatter description and a "Use when" trigger, so the contract can be read directly before a task is delegated. The Laravel skills (blade, livewire, architecture, eloquent, migrations, queues, auth, api, testing) carry PHP 8.3+ / Laravel 13 specifics, while the Next.js and React skills cover Next.js 16, Prisma 7, Better Auth, Zustand, and Tailwind v4. cve-research is the most-installed skill and grounds any dependency check in OSV, GitHub Advisory, and NVD before a finding is reported. Because the skills are framework-scoped, an agent can load only the ones matching a project instead of installing the full marketplace. The README's hook layer is Claude Code specific, but the skill content itself is plain Markdown that can be adapted to other agent runtimes.

## Usage

| You say | What happens |
|---|---|
| "Check this dependency for known CVEs" | cve-research looks it up across OSV, GitHub Advisory, and NVD with reachability verification before reporting. |
| "Build Blade templates for my Laravel app" | laravel-blade provides components, slots, layouts, and directives for views and reusable components. |
| "Add reactive UI to Laravel without JavaScript" | laravel-livewire covers Livewire 4 wire:model, actions, events, Volt, and Folio. |
| "Structure my Laravel project into services and repositories" | laravel-architecture guides dependency injection, service/repository/action layers, and code organization. |
| "Add i18n to my Next.js 16 app" | nextjs-i18n covers next-intl or DIY dictionaries, locale routing, language switching, and formatters. |
| "Set up the full Next.js stack" | nextjs-stack is the master reference for Prisma 7, Better Auth, shadcn/ui, TanStack Form, and Zustand. |

## Verification

```bash
# Confirm a skill landed under the installed marketplace
ls ~/.claude/plugins/marketplaces/fusengine-plugins/plugins/laravel-expert/skills/laravel-blade/SKILL.md

# Fetch the raw SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/Fusengine/claude-plugins/main/plugins/laravel-expert/skills/laravel-blade/SKILL.md | head -n 5

# Confirm the README that documents the install
curl -s https://raw.githubusercontent.com/Fusengine/claude-plugins/main/README.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cve-research | Pass | Pass | Warn |
| laravel-blade | Pass | Pass | Warn |
| laravel-livewire | Pass | Warn | Fail |
| laravel-architecture | Pass | Pass | Warn |
| nextjs-i18n | Pass | Pass | Pass |
| solid-php | Pass | Pass | Pass |
| laravel-testing | Pass | Pass | Warn |
| tailwindcss-v4 | Pass | Pass | Pass |
| nextjs-shadcn | Pass | Pass | Warn |
| laravel-api | Pass | Pass | Pass |
| nextjs-stack | Pass | Pass | Warn |
| nextjs-zustand | Pass | Pass | Warn |
| laravel-auth | Pass | Pass | Pass |
| nextjs-16 | Pass | Pass | Fail |
| laravel-eloquent | Pass | Pass | Warn |
| react-shadcn | Pass | Pass | Warn |
| laravel-migrations | Pass | Pass | Fail |
| seo | Pass | Pass | Pass |
| prisma-7 | Pass | Warn | Pass |
| laravel-queues | Pass | Pass | Warn |

Of the 60 sampled cells, 45 are Pass, 12 are Warn, and 3 are Fail. The Fail cells land on laravel-livewire, nextjs-16, and laravel-migrations (all in the Snyk column).

## Limitations

- Snapshot data, verified 2026-12-05: 5,889 combined installs across 96 indexed listings; 36 GitHub stars; MIT license; last pushed 2026-11-17. Counts drift over time.
- The install is Claude Code specific: /plugin marketplace add and /plugin install target Claude Code, and the setup script assumes macOS or Linux (Windows is marked "soon").
- Three sampled skills carry a Snyk Fail verdict: laravel-livewire, nextjs-16, and laravel-migrations.
- The suite is large: 28 plugins, 42 agents, 240 skills, and 4,059 files, so full activation is heavier than a single-skill install.
- Only 20 of the 96 indexed skills were sampled by skills.sh scanners; the other 76 are unverified.

## Related

- [Laravel Claude Agents - Laravel Skills and Subagents Setup](/hermes/skills/catalog/laravel-claude-agents-setup) - Laravel-focused skills and subagents.
- [Spatie Guidelines - Laravel and PHP Standards](/hermes/skills/catalog/spatie-guidelines-skills-setup) - PHP and Laravel standards.
- [Next.js Agent Skills - Official Vercel Skill Suite Setup](/hermes/skills/catalog/nextjs-agent-skills-setup) - the Next.js skill suite this plugin set also targets.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install per framework: fuse-laravel for PHP and fuse-nextjs for JavaScript if you only target one stack, instead of the full plugin list.
- cve-research is the top skill by installs; use it before shipping any dependency.
- Each skill is a plain SKILL.md with a "Use when" trigger, so read the frontmatter before delegating a task.
- Run setup.sh after install to wire hooks, API keys, and MCP servers; skip fuse-statusline if you want to keep the classic status line.
- Re-check skills.sh security pages for laravel-livewire, nextjs-16, and laravel-migrations before enabling them.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
