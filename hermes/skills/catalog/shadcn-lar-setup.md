---
title: "shadcn-lar - Shadcn UI Admin Dashboard for Laravel"
description: "binjuhor/shadcn-lar: 2.9K combined installs across 60 indexed listings; shadcn/ui admin for Laravel with Inertia.js and an agent skill collection."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/shadcn-lar-setup/"
robots: "index,follow"
last_updated: "2026-12-09"
tags: ["hermes skill", "agent skill", "skill setup", "laravel", "shadcn", "tailwind"]
---

# shadcn-lar - Setup Guide

**Source:** [binjuhor/shadcn-lar](https://www.skills.sh/binjuhor/shadcn-lar) via skills.sh - 2.9K combined installs across 60 indexed listings; surfaced in the December 9, 2026 sweep

**GitHub:** [binjuhor/shadcn-lar](https://github.com/binjuhor/shadcn-lar), 108 stars, no LICENSE file, branch main, last pushed 2026-10-23, not archived. This is a full Laravel application rather than a skills-only repo: skills live under .claude/skills/ as a mix of first-party skills and ck:-prefixed Claude Kit skills, alongside a Laravel backend, a React frontend, and a Modules/ monorepo.

**Category:** Shadcn UI admin dashboard for Laravel with a large bundled agent skill collection.

**Quality Tier:** 🟠 Orange. 4 Pass, 1 Warn, 1 Fail across 10 sampled skills; Fails on ui-ux-pro-max.

shadcn-lar is a Laravel admin dashboard built with shadcn/ui (Tailwind CSS plus Radix UI), Laravel 12, Inertia.js, Vite, and TypeScript. It doubles as a large skill collection: 60 indexed listings on skills.sh, split between first-party skills (frontend-design-pro, ui-ux-pro-max, ui-styling, threejs, and others) and ck:-prefixed Claude Kit skills covering frontend, backend, mobile, devops, databases, and more.

The ui-ux-pro-max skill packages UI/UX design intelligence: 50+ styles, 161 color palettes, 57 font pairings, 161 product types, 99 UX guidelines, and 25 chart types across 10 stacks (React, Next.js, Vue, Svelte, SwiftUI, React Native, Flutter, Tailwind, shadcn/ui, and HTML/CSS).

## Installation

This is a full Laravel app, not a drop-in plugin. The README gives these run-locally steps:

```bash
git clone git@github.com:binjuhor/shadcn-lar.git
cd shadcn-lar
pnpm install
composer install
php artisan migrate
pnpm run dev
php artisan serve
```

Then open http://localhost:8000. To use the skills, copy the ones you need out of .claude/skills/ into your agent's skills directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| frontend-design-pro | 708 | Frontend design guidance with extraction, analysis, and asset-generation references. |
| ui-ux-pro-max | 222 | UI/UX design intelligence across 10 stacks with styles, palettes, type, and chart data. |
| ck:ui-ux-pro-max | 207 | The Claude Kit packaging of the UI/UX design skill. |
| ck:frontend-design | 156 | The Claude Kit packaging of the frontend design skill. |

The remaining 56 indexed listings range from 18 to 57 installs.

## Why This Matters for Hermes Agents

The repo is a worked example of an agent-oriented Laravel codebase: a modular monorepo (nwidart/laravel-modules) where each module carries its own controllers, models, migrations, and React frontend. The skill collection is large but unevenly maintained, and the security sampling shows why sampling matters: ui-ux-pro-max carries a failing auditor verdict while the rest of the sampled skills pass. For an agent builder, the useful patterns are the ui-ux-pro-max data-driven design approach (style, palette, and chart data kept in CSV files) and the module scaffolding commands that generate CRUD-ready Laravel modules from the command line.

## Usage

| You say | What happens |
|---|---|
| Design a new admin screen | ui-ux-pro-max pulls from its style, palette, and typography data to guide the layout. |
| Build a landing page | frontend-design-pro applies extraction and analysis references to the page. |
| Scaffold a new module | php artisan module:scaffold generates a Laravel module with optional CRUD. |
| Generate a standalone site | php artisan site:generate extracts selected modules into a new project. |
| Review the frontend code | The code-review skill walks through the React components. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/binjuhor/shadcn-lar/main/.claude/skills/ui-ux-pro-max/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/binjuhor/shadcn-lar/main/.claude/skills/frontend-design/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/binjuhor/shadcn-lar
```

Both SKILL.md paths and the skills.sh source page resolve (all three return 200).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-09) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| frontend-design-pro | Pass | Pass | Warn |
| ui-ux-pro-max | Fail | Pass | Pass |

ui-ux-pro-max is the single Fail (Gen Agent Trust Hub); frontend-design-pro carries the single Warn (Snyk). The other eight sampled listings are ck:-prefixed Claude Kit skills whose skills.sh pages returned no parseable verdicts on the fetch date, so they carry no row here. 10 of 60 listings sampled.

## Limitations

- Snapshot data, verified 2026-12-09: 2,881 combined installs across 60 indexed listings; 108 GitHub stars; no LICENSE file; last pushed 2026-10-23. Counts drift over time.
- The repository has no LICENSE file; the README states MIT, but confirm the terms before reuse.
- The index lists 60 listings while the repo tree organizes skills under .claude/skills/; the top listing frontend-design-pro has no matching top-level directory, and the ck:-prefixed names are Claude Kit skills indexed separately from first-party skills.
- Security verdicts are sampled on 10 of 60 listings; eight of the ten sampled ck: listings return no parseable verdict from all three auditors, so coverage is thin.

## Related

- [Noartem Skills - shadcn-vue and Laravel Setup](/hermes/skills/catalog/noartem-skills-setup)
- [Laravel Agent Skills - Official Laravel Collection](/hermes/skills/catalog/laravel-agent-skills-setup)
- [Superpowers Laravel - Laravel Skills for Claude Code Setup](/hermes/skills/catalog/superpowers-laravel-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Clone the repo and copy only the skills you need out of .claude/skills/ rather than adopting the whole app.
- Review ui-ux-pro-max before relying on it: it is the one sampled skill with a failing auditor verdict.
- Treat the ck:-prefixed names as Claude Kit skills; they overlap some first-party skills under a different namespace.
- Use php artisan module:scaffold ModuleName --with-crud to generate a module with model, migration, policy, controller, and pages.
- If you fork it, review .github/workflows/deploy.yml before pushing to main, since it deploys automatically.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
