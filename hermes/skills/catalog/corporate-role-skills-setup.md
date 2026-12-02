---
title: "Corporate Role Skills - Role-Based Claude Skills Setup"
description: "w95/awesome-claude-corporate-skills: 4.3K combined installs across 96 indexed listings. Production-ready Claude skills organized by corporate role."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/corporate-role-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-01"
tags: ["hermes skill", "agent skill", "skill setup", "corporate", "finance", "claude"]
---

# Corporate Role Skills - Setup Guide

**Source:** [w95/awesome-claude-corporate-skills](https://www.skills.sh/w95/awesome-claude-corporate-skills) via skills.sh - 4.3K combined installs across 96 indexed listings; first seen 2026-12-01 (Dec 1 evening sweep)

**GitHub:** [w95/awesome-claude-corporate-skills](https://github.com/w95/awesome-claude-corporate-skills), 349 stars, MIT license, branch main, last pushed 2026-02-26, not archived. Skills live under numbered role directories, `NN-<role>/<name>/SKILL.md`, with references and templates alongside many skills.

**Category:** Corporate Roles - Claude skills organized by business function

**Quality Tier:** 🟡 Yellow. 12 of 96 sampled: 34 Pass, 2 Warn, 0 Fail verdicts; the Warns sit on pitch-deck (Snyk) and 3-statements (Snyk).

w95/awesome-claude-corporate-skills is a curated collection of 166 Claude skills organized into 14 corporate role categories, from executive leadership and finance to legal, sales, operations, and document processing. Each skill is a SKILL.md with YAML frontmatter, step-by-step instructions, and templates, written to run in Claude Code, Claude Cowork, and the API.

The README positions the collection as expert playbooks: each skill encodes domain knowledge and edge-case handling so Claude produces consistent output. skills.sh indexes 96 of the 166 skills, and the deepest indexed coverage sits in finance, legal, and operations.

## Installation

Clone the full collection, then copy whole roles or individual skills into your skills directory:

```bash
git clone https://github.com/w95/awesome-claude-corporate-skills.git
cp -r awesome-claude-corporate-skills/02-finance-accounting/. ~/.claude/skills/
cp -r awesome-claude-corporate-skills/02-finance-accounting/dcf-model ~/.claude/skills/
claude
```

In Claude Cowork, select the repository folder as your workspace and all in-scope skills become available. For manual or API use, open any SKILL.md directly as reference material.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| sop-builder | 92 | Create SOPs with step-by-step workflows, RACI matrices, and approval chains |
| business-case-builder | 69 | Build business cases with cost-benefit analysis, ROI, and risk assessment |
| incident-postmortem | 60 | Write blameless incident postmortems with timelines and root cause analysis |
| kpi-dashboard | 59 | Build executive dashboards and scorecards for tracking business metrics |
| strategic-planning | 55 | Develop long-term strategy, OKRs, vision statements, and SWOT analyses |
| contract-review | 55 | Review contracts against a negotiation playbook with redline suggestions |
| legal-risk-assessment | 54 | Classify legal risks by severity and likelihood with escalation criteria |
| interactive-dashboard-builder | 53 | Build self-contained interactive HTML dashboards with Chart.js |
| dcf-model | 52 | Build DCF valuation models with WACC and sensitivity analysis from SEC filings |
| pitch-deck | 51 | Populate investment banking pitch deck templates from source data |
| compliance | 51 | Navigate privacy regulations like GDPR and CCPA and handle data subject requests |
| 3-statements | 51 | Complete 3-statement financial model templates (income, balance sheet, cash flow) |
| nda-triage | 50 | Automated triage of NDAs |
| board-meeting-prep | 49 | Board decks, agendas, and governance materials |
| sql-queries | 49 | SQL query generation |
| lbo-model | 49 | Leveraged buyout modeling |

The remaining 80 indexed listings range from 40 to 48 installs.

## Why This Matters for Hermes Agents

This collection is a ready-made library of corporate playbooks, so a Hermes builder does not have to encode business expertise from scratch. Each skill is role-scoped and trigger-driven, which makes it straightforward to route a task to the right playbook by function. The finance section is the strongest model: it decomposes investment banking work into discrete skills like dcf-model, lbo-model, and 3-statements, each with its own templates and reference files, rather than one oversized finance skill. The SKILL.md format with frontmatter triggers matches the open skill format Hermes uses, so these skills are portable reference material. The caution is breadth over depth in places: many skills are thin one-page playbooks, so review a SKILL.md before relying on it for regulated or high-stakes work.

## Usage

| You say | What happens |
|---|---|
| "Write an SOP for this process" | sop-builder produces step-by-step workflows with RACI and approval chains |
| "Review this vendor contract" | contract-review flags deviations from the playbook and suggests redlines |
| "Value this company" | dcf-model builds a discounted cash flow model with sensitivity analysis |
| "Prepare the board deck" | board-meeting-prep assembles decks, agendas, and governance materials |
| "Triage this stack of NDAs" | nda-triage sorts and classifies NDAs automatically |
| "Build a dashboard for these metrics" | interactive-dashboard-builder writes a self-contained Chart.js HTML dashboard |

## Verification

Confirm skills landed in the skills directory:

```bash
ls ~/.claude/skills/
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/w95/awesome-claude-corporate-skills/main/07-operations/sop-builder/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| sop-builder | Pass | Pass | Pass |
| business-case-builder | Pass | Pass | Pass |
| incident-postmortem | Pass | Pass | Pass |
| kpi-dashboard | Pass | Pass | Pass |
| strategic-planning | Pass | Pass | Pass |
| contract-review | Pass | Pass | Pass |
| legal-risk-assessment | Pass | Pass | Pass |
| interactive-dashboard-builder | Pass | Pass | Pass |
| dcf-model | Pass | Pass | Pass |
| pitch-deck | Pass | Pass | Warn |
| compliance | Pass | Pass | Pass |
| 3-statements | Pass | Pass | Warn |

Two sampled skills carry a Snyk Warn (pitch-deck and 3-statements); none failed. The other 84 indexed listings were not sampled.

## Limitations

- Snapshot data, verified 2026-12-01: 4,314 combined installs across 96 indexed listings; 349 GitHub stars; MIT license; last pushed 2026-02-26. Counts drift over time.
- The skills.sh index (96 listings) covers only part of the README's 166-skill collection.
- Many skills are short one-page playbooks; review a SKILL.md before relying on it for regulated or high-stakes work.
- Individual skills sourced from external repositories may carry their own licenses, per the README.
- Install counts are skills.sh metrics and may not reflect actual repository usage.

## Related

- [PeterHdd Agent Skills - Role-Based Engineering Setup](/hermes/skills/catalog/peterhdd-agent-skills-setup)
- [AI Marketing Skills - GTM and Content Suite](/hermes/skills/catalog/brianrwagner-ai-marketing-skills-setup)
- [Boshu2 AgentOps Skills - AI Coding Ops Setup](/hermes/skills/catalog/boshu2-agentops-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Copy whole role directories to start, then prune individual skills once you know which ones you actually use.
- Use the finance skills together as a modeling pipeline rather than one-off lookups.
- Treat legal and compliance skills as drafting aids, not a substitute for counsel.
- The README's skill template is a good starting point for authoring your own role-scoped skills.
- Check each skill's source before redistribution, since some are sourced from external repositories with their own licenses.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
