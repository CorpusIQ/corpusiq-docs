---
title: "FinanceSkills - Accounting and Audit Skill Suite Setup"
description: "gajetoso/financeskills: 3,521 combined installs across 48 indexed listings of finance, accounting, audit, and compliance skills for AI agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/financeskills-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "finance", "accounting", "audit", "compliance"]
---

# FinanceSkills - Setup Guide

**Source:** [gajetoso/financeskills](https://www.skills.sh/gajetoso/financeskills) via skills.sh - 3,521 combined installs across 48 indexed listings; first seen 2026-12-05 (morning sweep).

**GitHub:** [gajetoso/financeskills](https://github.com/GAJETOso/financeskills), 52 stars, MIT license, branch main, last pushed 2026-12-01, not archived. 48 SKILL.md files under `skills/<name>/` in a 679-file tree.

**Category:** Finance and Accounting Skills - AI agent skills for financial professionals.

**Quality Tier:** 🟢 Green - MIT, 52 stars and last pushed 2026-12-01; the 20 sampled skills carry no Fail cells.

gajetoso/financeskills is a large collection of AI agent skills for finance, accounting, audit, and compliance. It ships 48 skills, each a Markdown SKILL.md with YAML frontmatter plus eval fixtures and Python calculators, all under the MIT license. The author positions it for accountants in oil and gas, banking, insurance, and corporate finance.

The set spans the full accounting workflow: reconciliation, financial analysis, forensic accounting, audit checklists, budget forecasts, risk assessment, ARO computation, and anomaly detection. A companion standards library covers IFRS, US GAAP, IPSAS, and national frameworks, so an agent can cite specific standards when a task names one.

## Installation

```bash
# Install all skills
npx skills add GAJETOso/financeskills

# Install only the skills you need
npx skills add GAJETOso/financeskills --skill financial-analysis audit-checklist

# List available skills
npx skills add GAJETOso/financeskills --list
```

Claude Code can also add the repo as a plugin marketplace and install the `finance-skills` plugin:

```bash
/plugin marketplace add GAJETOso/financeskills
/plugin install finance-skills
```

The CLI installs to `.agents/skills/` and symlinks into `.claude/skills/` for Claude Code.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| automated-reconciliation | 97 | Match bank statements against the general ledger at scale with fuzzy matching and AI. |
| financial-analysis | 91 | Deep dive into company performance with ratio, trend, and cash-flow analysis. |
| forensic-accounting | 88 | Investigate discrepancies, fraud, and hidden assets using Benford's Law and the fraud triangle. |
| audit-checklist | 86 | Generate audit checklists, working papers, and control tests for audit readiness. |
| budget-forecast | 85 | Build budgets, forecasts, and variance analysis with rolling forecasts and scenarios. |
| risk-assessment | 82 | Identify, quantify, and mitigate financial risk with VaR, stress testing, and hedging. |
| investment-analysis | 80 | Evaluate investments with NPV, IRR, payback, and sensitivity analysis. |
| statement-preparation | 79 | Generate balance sheet, income statement, and cash flow from a trial balance. |
| product-profitability | 79 | Break down revenue and cost by product or segment for unit economics and margins. |
| credit-analysis | 78 | Assess borrower creditworthiness, debt capacity, and covenant compliance. |
| corporate-consolidation | 78 | Consolidate multiple entities with intercompany eliminations and minority interest. |
| inventory-costing | 77 | Value inventory with FIFO, weighted average, or standard cost and handle write-downs. |
| wacc-computation | 76 | Calculate WACC via CAPM, cost of debt, and beta unlevering for valuation. |
| treasury-management | 76 | Manage corporate liquidity, FX and interest-rate risk, and cash positioning. |
| revenue-recognition | 76 | Apply IFRS 15 / ASC 606 rules to contracts and performance obligations. |
| intercompany-accounting | 76 | Manage intercompany balances, eliminations, and transfer pricing entries. |

The remaining 32 indexed listings range from 61 to 75 installs.

## Why This Matters for Hermes Agents

A Hermes agent that installs this collection gains a structured layer for real accounting work rather than ad-hoc number crunching. Each skill is a plain SKILL.md with frontmatter and eval fixtures, so the agent can read the contract and expected outputs before acting. Many skills ship a `scripts/calculate.py` with self-tested functions, which means the agent can compute reconciliation matches, WACC, ECL, or ARO values in code instead of estimating by hand. The standards library gives the agent citable reference material when a task touches a specific IFRS, US GAAP, or IPSAS standard. Install is a single `npx skills add` command, so activation is cheap and the agent can confirm a skill landed by listing its SKILL.md. Because skills cross-reference each other, asking for a consolidated statement can pull in intercompany and consolidation knowledge automatically.

## Usage

| You say | What happens |
|---|---|
| "Reconcile this bank statement against the general ledger" | automated-reconciliation fuzzy-matches the two sources and flags breaks. |
| "Analyze these financial statements and calculate key ratios" | financial-analysis runs ratio, trend, and cash-flow analysis. |
| "Check this company for signs of fraud" | forensic-accounting applies Benford's Law and the fraud triangle to suspicious transactions. |
| "Build a 5-year budget with scenarios" | budget-forecast produces rolling forecasts and scenario analysis. |
| "Calculate the WACC for this company" | wacc-computation computes cost of equity, cost of debt, and beta. |
| "Apply IFRS 15 to this SaaS contract" | revenue-recognition applies performance-obligation and deferred-revenue rules. |
| "Prepare consolidated statements for the group" | corporate-consolidation applies intercompany eliminations and minority interest. |

## Verification

```bash
# Confirm a skill landed
ls .agents/skills/financial-analysis/SKILL.md

# Fetch the raw SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/GAJETOso/financeskills/main/skills/automated-reconciliation/SKILL.md | head -n 5

# Confirm the README at the pinned branch
curl -s https://raw.githubusercontent.com/GAJETOso/financeskills/main/README.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| automated-reconciliation | Pass | Pass | Pass |
| financial-analysis | Pass | Pass | Pass |
| forensic-accounting | Pass | Pass | Pass |
| audit-checklist | Pass | Pass | Pass |
| budget-forecast | Pass | Pass | Pass |
| risk-assessment | Pass | Pass | Pass |
| investment-analysis | Pass | Pass | Pass |
| statement-preparation | Pass | Pass | Pass |
| product-profitability | Pass | Pass | Pass |
| credit-analysis | Pass | Pass | Pass |
| corporate-consolidation | Pass | Pass | Pass |
| inventory-costing | Pass | Pass | Pass |
| wacc-computation | Pass | Pass | Pass |
| treasury-management | Pass | Pass | Pass |
| revenue-recognition | Pass | Pass | Pass |
| intercompany-accounting | Pass | Pass | Pass |
| working-capital-analysis | Pass | Pass | Pass |
| variance-analysis | Pass | Pass | Pass |
| cvp-breakeven | Pass | Pass | Pass |
| ai-anomaly-detection | Pass | Pass | Pass |

Of the 60 sampled cells, 60 are Pass, 0 are Warn, and 0 are Fail, so no sampled skill carries a Fail.

## Limitations

- Snapshot data, verified 2026-12-05: 3,521 combined installs across 48 indexed listings; 52 GitHub stars; MIT license; last pushed 2026-12-01. Counts drift over time.
- Security verdicts cover a 20-of-48 sample; the other 28 skills are not yet scanned, so re-check the security pages on skills.sh before production use.
- The table above lists 16 of 48 skills; the remaining 32 indexed listings range from 61 to 75 installs.
- Many skills are niche (deferred tax, ECL, ARO, lease accounting) and most ship Python calculators, so some are code-heavy for a pure read-and-answer agent.
- The collection is broad, not opinionated: with 48 overlapping skills, the agent should pick the right one rather than apply several at once.

## Related

- [Finance Skills - Financial Analysis for Hermes Agents](/hermes/skills/catalog/finance-skills-setup) - a broader finance analysis skill set.
- [Finance Skills - Financial Services Suite Setup](/hermes/skills/catalog/joellewis-finance-skills-setup) - another finance publisher for comparison.
- [PluggyAI Agent Skills - Open Finance Setup](/hermes/skills/catalog/pluggyai-agent-skills-setup) - open-finance data skills.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install the whole set with `npx skills add GAJETOso/financeskills`, then confirm with `ls .agents/skills/financial-analysis/SKILL.md`.
- Prefer the skills that ship `scripts/calculate.py` (reconciliation, WACC, ECL, ARO) so the agent computes instead of estimates.
- Point the agent at the standards library when a task cites a specific IFRS, US GAAP, or IPSAS standard.
- Use the 20 scanned skills first; re-check skills.sh verdicts before enabling any of the other 28.
- Narrow the install with `--skill` flags to pull only the skills your workflow actually uses.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
