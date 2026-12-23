---
title: "ML4T Skills - Leakage-Safe Quant ML Workflow Setup"
description: "ml4t/skills: 4.7K combined installs across 61 listings; leakage-safe quant ML, backtesting, validation and autonomous research skills for trading."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ml4t-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "quantitative finance", "machine learning", "backtesting"]
---

# ML4T Skills - Setup Guide

**Source:** [ml4t/skills](https://www.skills.sh/ml4t/skills) via skills.sh - 4.7K combined installs across 61 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 75 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-16, category-grouped `<category>/<skill>/SKILL.md` layout (61 skills across 10 categories) with 85 files.
**Category:** Quantitative finance / machine learning for trading
**Quality Tier:** 🟢 Green. 20 of 61 sampled skills, 3 scanners each: 60 Pass, 0 Warn, 0 Fail.

ML4T Agent Skills is a collection of 61 standalone skills that teach coding assistants the Machine Learning for Trading workflow from Stefan Jansen's book "Machine Learning for Algorithmic Trading, 3rd Edition". Each skill is a plain `SKILL.md` file with YAML frontmatter and concise procedural guidance, organized into category directories (concepts, data, features, validation, backtest, portfolio, advanced-ai, production, infrastructure, workflows). The install script flattens those categories into `ml4t-<skill-name>` entries so agents discover them one directory level deep.

The suite encodes the reviewer-grade checks that should run before a strategy result is trusted: leakage and lookahead prevention, overfit-resistant backtesting, realistic cost models, and safe autonomous research workflows. Every skill follows a concept-first pattern (Problem, WRONG code, CORRECT code, guardrails, production handoff, checklist), and nothing in the repository executes on its own, every file is Markdown with no scripts, hooks, MCP servers, or network calls.

## Installation

The canonical distribution is the Git repository. There is no npm or Python package, because the runtime artifact is the Markdown file itself.

```bash
git clone https://github.com/ml4t/skills.git ~/.ml4t-skills
cd ~/.ml4t-skills

./scripts/install.sh                    # ~/.claude/skills, the default
./scripts/install.sh .agents/skills     # Codex, project-local
./scripts/install.sh ~/.claude/skills --copy   # copies instead of symlinking

./scripts/install.sh --prune            # also drop skills this repo no longer ships
./scripts/install.sh --uninstall        # remove every skill it installed
```

The script symlinks each skill in as `ml4t-<skill-name>`, so `git pull` updates every installed skill at once, and the prefix keeps them from colliding with skills you already have. It is idempotent and only removes what it created. Pass `--copy` when the install must not depend on the checkout. The README carries no `npx skills add` line; if you prefer the skills CLI, the skills.sh listing command is `npx skills add ml4t/skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ml4t-backtest-overfitting | 151 | Prevent selecting a backtest result without multiple-testing correction. |
| ml4t-lookahead-bias | 121 | Prevent using future information in features, labels, or evaluation. |
| ml4t-deflated-sharpe | 116 | Adjust Sharpe ratios for multiple-testing bias. |
| ml4t-walk-forward-cv | 112 | Evaluate time-series models with rolling or expanding windows. |
| ml4t-data-leakage | 100 | Prevent train-test contamination via preprocessing, features, or labels. |
| ml4t-cost-model | 99 | Model commissions, slippage, and market impact. |
| ml4t-sensitivity-analysis | 97 | Test parameter robustness and overfitting cliffs. |
| ml4t-purging-embargo | 97 | Remove overlapping labels and add embargo buffers. |
| ml4t-cpcv | 97 | Run Combinatorial Purged Cross-Validation. |
| ml4t-transaction-costs | 95 | Prevent backtesting signals that cannot survive spread, slippage, and impact. |
| ml4t-point-in-time | 94 | Prevent using revised data that was not known at decision time. |
| ml4t-triple-barrier | 83 | Label trades with volatility-adaptive profit, stop, and time barriers. |
| ml4t-regime-awareness | 82 | Treat regimes as conditioning variables, not timing signals. |
| ml4t-kill-switch | 81 | Add automated drawdown and loss-limit controls. |
| ml4t-validate-data | 80 | Check gaps, stale prices, outliers, and OHLCV integrity. |
| ml4t-survivorship-bias | 80 | Prevent excluding failed or delisted assets from historical analysis. |
| ml4t-meta-labels | 80 | Use a secondary model to filter or size primary trading signals. |

The remaining 44 indexed listings range from 62 to 78 installs.

## Why This Matters for Hermes Agents

Financial machine learning has failure modes that are cheap to miss and expensive to discover late. A model that looks profitable in backtest can leak future information into training, overfit a single historical result, or ignore the transaction costs that erase the edge in live trading. These skills package exactly those checks as reusable instructions, so an agent building or reviewing a trading workflow does not relearn the discipline from scratch on each task.

The organization maps cleanly onto how an agent works. Concept skills explain a failure mode, data and feature skills build leakage-safe inputs, validation and backtest skills stress-test results, and portfolio and production skills carry a validated idea toward deployment. Because every skill is a standalone Markdown directory, a Hermes agent can load only the subset a given task needs.

The suite is also explicit about what it is not: it teaches method with standard Python tools and, where a stable library exists, hands off to the production-grade `ml4t-*` packages. That separation keeps research guidance separate from runtime infrastructure, which matters for an agent that must audit its own work before trusting a result.

## Usage

| You say | What happens |
|---|---|
| "Review my backtest for leakage before I trust it" | Loads the data-leakage and lookahead-bias skills and reports contamination paths in features, labels, and evaluation. |
| "Is this Sharpe ratio real or overfit?" | Applies the deflated-sharpe and backtest-overfitting skills to correct for multiple testing. |
| "Set up walk-forward validation for this strategy" | Runs the walk-forward-cv and purging-embargo patterns with rolling windows and embargo buffers. |
| "Model realistic trading costs for my signal" | Uses the cost-model and transaction-costs skills to estimate commissions, slippage, and market impact. |
| "What do I need before this goes live?" | Walks the production-readiness and kill-switch skills for data, model, risk, monitoring, and governance checks. |
| "Explain why my factor is losing edge" | Uses the information-coefficient and evaluate-factor skills to measure IC, turnover, and decay. |
| "Build a point-in-time dataset for this universe" | Uses the point-in-time and define-universe skills to construct tradeable, survivorship-free universes. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ml4t/skills/main/concepts/backtest-overfitting/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/ml4t/skills/main/backtest/cost-model/SKILL.md | head -12
```

After installing, check that the flattened `ml4t-<skill-name>` directories exist under your agent's skills directory, then read the frontmatter `description` to confirm the trigger scenario before relying on a skill.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ml4t-backtest-overfitting | Pass | Pass | Pass |
| ml4t-lookahead-bias | Pass | Pass | Pass |
| ml4t-deflated-sharpe | Pass | Pass | Pass |
| ml4t-walk-forward-cv | Pass | Pass | Pass |
| ml4t-data-leakage | Pass | Pass | Pass |
| ml4t-cost-model | Pass | Pass | Pass |
| ml4t-sensitivity-analysis | Pass | Pass | Pass |
| ml4t-purging-embargo | Pass | Pass | Pass |
| ml4t-cpcv | Pass | Pass | Pass |
| ml4t-transaction-costs | Pass | Pass | Pass |
| ml4t-point-in-time | Pass | Pass | Pass |
| ml4t-triple-barrier | Pass | Pass | Pass |
| ml4t-regime-awareness | Pass | Pass | Pass |
| ml4t-kill-switch | Pass | Pass | Pass |
| ml4t-validate-data | Pass | Pass | Pass |
| ml4t-survivorship-bias | Pass | Pass | Pass |
| ml4t-meta-labels | Pass | Pass | Pass |
| ml4t-risk-metrics | Pass | Pass | Pass |
| ml4t-run-backtest | Pass | Pass | Pass |
| ml4t-position-sizing | Pass | Pass | Pass |

All 20 sampled skills pass all three scanners, with zero Warn and zero Fail verdicts. The remaining 41 indexed listings were not part of the sample, so verify them individually before production use. Because every skill is pure Markdown with no executable code, the main review surface is the guidance itself rather than any bundled script.

## Limitations

- Snapshot data, verified 2026-12-22: 4,701 combined installs across 61 indexed listings; 75 GitHub stars; Apache-2.0 license; last pushed 2026-12-16. Counts drift over time.
- The install index lists skills under flat `ml4t-<skill-name>` names, but the repository stores them in category directories three levels deep; only `scripts/install.sh` flattens them for agent discovery.
- Cloning the repository directly into a skills directory does not work, because the `SKILL.md` files end up too deep for agents to find them.
- Skills reference optional `ml4t-*` production libraries that are not part of this repository; install them separately if you need the production handoff snippets.
- The skills are teaching guidance, not executable tooling; no skill here performs trading, data access, or network calls on its own.

## Related

- [AGI Pro Trading Skills - 68 Quant and DeFi Skills](/hermes/skills/catalog/agiprolabs-trading-skills-setup)
- [Ane Work Package - Research and Ops Skills Setup](/hermes/skills/catalog/gasserane-personal-skills-setup)
- [VectorBT Backtesting Skills - Quant Workflow Setup](/hermes/skills/catalog/vectorbt-backtesting-skills-setup)
- [Ads Skills - Meta, Google and Multi-Platform Ad Ops Setup](/hermes/skills/catalog/adkit-ads-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills your current stage needs; `install.sh` symlinks all 61, but most are stage-specific.
- Read each skill's WRONG/CORRECT pair before trusting its pattern, that contrast is where the lesson lives.
- Use `--prune` after a `git pull` to drop skills that were renamed or removed upstream.
- When a skill has a Production Implementation section, hand off to the linked `ml4t-*` library instead of re-implementing the pattern.
- Keep contributed skills under 120 lines and concept-first; CI enforces both.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
