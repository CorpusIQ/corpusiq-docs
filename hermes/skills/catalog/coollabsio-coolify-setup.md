---
title: "Coolify Skills - Laravel Development Skills Suite Setup"
description: "coollabsio/coolify: 0.6K combined installs across 15 listings; Laravel development skills shipped inside the self-hostable Coolify PaaS repo."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/coollabsio-coolify-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "laravel", "php", "self-hosted paas"]
---

# Coolify Skills - Setup Guide

**Source:** [coollabsio/coolify](https://www.skills.sh/coollabsio/coolify) via skills.sh - 0.6K combined installs across 15 indexed listings; first seen Dec 26, 2026 (morning sweep)
**GitHub:** 68,687 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-26, skills duplicated across `.agents/skills/`, `.claude/skills/` and `.cursor/skills/` (one folder per skill), 5,913 files.
**Category:** Laravel development skills (Tailwind, Livewire, Fortify, Socialite, Horizon, MCP, testing) inside a self-hosted PaaS repo
**Quality Tier:** 🟡 Yellow. 15 of 15 sampled skills, 3 scanners each: 39 Pass, 6 Warn, 0 Fail.

Coolify is an open-source, self-hostable PaaS, an alternative to Heroku, Netlify and Vercel, for deploying apps, databases and 360+ one-click services on your own servers. Its repo also ships a set of Laravel development skills in three agent directories (`.agents/skills/`, `.claude/skills/` and `.cursor/skills/`), covering Tailwind, Livewire, Laravel best practices, Fortify, Socialite, Horizon, MCP development and testing. skills.sh indexes 15 listings for this repo, though five have no counterpart in the current tree.

The skills are Laravel-centric because Coolify itself is a Laravel application, and they encode the framework conventions the maintainers use. Security is clean for a platform repo of this size: 39 Pass, 6 Warn and no Fail across the sampled listings.

## Installation

The Coolify README is product documentation and carries no skills install command of its own. The skills.sh listing command is:

```bash
npx skills add coollabsio/coolify
```

The same ten skills are duplicated across `.agents/skills/`, `.claude/skills/` and `.cursor/skills/` (one folder per skill), so you can also copy a folder into your agent's skills directory. The Coolify platform itself installs separately with `curl -fsSL https://cdn.coollabs.io/coolify/install.sh | bash`, which deploys the PaaS rather than the skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| tailwindcss-development | 248 | Tailwind utility classes for Blade, JSX and Vue templates: grids, dark mode, spacing and typography. |
| livewire-development | 71 | Livewire components: reactivity, validation, loading states and Livewire 2-to-3 migration. |
| pest-testing | 56 | Named for Pest PHP testing; indexed with no counterpart in the current tree. |
| debugging-output-and-previewing-html-using-ray | 49 | Named for Ray debug output and HTML preview; indexed with no counterpart in the current tree. |
| laravel-best-practices | 43 | Laravel backend PHP patterns: N+1, caching, authorization, validation, jobs and queues. |
| developing-with-fortify | 33 | Named for Laravel Fortify authentication; indexed with no counterpart in the current tree. |
| laravel-actions | 27 | Build and refactor reusable Laravel Actions classes (lorisleiva/laravel-actions). |
| fortify-development | 27 | Laravel Fortify auth: login, registration, password reset, 2FA, passkeys and recovery codes. |
| configuring-horizon | 22 | Laravel Horizon queues: supervisors, balancing, dashboard auth and production troubleshooting. |
| socialite-development | 20 | OAuth social login with Laravel Socialite: providers, redirects, scopes and testing. |
| mcp-development | 18 | Laravel MCP tools, resources, prompts and UI apps with the artisan make:mcp generators. |
| infer-conventions | 13 | Detect and record a Laravel app's conventions as shared .ai/rules. |
| testing-best-practices | 11 | Laravel test design and review: coverage, structure, assertions and isolation. |
| configure-nightwatch | 4 | Named for Nightwatch browser testing; indexed with no counterpart in the current tree. |
| shadcn | 1 | Named for shadcn/ui components; indexed with no counterpart in the current tree. |

No indexed listings fall below the threshold; all 15 appear above.

## Why This Matters for Hermes Agents

Coolify is one of the largest self-hosted platforms on GitHub, and its Laravel skills are the conventions its own maintainers apply to a large production codebase. For a Hermes agent working on a Laravel project, these skills encode the framework's current idioms: Tailwind utility patterns, Livewire reactivity, Fortify auth flows, Horizon queue tuning and Laravel's native MCP tooling. The infer-conventions skill is notable because it records how a specific codebase actually works into shared .ai/rules rather than assuming generic Laravel defaults. The testing skills tie into the same discipline. Five of the fifteen listings are index-only, so treat the install counts with that caveat and verify each skill exists in the tree before relying on it.

## Usage

| You say | What happens |
|---|---|
| "Build a responsive product grid in Tailwind" | Loads tailwindcss-development and writes utility classes for the grid, dark mode and spacing. |
| "Add social login to this Laravel app" | Loads socialite-development (or fortify-development for auth) and wires providers and callbacks. |
| "Why is my Horizon dashboard blank?" | Loads configuring-horizon and checks authorization and snapshot scheduling. |
| "Review this Laravel code" | Loads laravel-best-practices and flags N+1, validation and queue issues. |
| "Turn this service class into a Laravel Action" | Loads laravel-actions and refactors to a reusable action class. |
| "Build an MCP tool for this Laravel app" | Loads mcp-development and uses the artisan make:mcp generators. |
| "Record how this codebase actually works" | Loads infer-conventions and writes shared rules to .ai/rules. |

## Verification

Confirm the README and a sample skill file exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/coollabsio/coolify/main/README.md | head -30
curl -fsSL https://raw.githubusercontent.com/coollabsio/coolify/main/.agents/skills/tailwindcss-development/SKILL.md | head -12
```

After installing, confirm the skill folder is present in your agent's skills directory. The same ten skills appear in `.agents/skills/`, `.claude/skills/` and `.cursor/skills/`; five indexed listings have no SKILL.md in the current tree, so a 404 on those paths is expected.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| tailwindcss-development | Pass | Pass | Pass |
| livewire-development | Pass | Pass | Pass |
| pest-testing | Pass | Pass | Pass |
| debugging-output-and-previewing-html-using-ray | Pass | Pass | Pass |
| laravel-best-practices | Pass | Pass | Pass |
| developing-with-fortify | Pass | Pass | Pass |
| laravel-actions | Pass | Pass | Pass |
| fortify-development | Pass | Pass | Pass |
| configuring-horizon | Warn | Pass | Pass |
| socialite-development | Pass | Pass | Warn |
| mcp-development | Pass | Pass | Warn |
| infer-conventions | Pass | Pass | Warn |
| testing-best-practices | Pass | Pass | Warn |
| configure-nightwatch | Pass | Pass | Pass |
| shadcn | Pass | Pass | Warn |

The sample covers all 15 indexed listings, with 39 Pass, 6 Warn and no Fail across the three scanners. The six Warn cells sit in Gen Agent Trust Hub for configuring-horizon and in Snyk for socialite-development, mcp-development, infer-conventions, testing-best-practices and shadcn. No scanner reported a Fail.

## Limitations

- Snapshot data, verified 2026-12-26: 643 combined installs across 15 indexed listings; 68,687 GitHub stars; Apache-2.0; last pushed 2026-12-26. Counts drift over time.
- Five indexed listings (pest-testing, debugging-output-and-previewing-html-using-ray, developing-with-fortify, configure-nightwatch, shadcn) have no counterpart in the current tree, so their install counts outrun the shipped skill files.
- The repo is large (5,913 files); the skills are a small corner of a self-hosted PaaS codebase, not a standalone skill collection.
- Two Fortify listings are indexed (developing-with-fortify and fortify-development); only fortify-development has a SKILL.md in the tree.
- The skills are Laravel-specific and are not useful outside PHP and Laravel work.

## Related

- [Coolify Manager - Self-Hosted Deploy Troubleshooting Setup](/hermes/skills/catalog/ajmcclary-coolify-manager-setup)
- [Temps Skills - Self-Hosted Platform Suite Setup](/hermes/skills/catalog/gotempsh-temps-setup)
- [Sealos Skills - Kubernetes Cloud OS Deployment Setup](/hermes/skills/catalog/sealos-skills-setup)
- [Kubernetes Skill - KubeShark K8s Best Practices Setup](/hermes/skills/catalog/kubernetes-skill-setup)
[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Copy only the skills you need into one agent directory; the same folder exists in all three.
- Verify a listing exists in the tree before installing; five index entries are tree-less.
- Use infer-conventions sparingly and only on explicit request; it runs a broad convention sweep.
- Prefer fortify-development for auth work; developing-with-fortify is index-only.
- The Coolify PaaS install and the skills are separate; npx skills add installs only the skills.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
