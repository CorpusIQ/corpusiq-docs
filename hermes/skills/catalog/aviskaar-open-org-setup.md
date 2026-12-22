---
title: "Open Org - Autonomous Organization Skills Setup"
description: "aviskaar/open-org: 0.6K combined installs across 87 listings; the world's first fully autonomous organization skills and agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aviskaar-open-org-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "autonomous org", "finance", "marketing", "security"]
---

# Open Org - Setup Guide

**Source:** [aviskaar/open-org](https://www.skills.sh/aviskaar/open-org) via skills.sh - 0.6K combined installs across 87 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 9 stars, NOASSERTION license (the README badge and a LICENSE file state Apache 2.0), `main` branch, last pushed 2026-05-11, skills under `skills/<name>/SKILL.md` with `.claude/` team configs and hooks plus a `template/` (162 files).
**Category:** Autonomous organization / enterprise agent skills
**Quality Tier:** 🟡 Yellow. 20 of 87 sampled skills, 3 scanners each: 57 Pass, 3 Warn, 0 Fail.

Open Org is a Claude Code plugin marketplace that packages an entire company org chart as composable agent skills, billing itself as the world's first fully autonomous organization and aimed at one-person companies scaling to unicorn status. Orchestrator skills such as cfo-finance, cro-investor-relations, strategic-partnerships and cmo-marketing commission specialist sub-skills the way a real org would.

The catalog spans research, engineering, GTM and sales, marketing, strategic partnerships, investor relations, finance and operations, and security and compliance. Each skill follows the Agent Skills Specification, and the README documents multi-agent coordination through `.claude/teams/` configs and an Agent Teams model.

## Installation

The README installs through the Claude Code plugin marketplace rather than npx:

```bash
/plugin marketplace add aviskaar/open-org
/plugin install lead-researcher@open-org
```

The `npx skills add aviskaar/open-org` line is the skills.sh listing command; the README carries none. Install only the skills you need, and enable Auto Update to receive new skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| payroll-compensation | 124 | Orchestrate payroll, salary admin, benefits and equity across jurisdictions. |
| cfo-finance | 117 | Top-level finance orchestrator: planning, board reports and coordination of AP, AR, payroll and tax. |
| application-security | 11 | AppSec program: secure SDLC, SAST/DAST toolchains, OWASP Top 10 and bug bounty. |
| accounts-payable | 10 | Manage vendor invoices, PO generation, three-way matching and reimbursements. |
| invoice-management | 9 | Generate, dispatch, track and collect customer invoices through the full lifecycle. |
| salary-management | 8 | Run payroll cycles, salary changes, payslips and final settlements. |
| proposal-writer | 8 | Write internal or customer-facing proposals with evidence-backed structure. |
| tax-compliance | 7 | Manage corporate, sales, payroll and multi-jurisdiction tax obligations. |
| revenue-operations | 7 | Orchestrate invoicing, billing, revenue recognition and commission tracking. |
| expense-management | 7 | Run the full expense lifecycle: submission, approval and reimbursement. |
| strategic-partnerships | 6 | Top-level partnership orchestrator from strategy to joint GTM and finance. |
| roadmap-planner | 6 | Build a product roadmap from PRDs, priorities and engineering capacity. |
| purchase-order-management | 6 | Manage the PO lifecycle: requisition, approval, matching and closure. |
| partner-strategy | 6 | Define partnership thesis, market mapping and build-vs-partner decisions. |
| partner-negotiation | 6 | Structure and negotiate LOI, MOU, co-sell, reseller and JV agreements. |
| ieee-paper-generator | 6 | Generate publication-ready IEEE papers from experiment data. |
| cro-investor-relations | 6 | Top-level fundraising orchestrator from investor research to round close. |

The remaining 70 indexed listings range from 2 to 5 installs.

## Why This Matters for Hermes Agents

Open Org is a worked example of the composable-skill-stack pattern: a handful of orchestrator skills delegate to dozens of specialist skills, mirroring a real team structure. For an agent builder, the value is the hierarchy itself, not any single skill.

The long tail matters too. 87 indexed listings means the org chart covers finance, security, marketing, partnerships and research end to end, and an agent can install one department rather than the whole catalog. The README explicitly documents multi-agent coordination through team configs, which is rare in a skill repository.

The tradeoff is maturity: nine stars, a NOASSERTION license and a low-install tail mean this is early and opinionated. Treat the orchestration pattern as the reusable part and audit the individual skills before depending on them.

## Usage

| You say | What happens |
|---|---|
| "Run payroll for this month's cycle" | payroll-compensation commissions salary-management and produces the payroll run. |
| "Build me a board pack for the quarter" | cfo-finance orchestrates the finance sub-skills into board-ready reports. |
| "Automate investor outreach for our round" | cro-investor-relations drives research, pitch deck and outreach through its sub-skills. |
| "Set up an AppSec program" | application-security designs the secure SDLC and toolchain. |
| "Write a proposal for this enterprise account" | proposal-writer produces a structured, evidence-backed proposal. |
| "Plan our partnership thesis for next year" | partner-strategy maps the market and makes build-vs-partner calls. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/aviskaar/open-org/main/skills/cfo-finance/SKILL.md | head -12
```

The marketplace is registered via `/plugin marketplace add aviskaar/open-org`; run `/plugin` and open the Discover tab to confirm the catalog lists skills before installing any.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| payroll-compensation | Pass | Pass | Pass |
| cfo-finance | Pass | Pass | Pass |
| application-security | Pass | Pass | Pass |
| accounts-payable | Pass | Pass | Warn |
| invoice-management | Pass | Pass | Pass |
| salary-management | Pass | Pass | Pass |
| proposal-writer | Pass | Pass | Pass |
| tax-compliance | Pass | Pass | Pass |
| revenue-operations | Pass | Pass | Pass |
| expense-management | Pass | Pass | Pass |
| strategic-partnerships | Pass | Pass | Pass |
| roadmap-planner | Pass | Pass | Pass |
| purchase-order-management | Pass | Pass | Pass |
| partner-strategy | Pass | Pass | Pass |
| partner-negotiation | Pass | Pass | Pass |
| ieee-paper-generator | Pass | Pass | Pass |
| cro-investor-relations | Pass | Pass | Pass |
| whitepaper-engine | Pass | Pass | Warn |
| stakeholder-intel | Pass | Pass | Warn |
| security-operations | Pass | Pass | Pass |

The sample covers 20 of 87 indexed listings. All 20 pass the Gen Agent Trust Hub and Socket; three skills (accounts-payable, whitepaper-engine, stakeholder-intel) carry a Warn on Snyk. No sampled skill carries a Fail.

## Limitations

- Snapshot data, verified 2026-12-21: 645 combined installs across 87 indexed listings; 9 GitHub stars; NOASSERTION license; last pushed 2026-05-11. Counts drift over time.
- The license is inconsistent: GitHub reports NOASSERTION while the README badge and a LICENSE file state Apache 2.0. Treat it as Apache 2.0 per the repo's own file, but flag the metadata gap.
- The install index (87 listings) and the tree differ: the tree also carries ai-engineer and auto-website-builder, which are not in the indexed rows.
- The repo is early (9 stars, last pushed 2026-05-11), so treat skills as templates to audit rather than production components.
- The `.claude/teams/` and hooks assume Claude Code; the skill layer reads in other agents, but the team orchestration is Claude-specific.

## Related

- [AI Marketing Skills - Growth, SEO and Content Ops Setup](/hermes/skills/catalog/ericosiu-ai-marketing-skills-setup)
- [AI Business Skills - 147-Skill Marketing Team for Agents](/hermes/skills/catalog/ai-business-skills-setup)
- [ARIS Skills - Autonomous ML Research Setup](/hermes/skills/catalog/auto-claude-code-research-in-sleep-setup)
- [Ane Work Package - Research and Ops Skills Setup](/hermes/skills/catalog/gasserane-personal-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one department at a time via `/plugin install <skill>@open-org` rather than the whole 87-skill catalog.
- Start from an orchestrator (cfo-finance, cro-investor-relations) and let it commission its sub-skills.
- Use the `template/SKILL.md` frontmatter as a reference for your own skills; it is the repo's own contribution standard.
- Enable Auto Update in Claude Code so new skills arrive without re-installing.
- Audit any skill that touches money or private data; the sampled verdicts are clean but cover only 20 of 87 listings.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
