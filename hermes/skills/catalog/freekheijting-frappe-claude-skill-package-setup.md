---
title: "Frappe Claude Skills Package - ERPNext Development Setup"
description: "freekheijting/frappe_claude_skill_package: 9.2K combined installs across 90 listings; 60 skills for Frappe and ERPNext v14-v16 development."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/freekheijting-frappe-claude-skill-package-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "frappe", "erpnext", "erp"]
---

# Frappe Claude Skills Package - Setup Guide

**Source:** [freekheijting/frappe_claude_skill_package](https://www.skills.sh/freekheijting/frappe_claude_skill_package) via skills.sh - 9.2K combined installs across 90 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 222 stars, MIT license (per README and LICENSE.md; the GitHub API reports NOASSERTION), `main` branch, last pushed 2026-09-17, one skill per `skills/source/<category>/<skill>/SKILL.md` with a references folder, 437 files.
**Category:** ERP development (Frappe Framework and ERPNext v14 through v16: syntax, core, implementation, error handling, operations, agents, testing)
**Quality Tier:** 🟠 Orange. 20 of 90 sampled skills, 3 scanners each: 45 Pass, 9 Warn, 6 Fail.

freekheijting/frappe_claude_skill_package is a deterministic skill suite for Frappe Framework and ERPNext development across v14, v15 and v16. The 90 indexed listings span seven categories: syntax (controllers, hooks, Jinja, doctypes), core (database, permissions, API, caching), implementation, error handling, operations, agents and testing. The repository is published by the OpenAEC Foundation, whose README clone URL points at the renamed repo.

The suite encodes hard-won lessons that stop an AI from producing Frappe code that looks right but fails in production. One example: Server Scripts block all imports, so `from frappe.utils import nowdate` fails silently while `frappe.utils.nowdate()` works. Each skill carries a decision tree, examples and reference files, and the agent skills (architect, debugger, validator, migrator, interpreter) wrap the catalog in planning and review workflows.

## Installation

The GitHub README carries no `npx skills add` line, so the skills.sh listing command is:

```bash
npx skills add freekheijting/frappe_claude_skill_package
```

To install every skill into Claude Code by hand, clone and copy the source tree:

```bash
git clone https://github.com/OpenAEC-Foundation/Frappe_Claude_Skill_Package.git
cp -r Frappe_Claude_Skill_Package/skills/source/* ~/.claude/skills/
```

For Claude.ai Web or Desktop, download the folders under `skills/source/`, ZIP each one individually and upload them through Settings, Capabilities, Skills. For Claude.ai Projects, upload the `SKILL.md` files to the project's Knowledge section.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| frappe-core-database | 149 | Frappe ORM and raw SQL: frappe.db, frappe.get_doc, frappe.get_list, caching and query performance. |
| frappe-core-permissions | 145 | Roles, user permissions, perm levels, data masking and permission hooks for v14-v16. |
| frappe-syntax-jinja | 142 | Jinja templates for print formats, email templates and portal pages with v16 Chrome PDF rendering. |
| frappe-core-api | 142 | REST and RPC API integration: authentication, webhooks and rate limiting. |
| frappe-impl-controllers | 140 | Document controllers: lifecycle hooks, validation, autoname and submittable workflows. |
| frappe-agent-architect | 137 | Multi-app architecture decisions, app splitting and cross-app communication. |
| frappe-agent-debugger | 136 | Debugging with bench console, tracebacks, log files and profiling. |
| frappe-agent-interpreter | 136 | Turning vague ERPNext requests into concrete technical specifications. |
| frappe-syntax-doctypes | 135 | DocType JSON: fieldtypes, naming rules, child tables and tree structures. |
| frappe-agent-validator | 134 | Reviewing Frappe code against best practices before deployment. |
| frappe-impl-hooks | 133 | hooks.py configuration: doc_events, scheduler_events and doctype overrides. |
| frappe-errors-database | 133 | Database error handling with error-to-fix mapping for v14-v16. |
| frappe-impl-whitelisted | 133 | @frappe.whitelist() API endpoints with permission patterns and error handling. |
| frappe-syntax-customapp | 133 | Custom app scaffolding: structure, pyproject.toml, patches and fixtures. |

The remaining 76 indexed listings range from 2 to 132 installs.

## Why This Matters for Hermes Agents

Frappe and ERPNext are large frameworks with many version-specific pitfalls, and an agent working from general Python knowledge generates code that looks plausible but fails against the actual framework surface. This suite turns that domain knowledge into deterministic, task-scoped skills an agent loads on demand, so it reaches for `frappe.qb` instead of raw SQL, or `extend_doctype_class` on v16, without being told.

The separation into syntax, core, implementation, errors, operations and agents matters for routing: a narrow request loads a narrow skill, and the agent skills (interpreter, validator, migrator, architect, debugger) orchestrate across the catalog. That keeps the context small while still covering the full v14-v16 surface.

For builders shipping custom Frappe apps, the value is reviewable determinism: skills carry decision trees and reference files, so a Hermes agent can justify a hook choice or a migration step rather than improvising. The validator skill closes the loop by checking generated code before it deploys.

## Usage

| You say | What happens |
|---|---|
| "Make invoice auto-calculate" | Loads frappe-agent-interpreter and turns the vague request into a concrete technical spec. |
| "Debug this traceback" | Loads frappe-agent-debugger and inspects it with bench console and log files. |
| "Add a REST endpoint" | Loads frappe-core-api or frappe-impl-whitelisted and builds the endpoint with auth and rate limiting. |
| "Migrate my app from v14 to v16" | Loads frappe-agent-migrator and detects breaking changes before the upgrade. |
| "Review my controller before deploy" | Loads frappe-agent-validator and reports corrections against best practices. |
| "Why is my ERPNext slow" | Loads frappe-ops-performance and profiles MariaDB, Redis and slow queries. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/freekheijting/frappe_claude_skill_package/main/skills/source/core/frappe-core-database/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/freekheijting/frappe_claude_skill_package/main/skills/source/agents/frappe-agent-architect/SKILL.md | head -8
```

After installing, confirm the skill folder is present under the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| frappe-core-database | Pass | Pass | Warn |
| frappe-core-permissions | Pass | Pass | Fail |
| frappe-syntax-jinja | Pass | Pass | Warn |
| frappe-core-api | Pass | Pass | Fail |
| frappe-impl-controllers | Pass | Pass | Warn |
| frappe-agent-architect | Pass | Pass | Pass |
| frappe-agent-debugger | Pass | Pass | Fail |
| frappe-agent-interpreter | Pass | Pass | Pass |
| frappe-syntax-doctypes | Pass | Pass | Warn |
| frappe-agent-validator | Pass | Pass | Fail |
| frappe-impl-hooks | Pass | Pass | Warn |
| frappe-errors-database | Pass | Pass | Pass |
| frappe-impl-whitelisted | Pass | Pass | Fail |
| frappe-syntax-customapp | Pass | Pass | Warn |
| frappe-testing-unit | Pass | Pass | Pass |
| frappe-core-cache | Pass | Pass | Warn |
| frappe-syntax-query-builder | Pass | Pass | Pass |
| frappe-agent-migrator | Pass | Pass | Warn |
| frappe-syntax-hooks | Pass | Pass | Warn |
| frappe-ops-performance | Pass | Pass | Fail |

The sample covers 20 of 90 indexed listings, with 45 Pass, 9 Warn and 6 Fail across the three scanners. All six Fail cells sit in the Snyk column (frappe-core-permissions, frappe-core-api, frappe-agent-debugger, frappe-agent-validator, frappe-impl-whitelisted, frappe-ops-performance), while the Gen Agent Trust Hub and Socket columns read Pass for every sampled skill. The other 70 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-28: 9,180 combined installs across 90 indexed listings; 222 GitHub stars; MIT (per README; GitHub API reports NOASSERTION); last pushed 2026-09-17. Counts drift over time.
- The README counts 61 skills while the repository description states 60, and skills.sh indexes 90 listings, so the catalog size differs by source.
- The README clone URL points to OpenAEC-Foundation/Frappe_Claude_Skill_Package while skills.sh lists freekheijting/frappe_claude_skill_package; GitHub redirects the latter to the former.
- Only 20 of the 90 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- Install instructions target Claude Code and Claude.ai; other agents install through the skills.sh listing command.

## Related

- [Frappe Skills - ERP Development and Review](/hermes/skills/catalog/frappe-skills-setup)
- [Frappe Agent Skills - Framework Knowledge Suite Setup](/hermes/skills/catalog/lubusin-frappe-skills-setup)
- [ERPNext Frappe Developer Skill - Setup Guide](/hermes/skills/catalog/6missedcalls-erpnext-skill-setup)
- [Odoo Skills - Addon and OCA Migration Setup](/hermes/skills/catalog/mart337i-odoo-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the categories a job needs; all 90 at once makes a long skill list.
- Pin the target version when asking, since each skill documents v14, v15 and v16 behavior separately.
- Pair frappe-agent-validator with generated code so it is reviewed before deployment.
- Use frappe-agent-debugger with bench console for live inspection instead of reading tracebacks alone.
- Treat the reference files as the source of truth for hook choices and migration steps.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
