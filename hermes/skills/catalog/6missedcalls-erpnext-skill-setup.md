---
title: "ERPNext Frappe Developer Skill - Setup Guide"
description: "6missedcalls/erpnext-skill: 0.1K combined installs across 1 listing; Frappe Framework and ERPNext v15 API reference for Claude Code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/6missedcalls-erpnext-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "erpnext", "frappe", "api reference"]
---

# ERPNext Frappe Developer Skill - Setup Guide

**Source:** [6missedcalls/erpnext-skill](https://www.skills.sh/6missedcalls/erpnext-skill) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 10 stars, MIT license, `main` branch, last pushed 2026-02-27, a single `SKILL.md` at the repository root plus a `reference/` directory of module docs, 28 files.
**Category:** ERPNext/Frappe development reference (DocTypes, hooks, REST API, module docs)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

6missedcalls/erpnext-skill is a comprehensive Frappe Framework and ERPNext v15 development reference for Claude Code. It is a reference-only package with no executable code: when the agent detects a Frappe or ERPNext context, it loads the relevant documentation into its context window so it can scaffold apps, generate DocTypes, controllers and form scripts, and wire up hooks, scheduled tasks and doc events.

The reference covers the full API surface, including document and database APIs, controller lifecycle hooks, hooks configuration, REST API endpoints, and client-side form scripts, plus 14+ module references across finance, supply chain, HR, CRM and operations.

## Installation

```bash
npx skills add 6missedcalls/erpnext-skill
```

To install globally, available across all projects:

```bash
npx skills add 6missedcalls/erpnext-skill -g
```

To target a specific agent:

```bash
npx skills add 6missedcalls/erpnext-skill -a claude-code
```

Manual install by cloning into the Claude Code skills directory:

```bash
git clone https://github.com/6missedcalls/erpnext-skill.git ~/.claude/skills/erpnext-skill
```

Or add it as a plugin marketplace with `/plugin marketplace add 6missedcalls/erpnext-skill`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| erpnext-frappe-dev | 136 | Reference-only Frappe and ERPNext v15 API docs covering DocTypes, controllers, hooks, REST APIs, form scripts and module references. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

ERPNext and Frappe have a deep, specific API surface, and the failure mode for an agent is confidently writing plausible-looking code that does not match the framework. This skill removes that gap by loading authoritative reference material into context, so an agent scaffolds, extends and debugs against the real API rather than its training memory.

As a reference-only package it is a clean, low-risk pattern: nothing executes, nothing is installed beyond documentation, and the value is entirely in what the agent can cite while it works. That makes it an easy, safe first skill to add for any team touching Frappe.

The module references are organized for fast, targeted lookups, which matters when context is expensive. An agent can pull only the buying, selling, stock or payroll reference it needs for the task at hand instead of the whole corpus.

## Usage

| You say | What happens |
|---|---|
| "Create a custom app with an Invoice DocType" | Loads the skill and scaffolds a Frappe app with an idiomatic DocType. |
| "Add a webhook that syncs Sales Orders" | Loads the skill and wires the hook against the documented hooks API. |
| "Write a form script that validates line items" | Loads the skill and writes client-side JS with the correct field events. |
| "How do I run a bulk database query?" | Loads the skill and cites the database API reference. |
| "Add a scheduled job" | Loads the skill and wires it through hooks configuration. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/6missedcalls/erpnext-skill/main/SKILL.md | head -8
```

After installing, confirm the reference index is present:

```bash
ls ~/.claude/skills/erpnext-skill/reference/index.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| erpnext-frappe-dev | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listing, with 3 Pass, 0 Warn and 0 Fail across the three scanners. There is no other listing to review.

## Limitations

- Snapshot data, verified 2026-12-28: 136 combined installs across 1 indexed listing; 10 GitHub stars; MIT; last pushed 2026-02-27. Counts drift over time.
- Reference-only package: there is no executable code, so the skill cannot run checks or mutations on its own.
- The reference targets ERPNext v15 and the Frappe framework; behavior for other versions is not covered.
- Last pushed 2026-02-27, so the API reference may trail newer ERPNext releases.

## Related

- [Frappe Skills - ERP Development and Review](/hermes/skills/catalog/frappe-skills-setup)
- [Frappe Agent Skills - Framework Knowledge Suite Setup](/hermes/skills/catalog/lubusin-frappe-skills-setup)
- [Frappe Claude Skills Package - ERPNext Development Setup](/hermes/skills/catalog/freekheijting-frappe-claude-skill-package-setup)
- [Context7 Skill - Documentation Lookup via REST](/hermes/skills/catalog/context7-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start from reference/frappe-framework-complete.md, the single file covering the whole API surface.
- Let the agent auto-load the skill on Frappe and ERPNext projects; no manual invocation is needed.
- Scaffold with `bench new-app` and let the skill guide idiomatic DocTypes, controllers and hooks.
- Install globally with `-g` if you work across many Frappe projects.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
