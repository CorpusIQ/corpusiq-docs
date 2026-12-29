---
title: "Open Dashboard Skills - Admin UI Shapes Setup"
description: "ahpxex/open-dashboard: 0.2K combined installs across 4 listings; 36 copy-ready admin UI shapes an agent composes into a back-office."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ahpxex-open-dashboard-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "admin dashboard", "ui shapes", "backend"]
---

# Open Dashboard Skills - Setup Guide

**Source:** [ahpxex/open-dashboard](https://www.skills.sh/ahpxex/open-dashboard) via skills.sh - 0.2K combined installs across 4 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 162 stars, MIT license, `main` branch, last pushed 2026-06-29, skills under .claude/skills/<name>/SKILL.md with references and templates, 755 files.
**Category:** Admin dashboard UI (composable admin shapes on TanStack Start, Drizzle, better-auth, shadcn and Tailwind v4)
**Quality Tier:** 🟡 Yellow. 4 of 4 sampled skills, 3 scanners each: 11 Pass, 1 Warn, 0 Fail.

ahpxex/open-dashboard is a skill catalogue of 36 copy-ready admin UI shapes (CRUD tables, detail and master-detail pages, kanban, calendar, wizard, charts, billing, RBAC, i18n) that an agent installs and composes into a real back-office. Four skills are indexed on skills.sh: scaffold-dashboard, add-backend, add-component and rebrand.

Each shape is a tested component generated from the repository's own working source and kept in sync by CI, built on TanStack Start, Drizzle and better-auth with shadcn and Tailwind v4. The repo is itself a runnable app with a Skills Gallery to click through before composing.

## Installation

Install as a Claude Code plugin (skills are namespaced under the plugin):

```text
/plugin marketplace add ahpxex/open-dashboard
/plugin install open-dashboard@open-dashboard
```

For any other agent, the skills are standard SKILL.md files:

```bash
npx skills add ahpxex/open-dashboard
npx openskills install ahpxex/open-dashboard
```

The shapes assume the scaffold-dashboard foundation; run that first, or fork the repo, then compose the shapes on top.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| add-component | 52 | Add a copy-ready admin UI shape (forms, tables, kanban, calendar, charts, RBAC, i18n, billing) to a dashboard built on the scaffold-dashboard base. |
| scaffold-dashboard | 48 | Stand up the dashboard foundation (UI primitives, form system, charts, Repository, auth, theme, routing) as a runnable app. |
| rebrand | 48 | Change the product name, logo, description, theme and navigation when porting the template. |
| add-backend | 46 | Pick one of six backend presets and wire the frontend to it, or scaffold a CRUD resource. |

No indexed listings fall below the table cutoff; all 4 appear above.

## Why This Matters for Hermes Agents

Admin UIs are mostly repeated shapes, and an agent that invents them per project produces inconsistent, unvetted components. This suite gives the agent copy-ready, tested shapes plus the exact copy and rewire steps, so a Hermes agent assembles a back-office instead of reverse-engineering one.

The honest-templates guarantee matters: shapes are generated from the repo's typechecked, built and tested source, so a shape never ships code the repo has not proven. The repository adapter seam (Drizzle, REST, GraphQL, in-memory) keeps the data layer swappable behind two seams.

## Usage

| You say | What happens |
|---|---|
| "Stand up a new admin dashboard" | Loads scaffold-dashboard and creates the zero-config foundation. |
| "Add a billing page" | Loads add-component and copies the billing shape with its rewire steps. |
| "Point the app at Postgres" | Loads add-backend and wires a backend preset through the Repository seam. |
| "Rename and restyle the app" | Loads rebrand and changes name, logo, nav and theme. |
| "Add a CRUD resource for orders" | Loads add-backend and scaffolds the table, server fns, hooks, dialog and nav. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ahpxex/open-dashboard/main/.claude/skills/add-component/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/ahpxex/open-dashboard/main/.claude/skills/scaffold-dashboard/SKILL.md | head -8
```

After installing, check the skills are present under the plugin namespace and that scaffold-dashboard has run before any add-component shape is applied.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| add-component | Pass | Pass | Warn |
| scaffold-dashboard | Pass | Pass | Pass |
| rebrand | Pass | Pass | Pass |
| add-backend | Pass | Pass | Pass |

The sample covers 4 of 4 indexed listings, with 11 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn lands on add-component (Snyk); the other three skills are clean across all three scanners.

## Limitations

- Snapshot data, verified 2026-12-28: 194 combined installs across 4 indexed listings; 162 GitHub stars; MIT; last pushed 2026-06-29. Counts drift over time.
- The shapes assume the scaffold-dashboard foundation; a shape copied into an unrelated project ships a template that will not compile without the base.
- The 36 shapes are exposed through the add-component skill, not as separate skills.sh listings (only 4 listings are indexed).
- The repo is a live app (bun install, bun run dev) rather than a thin skill-only package.

## Related

- [shadcn-lar - Shadcn UI Admin Dashboard for Laravel](/hermes/skills/catalog/shadcn-lar-setup)
- [Dashboard Design Skill - Clean Dashboard UI Setup](/hermes/skills/catalog/abdiraimov-otabek-dashboard-design-skill-setup)
- [shadcn Skill - shadcn/ui Component Workflows Setup](/hermes/skills/catalog/shadcn-ui-setup)
- [TanStack Skills - React Server State & Router Suite Setup](/hermes/skills/catalog/tanstack-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run scaffold-dashboard first, then rebrand, then add-backend, then compose with add-component.
- Browse the Skills Gallery locally before composing so you can click through the shapes.
- Keep templates in sync with `bun run sync-skills --check` if you fork the repository.
- Use the in-memory backend for zero-config demos and switch to a preset only when you need persistence.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
