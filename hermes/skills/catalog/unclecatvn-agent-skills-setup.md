---
title: "Odoo Agent Skills - Version-Aware Odoo Development Setup"
description: "unclecatvn/agent-skills: 6.7K combined installs across 16 indexed listings. Version-aware Odoo 16-19 skills that ground agents in real Odoo source."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/unclecatvn-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "odoo", "erp"]
---

# Odoo Agent Skills - Setup Guide

**Source:** [unclecatvn/agent-skills](https://skills.sh/unclecatvn/agent-skills) via skills.sh - 6.7K combined installs across 16 indexed listings; verified 2026-12-02

**GitHub:** [unclecatvn/agent-skills](https://github.com/unclecatvn/agent-skills), 155 stars, MIT license, branch main, last pushed 2026-10-22, not archived. Version references live in skills/odoo-16.0, skills/odoo-17.0, skills/odoo-18.0 and skills/odoo-19.0, alongside the odoo-workflow, odoo-commit and dtg-base skills and two tracer and review agents.

**Category:** Odoo - version-aware ERP development references, a trace-first workflow, and review agents

**Quality Tier:** 🟡 Yellow. 10 of 16 skills sampled: 25 Pass, 5 Warn, 0 Fail verdicts across the three scanners.

unclecatvn/agent-skills is version-aware Odoo expertise shipped as agent skills. It ships version-specific references for each Odoo version from 16.0 through 19.0, where each set opens with a SKILL.md index and an api-highlights list of what not to use in that version, then one guide per topic: models, fields, decorators, views, OWL, security, controllers, actions, data, reports, testing, performance, transactions, migrations, translations, mixins and manifests. The odoo-workflow skill wraps a trace-first procedure: resolve the runtime and version, trace the real source with a bundled read-only helper, write a cited context map where every claim carries a file:line, implement the smallest change, then prove it on a throwaway database. Two agents, a code tracer and a scored code reviewer, share the same version and runtime rules.

The suite exists to stop an AI assistant from writing plausible but wrong Odoo code: fields, methods or xmlids that do not exist in the base addon, an xpath anchor another module adds, an override on the wrong hook, a renamed stored field without a migration, or a test run that passes because zero tests ran. The install index lists 16 skills; the table below shows the 13 with the most installs.

## Installation

```bash
npx skills add unclecatvn/agent-skills
```

Choose the skills and your assistant in the installer. Install odoo-workflow plus the references for your Odoo version (odoo-16, odoo-17, odoo-18 or odoo-19). This route installs skills only, not the standalone agents or rules.

Claude Code plugin alternative, which installs skills and agents together:

```bash
claude plugin marketplace add unclecatvn/agent-skills
claude plugin install agent-skills@unclecat-agent-skills
```

A bundled CLI copies a selected skill directory to a known location:

```bash
npx @unclecat/agent-skills-cli init --ai cursor --skill skills --version odoo-18.0
```

Requirements: Node.js 18+ for the CLI routes, Python 3.8+ for the workflow helper (standard library only), and a local checkout of the Odoo source your project runs, community plus enterprise if you use it.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| odoo-19 | 2,124 | Odoo 19 version references and API highlights |
| odoo-18 | 1,560 | Odoo 18 version references and API highlights |
| code-review | 444 | Code review for agent changes |
| ai-vibe-slides | 424 | AI slide-deck creation |
| odoo-17 | 411 | Odoo 17 version references and API highlights |
| dtg-base | 348 | DTGBase utilities: dates, timezones, batches, barcodes, text and files |
| brainstorming | 277 | Brainstorming and idea generation |
| writing-skills | 245 | Writing and editing guidance |
| mcp-builder | 226 | Model Context Protocol server scaffolding |
| payment-integration | 213 | Payment provider integration |
| odoo-commit | 148 | Odoo-style commit messages and explicit staging |
| odoo-16 | 121 | Odoo 16 version references and API highlights |
| odoo-workflow | 100 | Trace-first procedure for every Odoo change |

The remaining 3 indexed listings range from 2 to 18 installs.

## Why This Matters for Hermes Agents

This suite targets the exact failure mode that makes an AI coding assistant unreliable in Odoo: plausible code that references a field, method or xmlid that does not exist in the installed base addons. Its value is grounding over style. The workflow refuses to answer from memory; every claim in its cited context map carries a file:line, NOT FOUND, UNCERTAIN or AMBIGUOUS tag, and the definition of done requires a test summary that counts more than zero tests on a throwaway database. The README benchmark is honest about the trade: a strong model that can read the source already avoids shipping broken code, and the skill's gain is completeness (cited sources, the migration a stored field needs, tests that provably ran) at roughly twice the tokens. For a Hermes agent doing Odoo work, that is useful discipline, and the fast path keeps trivial edits cheap.

## Usage

| You say | What happens |
|---|---|
| "In module sale_extra, add a boolean x_rush to sale orders and show it after the warehouse on the form" | odoo-workflow traces the model and field, writes a cited context map, then implements the smallest change |
| "Fix this install error: the xpath cannot be located in parent view" | odoo-workflow treats the innermost frame in your module as the first citation and traces the real view |
| "After a sale order is confirmed, post the picking names in the chatter" | odoo-workflow traces action_confirm through _action_confirm and hooks the right one |
| "Rename or remove a stored field" | odoo-workflow requires a version bump and a migrations/<version>/ script |
| "Review the diff of sale_extra for Odoo 18" | the odoo-code-review agent scores the change for correctness, security and version standards |

## Verification

After install, confirm the skills registered:

```bash
npx skills list
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/unclecatvn/agent-skills/main/skills/odoo-workflow/SKILL.md
```

Run the bundled trace helper from a clone to confirm runtime detection sees your Odoo source:

```bash
python3 /path/to/agent-skills/skills/odoo-workflow/scripts/odoo_trace.py env
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| odoo-19 | Pass | Warn | Pass |
| odoo-18 | Pass | Warn | Pass |
| code-review | Pass | Pass | Warn |
| ai-vibe-slides | Pass | Pass | Pass |
| odoo-17 | Pass | Pass | Pass |
| dtg-base | Pass | Pass | Pass |
| brainstorming | Pass | Pass | Pass |
| writing-skills | Pass | Pass | Pass |
| mcp-builder | Pass | Pass | Warn |
| payment-integration | Pass | Pass | Warn |

Across the 10 sampled skills the three scanners returned 25 Pass, 5 Warn and 0 Fail cells. The remaining 6 listings have no published verdicts.

## Limitations

- Snapshot data, verified 2026-12-02: 6,664 combined installs across 16 indexed listings; 155 GitHub stars; MIT license; last pushed 2026-10-22. Counts drift over time.
- A single Odoo-focused suite rather than a broad toolkit; the Odoo 16.0 and 17.0 references are maintained without a full re-verification against a checkout.
- The README is bilingual (English and Vietnamese); the reference guides themselves are English.
- MIT licensed and an independent community project, not an official Odoo product.
- The npx skills route installs skills only, not the standalone tracer and review agents or the rules, and several indexed listings (ai-vibe-slides, brainstorming, writing-skills, mcp-builder, payment-integration) are not documented in the repository README.

## Related

- [Managed Code Dotnet Skills - .NET Skill Catalog Setup](/hermes/skills/catalog/managedcode-dotnet-skills-setup)
- [DevOps Skills - Field Guide Library Setup](/hermes/skills/catalog/devops-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install odoo-workflow plus the references matching your Odoo version; the workflow triggers on Odoo work without being named, but naming it on the first run helps.
- Ask for the evidence after a change: the cited context map, the test summary line, and which checks were skipped and why.
- Keep the Odoo source checkout the conf points to, or the helper can only cite what is on disk.
- Use the fast path for trivial edits (a label, help text, typo or manifest bump) to avoid paying roughly twice the tokens on a small change.
- Pin one odoo.conf in .claude/odoo.json when two configs match, or the helper stops instead of guessing.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
