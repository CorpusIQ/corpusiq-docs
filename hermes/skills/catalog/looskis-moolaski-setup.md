---
title: "Moolaski - Financial Analyst Skill Setup"
description: "looskis/moolaski: 1.5K combined installs across 2 listings; one skill that answers money questions with a live, checked Excel model (DCF, LBO, comps)."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/looskis-moolaski-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "financial analysis", "excel modeling", "valuation"]
---

# Moolaski - Setup Guide

**Source:** [looskis/moolaski](https://www.skills.sh/looskis/moolaski) via skills.sh - 1.5K combined installs across 2 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 1 star, MIT, `main` branch, last pushed 2026-09-25, `skills/<name>/SKILL.md` layout with a `references/` tree and a workbook-check script, 51 files.
**Category:** Financial analysis / Excel modeling (DCF, LBO, comps, three-statement, real estate)
**Quality Tier:** 🟢 Green. 2 of 2 sampled skills, 3 scanners each: 6 Pass, 0 Warn, 0 Fail.

Moolaski is a financial analyst for your AI agent: one skill that answers money questions with a live, checked Excel model. It pins down the question, gathers or asks for the inputs, builds a live-formula workbook with a checks sheet, proves it ties, and leads with the answer and what would change it.

Coverage spans DCF, comps, LBOs, merger models, three-statement forecasts, operating budgets and budget-vs-actual, 13-week cash flows, capital budgeting, startup cap tables, project finance, real-estate acquisitions and development, rentals, flips, GP/LP waterfalls and audits of models someone else built.

## Installation

```bash
npx skills add looskis/moolaski
```

That installs `moolaski-financial-analyst`. It works with Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot and the other agents the skills CLI supports.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| moolaski-financial-analyst | 1,513 | Answer money questions with a working Excel model: DCF, comps, LBOs, merger models, three-statement forecasts, 13-week cash flows, project finance and real estate. |
| fm-model-conventions | 3 | Indexed listing with no counterpart SKILL.md in the current tree (raw fetch returns 404); the analyst skill ships a references/core/conventions.md for model conventions. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

The distinctive part of Moolaski is the checks sheet: every model it builds proves the balance sheet balances, sources equal uses, and loans pay off, and the analyst refuses to hand over a workbook whose checks fail. For an agent, that turns a qualitative answer into a verifiable artifact, and it recalculates and audits the workbook itself even with no spreadsheet app installed.

The workbook is also handed over for humans: inputs in blue, formulas in black, one formula per row, no numbers buried inside formulas. A Hermes agent that produces that output can answer follow-up questions as recalculation rather than rebuilding the model from scratch.

## Usage

| You say | What happens |
|---|---|
| "What is Costco worth? Is the stock cheap?" | Builds a DCF and comps model, ties it, and leads with the answer and the inputs that move it. |
| "Should I buy this rental for $320k?" | Builds a rent-roll and returns model, then states the cash-flow break-even and IRR. |
| "Build a three-statement model from last year's numbers" | Forecasts the statements with working capital on days and a revolver that funds shortfalls. |
| "Review this sponsor's model" | Audits hardcodes, broken rows and hidden circularity and returns graded findings. |
| "When will we run out of cash?" | Produces a 13-week cash flow with a borrowing base and rolling variance. |
| "Model this project finance deal" | Sizes and sculpts debt to a target DSCR with CFADS and reserve accounts. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/looskis/moolaski/main/skills/moolaski-financial-analyst/SKILL.md | head -12
```

After installing, read the `SKILL.md` frontmatter `description` to confirm the trigger scenarios, and note that `skills/fm-model-conventions/` has no directory in the current tree.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| moolaski-financial-analyst | Pass | Pass | Pass |
| fm-model-conventions | Pass | Pass | Pass |

The sample covers 2 of 2 indexed listings, both clean across all three scanners. The skill builds Excel workbooks and recalculates them locally, with no network or third-party dependency beyond the spreadsheet libraries it bundles.

## Limitations

- Snapshot data, verified 2026-12-22: 1,516 combined installs across 2 indexed listings; 1 GitHub star; MIT; last pushed 2026-09-25. Counts drift over time.
- The `fm-model-conventions` listing (3 installs) has no counterpart directory or SKILL.md in the current tree; treat it as index-only until the author publishes a separate skill.
- The repository is young (1 star) and the skill has not been updated since 2026-09-25, so budget for review before relying on its output in production.
- The README is explicit that Moolaski is not investment advice: check the assumptions it lists before acting on a number.

## Related

- [Claude for Financial Services CN - A-Share Analyst Suite](/hermes/skills/catalog/claude-for-financial-services-cn-setup)
- [Valyu Search Skills - Web Search and Research APIs](/hermes/skills/catalog/valyuai-skills-setup)
- [AnySearch - Real-Time Search Engine Skill](/hermes/skills/catalog/anysearch-skill-setup)
- [Beagle Skills - Agent Skill Marketplace Setup](/hermes/skills/catalog/beagle-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Trust the checks sheet: if the model's checks fail, the analyst refuses to hand it over, so a failed check is a signal to review inputs, not to disable the check.
- Change an input and everything downstream recalculates; treat follow-up questions as recalculations, not rebuilds.
- Ask for the break-even and the top two or three inputs that move the answer before trusting the headline number.
- For a model someone else built, route it through the review path rather than the build path.
- Keep the workbook for the human reviewer: blue inputs and black formulas make the model auditable by anyone.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
