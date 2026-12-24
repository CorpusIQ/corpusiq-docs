---
title: "Frappe Agent Skills - Framework Knowledge Suite Setup"
description: "lubusin/frappe-skills: 5.0K combined installs across 28 listings; structured Frappe knowledge for DocTypes, APIs, Desk UI, frontends and reports."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lubusin-frappe-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "frappe", "erpnext", "erp"]
---

# Frappe Agent Skills - Setup Guide

**Source:** [lubusin/frappe-skills](https://www.skills.sh/lubusin/frappe-skills) via skills.sh - 5.0K combined installs across 28 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 77 stars, MIT license, `main` branch, last pushed 2026-12-18, 13 skill folders at the repo root with `references/` deep dives and a mini-app template, 94 files.
**Category:** ERP and Frappe framework development (DocTypes, APIs, Desk UI, Vue frontends, reports, testing and enterprise patterns)
**Quality Tier:** 🟠 Orange. 20 of 28 sampled skills, 3 scanners each: 49 Pass, 8 Warn, 3 Fail.

lubusin/frappe-skills is a LUBUS-maintained set of agent skills that give coding assistants structured Frappe and ERPNext knowledge. The goal is to stop assistants from generating outdated pre-v13 patterns, skipping permission checks in API handlers, or ignoring existing project tooling, by loading documented procedures per topic instead of guessing.

The repo ships 13 SKILL.md folders at the root (router, project-triage, app-development, doctype-development, api-development, desk-customization, frontend-development, printing-templates, reports, web-forms, testing, code-review, enterprise-patterns) with references/ files for deep dives. The skills.sh index lists 28 entries, so 15 names (mostly frappe- prefixed aliases plus ui-patterns) carry install counts without a matching directory in the current tree.

## Installation

Install all Frappe skills:

```bash
npx skills add lubusIN/frappe-skills
```

Install specific skills:

```bash
npx skills add lubusIN/frappe-skills --skills=doctype-development,api-development
```

Or clone and copy by hand, for example `cp -r doctype-development api-development ~/.claude/skills/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| frappe-manager | 370 | Indexed listing with no directory in the current tree; the entry-point role is served by the router and project-triage skills. |
| frappe-app-development | 234 | Indexed listing with no directory in the current tree; maps to the in-tree app-development skill for scaffolding and architecting Frappe apps. |
| frappe-frontend-development | 227 | Indexed listing with no directory in the current tree; maps to the in-tree frontend-development skill for Vue 3 apps. |
| doctype-development | 202 | Create and modify DocTypes: schema design, controllers, child tables and document lifecycle logic. |
| api-development | 199 | Build REST and RPC APIs with whitelisted methods, authentication and permission handling. |
| testing | 198 | Write and run unit, integration and UI tests, and set up CI for Frappe projects. |
| frontend-development | 197 | Build Vue 3 frontends with Frappe UI components, Lucide icons, design tokens and portal pages. |
| reports | 196 | Create Report Builder, Query Reports (SQL) and Script Reports (Python plus JS). |
| desk-customization | 195 | Customize the Frappe Desk UI with form scripts, list views, dialogs and client-side JavaScript APIs. |
| app-development | 195 | Scaffold and architect custom apps: structure, hooks, background jobs, service layers and hardening. |
| enterprise-patterns | 187 | Production patterns for CRM, Helpdesk and HRMS style apps with workflows, SLAs and integrations. |
| ui-patterns | 186 | Indexed listing with no directory in the current tree; UI conventions live in the frontend-development references. |
| printing-templates | 186 | Build print formats, email templates and web templates with Jinja, and configure letter heads. |
| frappe-doctype-development | 184 | Indexed listing with no directory in the current tree; maps to the in-tree doctype-development skill. |
| project-triage | 182 | Detect the Frappe project type, installed apps, version and tooling before making changes. |
| router | 178 | Entry point that routes a Frappe task to the appropriate specialized skill. |

The remaining 12 indexed listings range from 4 to 176 installs.

## Why This Matters for Hermes Agents

ERP work punishes wrong guesses: Frappe has specific patterns for DocType controllers, API whitelisting, permissions and the Query Builder that assistants commonly get wrong when they fall back to pre-v13 knowledge. These skills replace that guessing with documented procedures, verification steps and failure modes for each area.

The router and project-triage skills give an agent a cheap first step: detect the project type, installed apps and version, then route to the one skill that fits the task. That keeps context focused, since a Frappe repo spans data models, server APIs, Vue frontends and reports, and no single task needs all of them at once.

Builders extending ERPNext or a custom Frappe app get the same value: each skill ships a references/ directory with deep dives, so the agent loads the rule it needs without carrying the whole framework.

## Usage

| You say | What happens |
|---|---|
| "Add a new DocType with a child table" | Loads doctype-development and applies schema, controller and child-table conventions. |
| "Build an API endpoint with proper auth" | Loads api-development for whitelisted methods, authentication and permissions. |
| "Customize a form in the Desk" | Loads desk-customization for form scripts, list views and dialogs. |
| "Create a monthly sales report" | Loads reports for Report Builder, Query or Script Report patterns. |
| "Set up CI and tests for this app" | Loads testing for unit, integration and UI test patterns. |
| "Which skill should I use first?" | Loads router to detect the task type and route to the right specialist. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/lubusin/frappe-skills/main/router/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/lubusin/frappe-skills/main/api-development/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| frappe-manager | Pass | Pass | Warn |
| frappe-app-development | Pass | Pass | Pass |
| frappe-frontend-development | Pass | Pass | Pass |
| doctype-development | Pass | Pass | Warn |
| api-development | Pass | Warn | Fail |
| testing | Pass | Pass | Warn |
| frontend-development | Pass | Pass | Fail |
| reports | Pass | Pass | Pass |
| desk-customization | Pass | Pass | Pass |
| app-development | Pass | Pass | Warn |
| enterprise-patterns | Pass | Pass | Fail |
| ui-patterns | Pass | Pass | Pass |
| printing-templates | Pass | Pass | Warn |
| frappe-doctype-development | Pass | Pass | Pass |
| project-triage | Pass | Pass | Warn |
| router | Pass | Pass | Pass |
| frappe-api-development | Pass | Pass | Pass |
| frappe-desk-customization | Pass | Pass | Pass |
| web-forms | Pass | Pass | Warn |
| frappe-router | Pass | Pass | Pass |

20 of 28 indexed listings were sampled. Snyk is the source of all three Fails (api-development, frontend-development, enterprise-patterns) and most Warns, while every Gen Agent Trust Hub verdict is Pass, for 49 Pass, 8 Warn and 3 Fail overall.

## Limitations

- Snapshot data, verified 2026-12-24: 5,005 combined installs across 28 indexed listings; 77 GitHub stars; MIT; last pushed 2026-12-18. Counts drift over time.
- The skills.sh index lists 28 entries, but only 13 have directories in the current tree; frappe-manager, frappe-app-development, frappe-frontend-development, frappe-doctype-development and ui-patterns are index entries whose names map to in-tree skills but carry no separate directory.
- The 20 sampled listings exclude 8 index entries, so those 8 security pages on skills.sh have not been checked here.
- The README notes the skills were drafted with AI assistance and refined by humans, so treat them as guidance to verify against the official Frappe docs.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [Bagisto Agent Skills - Official Ecommerce Platform Setup](/hermes/skills/catalog/bagisto-agent-skills-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run project-triage first on any unfamiliar Frappe or ERPNext codebase.
- Keep SKILL.md short and push detail to references/, matching the repo's own authoring guideline.
- Copy only the skills a task needs rather than cloning all 13 folders.
- Use api-development's references for OAuth and rate-limiting specifics before exposing an endpoint.
- Remember the frappe- prefixed index entries have no directory to install; install the bare-name skill instead.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
