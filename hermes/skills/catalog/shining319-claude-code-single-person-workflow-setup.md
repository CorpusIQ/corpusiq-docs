---
title: "Single Person Workflow - Solo Dev Plugin Suite Setup"
description: "shining319/claude-code-single-person-workflow: 0.5K combined installs across 6 listings; solo-dev plugins from writing to architecture."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/shining319-claude-code-single-person-workflow-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "product development", "solo developer", "claude code", "workflow"]
---

# Single Person Workflow - Setup Guide

**Source:** [shining319/claude-code-single-person-workflow](https://www.skills.sh/shining319/claude-code-single-person-workflow) via skills.sh - 0.5K combined installs across 6 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 24 stars, MIT license, `master` branch, last pushed 2026-09-23, six plugins at `plugins/<name>/skills/<name>/SKILL.md` with `references/` files, plus a top-level `skills/` mirror and seven workflow agents (262 files).
**Category:** Product development / solo-founder workflow plugins
**Quality Tier:** 🟢 Green. 6 of 6 sampled skills, 3 scanners each: 18 Pass, 0 Warn, 0 Fail.

Single Person Workflow is a curated marketplace of Claude Code plugins for solo product development, from writing documentation to database design, product management, UI/UX design and solution architecture. Each plugin wraps one focused skill, and two bundled plugins (`product-development-suite` and `product-workflow-agents`) package all six skills or seven workflow agents respectively.

The skills are bilingual (Chinese and English) and produce fixed deliverables: a PRD and task backlog from product-manager, schemas with SQL and DrawDB JSON from database-designer, and architecture documents with ADRs from solution-architect. All six skills carry Pass verdicts across all three scanners.

## Installation

Install an individual plugin:

```bash
claude plugin install github:shining319/claude-code-single-person-workflow/plugins/database-designer
```

Install the all-in-one suite:

```bash
claude plugin install github:shining319/claude-code-single-person-workflow/plugins/product-development-suite
```

Install the entire marketplace:

```bash
claude plugin install github:shining319/claude-code-single-person-workflow
```

The README carries no `npx skills` line; the skills.sh listing command is `npx skills add shining319/claude-code-single-person-workflow`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| academic-writing-style | 334 | Personalized academic writing in Chinese and English: write drafts, polish to remove AI markers, or learn the user's own style. |
| product-manager | 52 | Produce a PRD (personas, epics, user stories, acceptance criteria) then a task backlog with hours and dependencies. |
| solution-architect | 46 | Turn product requirements into system architecture: stack selection, data architecture, deployment, security and ADRs. |
| ui-designer | 27 | Turn requirements into UI/UX design: page structure, components, color schemes and design specs. |
| database-designer | 24 | Generate complete schemas with tables, fields, indexes and ER diagrams, plus SQL and DrawDB JSON/DBML. |
| ui-ux-pro-max | 20 | Data-driven UI/UX design intelligence: searchable styles, palettes, font pairings and framework stacks. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

A solo founder needs the same breadth of artifacts as a team, but no team to produce them. This marketplace packages that breadth into focused skills, one for each stage of a product build, plus a workflow agent that orchestrates them. A Hermes agent can adopt the same division of labor: write the PRD, then the architecture, then the database, then the UI.

The ordering rule in product-manager is the part worth copying: the PRD comes first, and the task backlog is generated only after the architecture document, database design and completed PRD all exist. That dependency discipline prevents an agent from inventing a task breakdown before the technical decisions are made. The output convention, everything under `outputs/<project-name>/`, is also a clean pattern for keeping an agent's many artifacts organized per project.

## Usage

| You say | What happens |
|---|---|
| "Design a database for an e-commerce system" | database-designer generates schema docs, SQL and DrawDB files. |
| "Create a PRD for my mobile app" | product-manager writes a PRD with personas, epics, user stories and sprint planning. |
| "Help me choose a tech stack" | solution-architect produces a stack selection and architecture document. |
| "Design the UI for my dashboard" | ui-designer produces layout, components and design specs. |
| "Polish this draft to reduce AI tone" | academic-writing-style revises the draft to remove AI markers. |
| "Design a SaaS dashboard in glassmorphism" | ui-ux-pro-max searches its style and palette knowledge base. |

## Verification

Confirm the skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/shining319/claude-code-single-person-workflow/master/plugins/product-manager/skills/product-manager/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/shining319/claude-code-single-person-workflow/master/plugins/solution-architect/skills/solution-architect/SKILL.md | head -8
```

After installing, confirm the plugin is registered in Claude Code and that slash commands such as `/product-manager` and `/spw-db` are available.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| academic-writing-style | Pass | Pass | Pass |
| product-manager | Pass | Pass | Pass |
| solution-architect | Pass | Pass | Pass |
| ui-designer | Pass | Pass | Pass |
| database-designer | Pass | Pass | Pass |
| ui-ux-pro-max | Pass | Pass | Pass |

The sample covers all 6 indexed listings, and every listing carries Pass across all three scanners with no Warn or Fail verdicts. The skills are instruction and reference files that run no external scripts of their own, though ui-ux-pro-max ships Python search helpers that read its local CSV data.

## Limitations

- Snapshot data, verified 2026-12-18: 503 combined installs across 6 indexed listings; 24 GitHub stars; MIT license; last pushed 2026-09-23. Counts drift over time.
- The repo uses a `master` branch (not `main`); every raw URL and install path reflects that.
- Install commands in the README target Claude Code plugins (`claude plugin install github:...`); other agents rely on the skills.sh listing command.
- The tree duplicates each skill across `plugins/<name>/`, `plugins/product-development-suite/`, `plugins/product-workflow-agents/` and a top-level `skills/` mirror.
- The ui-ux-pro-max skill includes a Python search script and CSV data files; review `scripts/search.py` before use.

## Related

- [Claude Night Market - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/athola-claude-night-market-setup)
- [Bitwarden AI Plugins - Security Review Suite Setup](/hermes/skills/catalog/bitwarden-ai-plugins-setup)
- [Claude Skills Marketplace - Engineering Workflow Setup](/hermes/skills/catalog/claude-skills-marketplace-setup)
- [Han Skills - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/han-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the `product-development-suite` plugin to get all six skills in one command.
- Install `product-workflow-agents` to get the seven agents and the `/build-dev-workflow` orchestration command.
- Follow the recommended order: `/product-manager`, then `/solution-architect`, then `/database-designer`, then `/product-manager` again to generate the task backlog.
- Use slash commands for deterministic activation and natural language for discovery.
- Outputs land under `outputs/<project-name>/` by default; keep each project isolated there.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
