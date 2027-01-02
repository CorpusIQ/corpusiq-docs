---
title: "24 Finance Skills for Claude - Setup Guide"
description: "natan-mohart/24-finance-skills-for-claude: 0.8K combined installs across 24 listings; corporate finance and FP&A skills with Python calculators."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/natan-mohart-24-finance-skills-for-claude-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "finance", "fp&a", "financial modeling"]
---

# 24 Finance Skills for Claude - Setup Guide

**Source:** [natan-mohart/24-finance-skills-for-claude](https://www.skills.sh/natan-mohart/24-finance-skills-for-claude) via skills.sh - 0.8K combined installs across 24 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 31 stars, MIT license, `main` branch, last pushed 2026-09-02, one skill per `skills/<name>/SKILL.md` with a bundled `scripts/` calculator, 49 files.
**Category:** Corporate finance and FP&A (planning, budgeting, close, performance, cash, balance sheet, financial modeling)
**Quality Tier:** 🟢 Green. 20 of 24 sampled skills, 3 scanners each: 60 Pass, 0 Warn, 0 Fail.

natan-mohart/24-finance-skills-for-claude is a corporate finance and FP&A operating system for Claude, built by Natan Mohart. The 24 skills cover planning, budgeting, close, performance, cash, balance sheet and financial modeling, and 21 of them ship a tested Python calculator that computes a real answer instead of describing a method.

Every SKILL.md follows the same shape: when to use, what it does, method, inputs, output format, example and common pitfalls, grounded in driver-based budgeting, direct-method cash forecasting, DSCR, DSO/DPO/DIO, price/volume/mix bridges and mix/rate margin decomposition.

## Installation

For Claude.ai and Claude Desktop, open Settings, then Skills, then Add, then Upload, and select a skill's SKILL.md. For Claude Code:

```bash
npx skills add Natan-Mohart/24-finance-skills-for-claude
```

Or clone and copy the skills into the Claude skills directory:

```bash
git clone https://github.com/Natan-Mohart/24-finance-skills-for-claude.git
cp -r 24-finance-skills-for-claude/skills/* ~/.claude/skills/
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| three-statement-model | 37 | Build an integrated P&L, balance sheet and cash flow statement from drivers, with a calculator that runs balance and cash-tie checks every year. |
| scenario-planning-engine | 37 | Compute probability-weighted base, upside and downside cases and flag when the downside breaches a stated cash floor or covenant. |
| driver-based-budget-builder | 37 | Build a phased monthly budget from real volume, price and department cost drivers instead of a flat last-year-plus-X percent shortcut. |
| rolling-forecast-builder | 37 | Blend actuals with a forward forecast, bridge against plan, and flag unexplained acceleration in the remaining months. |
| thirteen-week-cash-forecast | 37 | Project weekly cash from actual inflows and outflows and flag the exact week a minimum balance is breached. |
| margin-decomposition | 36 | Split a blended margin change into mix effect and rate effect and rank segment profitability for the right root cause. |
| liquidity-stress-test | 36 | Apply a revenue-drop shock, find the trough month, and rank mitigations by how much cash each restores. |
| kpi-tree-dashboard | 36 | Score metrics red, amber and green and flag when a leading indicator is red while the lagging outcome still shows green. |
| working-capital-optimizer | 36 | Compute the cash conversion cycle from DSO, DIO and DPO and rank cash-release levers by dollar impact. |
| variance-bridge-analyzer | 36 | Decompose budget-to-actual revenue variance into price and volume effects that reconcile exactly to the total. |
| debt-schedule-model | 35 | Build a per-tranche amortization schedule and flag the year debt service coverage breaches a covenant threshold. |
| capex-roi-evaluator | 35 | Compute NPV, IRR, payback and ROIC for a capital project and check IRR against the real hurdle rate, not just WACC. |
| ar-ap-aging-analyzer | 35 | Bucket receivables and payables by age, compute DSO and DPO, and rank the overdue accounts worth chasing first. |
| annual-operating-plan | 34 | Reconcile a top-down leadership target against the bottom-up build line by line and flag every gap over 10 percent. |
| board-reporting-pack-builder | 34 | Assemble a board pack around decisions, leading with KPIs and variance against plan before the detailed financials. |
| recurring-report-builder | 33 | Build a reusable report template that separates fixed structure from the numbers that refresh each period. |
| zero-based-budget-planner | 33 | Rank spend packages by value per dollar and show exactly what a stated budget funds instead of a flat percentage cut. |

The remaining 7 indexed listings range from 32 to 32 installs.

## Why This Matters for Hermes Agents

FP&A errors compound quietly: a three-statement model that never balances, a variance explained as one unexplained number, or a cash forecast too coarse to catch a single tight week. The bundled calculators are the differentiator here, because they turn a described method into a verified number a Hermes agent can actually hand to a finance team.

The skills also encode judgment rules that generic prompting misses, such as prioritizing interest coverage over a low cash ratio, or flagging a red leading indicator before the lagging metric moves. That is the kind of domain nuance builders want baked into a skill rather than rediscovered per task.

## Usage

| You say | What happens |
|---|---|
| "Build a three-statement model for this business" | Loads three-statement-model and runs integrity checks every year so the balance sheet balances. |
| "Why did our gross margin move last quarter" | Loads margin-decomposition and splits the change into mix and rate effects. |
| "Explain the revenue miss against budget" | Loads variance-bridge-analyzer and breaks it into price and volume effects that reconcile. |
| "Do I have a cash problem in the next 13 weeks" | Loads thirteen-week-cash-forecast and flags the exact week the balance breaches. |
| "Rank our spend packages for the budget cut" | Loads zero-based-budget-planner and shows which packages the cut funds versus cuts. |
| "Build my board deck" | Loads board-reporting-pack-builder and leads with KPIs and variance before detail. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/natan-mohart/24-finance-skills-for-claude/main/skills/three-statement-model/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md for the when-to-use trigger.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| three-statement-model | Pass | Pass | Pass |
| scenario-planning-engine | Pass | Pass | Pass |
| driver-based-budget-builder | Pass | Pass | Pass |
| rolling-forecast-builder | Pass | Pass | Pass |
| thirteen-week-cash-forecast | Pass | Pass | Pass |
| margin-decomposition | Pass | Pass | Pass |
| liquidity-stress-test | Pass | Pass | Pass |
| kpi-tree-dashboard | Pass | Pass | Pass |
| working-capital-optimizer | Pass | Pass | Pass |
| variance-bridge-analyzer | Pass | Pass | Pass |
| debt-schedule-model | Pass | Pass | Pass |
| capex-roi-evaluator | Pass | Pass | Pass |
| ar-ap-aging-analyzer | Pass | Pass | Pass |
| annual-operating-plan | Pass | Pass | Pass |
| board-reporting-pack-builder | Pass | Pass | Pass |
| recurring-report-builder | Pass | Pass | Pass |
| zero-based-budget-planner | Pass | Pass | Pass |
| peer-benchmarking | Pass | Pass | Pass |
| fx-exposure-advisor | Pass | Pass | Pass |
| balance-sheet-health-check | Pass | Pass | Pass |

Twenty of the 24 listings were sampled, all Pass across the three scanners. The four unreviewed listings (cash-runway-burn-analyzer, covenant-headroom-monitor, credit-risk-scoring and month-end-close-accelerator) should be checked on skills.sh before use.

## Limitations

- Snapshot data, verified 2027-01-01: 828 combined installs across 24 indexed listings; 31 GitHub stars; MIT; last pushed 2026-09-02. Counts drift over time.
- Only 20 of the 24 listings carry a sampled security verdict above; four are unreviewed.
- Twenty-one skills ship a Python calculator, so they need a Python runtime; three skills are prose-only.
- The skills are finance-domain specific and assume the user has financial statements or plan inputs to feed the calculators.

## Related

- [Finance Skills - Financial Analysis for Hermes Agents](/hermes/skills/catalog/finance-skills-setup)
- [Finance Skills - Financial Services Suite Setup](/hermes/skills/catalog/joellewis-finance-skills-setup)
- [Charlie CFO Skill - Bootstrapped Finance Skill Setup](/hermes/skills/catalog/everyinc-charlie-cfo-skill-setup)
- [Awesome Finance Skills - Market Analysis Pack](/hermes/skills/catalog/awesome-finance-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills your finance work needs; 24 skills is a long list and some agents shorten long lists.
- Prefer the calculator-backed skills for any number that will go to a lender, board or investor.
- Feed real inputs to the calculators; the output is only as good as the drivers you provide.
- Read the common-pitfalls section of a SKILL.md before using it, since each encodes a specific mistake to avoid.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
