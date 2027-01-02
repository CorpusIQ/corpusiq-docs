---
title: "Marian2js Trading Skills - Trading Agent Suite Setup"
description: "marian2js/trading-skills: 1.4K combined installs across 19 listings; process-first trading skills for trade prep, sizing and risk review."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/marian2js-trading-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "trading", "risk management", "investing"]
---

# Marian2js Trading Skills - Setup Guide

**Source:** [marian2js/trading-skills](https://www.skills.sh/marian2js/trading-skills) via skills.sh - 1.4K combined installs across 19 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 37 stars, MIT license, `main` branch, last pushed 2026-03-16, skills grouped by category under `skills/<category>/<skill>/SKILL.md` with references and shared docs, 100 files.
**Category:** Trading and investing process (trade prep, sizing, risk review, execution planning, post-trade learning)
**Quality Tier:** 🟡 Yellow. 19 of 19 sampled skills, 3 scanners each: 54 Pass, 3 Warn, 0 Fail.

marian2js/trading-skills is a portable, capability-first collection of SKILL.md packages for traders and investors. The point is not to generate signals; it is to give an agent structure: better trade prep, better risk process, better execution planning and better post-trade learning. The library is analysis-first, with optional live-trade integrations such as etoro kept separate so they do not change the default analytical workflows.

The suite is organized in three layers: browsing groups (market context, idea discovery, review), atomic skills such as thesis-validation and position-sizing, and workflow skills such as pre-trade-check and post-trade-debrief that chain the minimum necessary atomic skills. Every skill is built around a high-trust output contract that discloses what came from the user, what came from a provider, how fresh the information is, and what is still missing.

## Installation

The README installs capability-first, one skill at a time:

```bash
npx skills add marian2js/trading-skills@pre-trade-check
npx skills add marian2js/trading-skills@position-sizing
npx skills add marian2js/trading-skills@earnings-preview
```

Install narrower capabilities directly when you already know the job you want to improve. The repository also ships `make validate`, `make catalog` and `make doctor` for local checks.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pre-trade-check | 111 | Orchestrate a pre-trade workflow that routes a watchlist or trade idea through the minimum skills needed for a ready, not-ready or rework verdict. |
| position-sizing | 109 | Compute a conservative position size from account equity, risk budget, entry, stop and trading friction. |
| thesis-validation | 80 | Pressure-test a thesis by clarifying the core claim, evidence, invalidation, timeframe and dependency chain. |
| earnings-preview | 78 | Prepare for an earnings report by identifying the reports that matter, framing key debates and surfacing read-through risk. |
| risk-reward-sanity-check | 76 | Test whether an entry, stop and target structure is coherent, asymmetric enough and vulnerable to failure modes. |
| macro-event-analysis | 71 | Prepare for macro catalysts by identifying events that matter, mapping transmission channels and surfacing timing risk. |
| post-trade-review | 70 | Guide a post-trade review across thesis quality, setup, execution, adherence, mistakes and lessons. |
| portfolio-risk-review | 70 | Run a whole-book risk review across concentration, correlated exposure, catalyst clustering and live-position fragility. |
| position-management | 69 | Review an open position and decide hold, trim, tighten risk, close or wait against the original thesis. |
| market-regime-analysis | 69 | Analyze market context through trend, volatility, breadth and event backdrop without black-box regime claims. |
| journal-pattern-analyzer | 69 | Find repeated strengths, mistakes and environment-dependent patterns in a trade journal without hindsight theater. |
| execution-plan-check | 68 | Check whether a trade plan is executable on order type logic, liquidity, spread risk, event timing and stop realism. |
| post-trade-debrief | 65 | Reconstruct the original plan, review execution and rule adherence, and decide if the lesson is trade-specific or repeatable. |
| evidence-gap-check | 64 | Identify the most important missing facts, assumptions and questions before a trade idea is trusted or sized. |
| catalyst-map | 62 | Build a ranked map of the catalysts that could move a watchlist, theme or portfolio. |
| portfolio-concentration | 61 | Evaluate whether a portfolio is too dependent on a small number of issuers, sectors, themes or correlated exposures. |

The remaining 3 indexed listings range from 54 to 59 installs.

## Why This Matters for Hermes Agents

Generic models give confident prose; trading and investing require process, and the difference shows up in the numbers. These skills make the parts of a decision that actually matter explicit: invalidation, structure, concentration and sizing instead of a plausible-sounding recommendation.

For builders wiring agents into a trading workflow, the trust model is the valuable part. Every skill is built to disclose what is known, what is assumed and what is missing, and the integration pattern keeps execution and broker actions outside the repository, so an agent stops at a clear decision rather than reaching into a live account.

The workflow skills matter most for routing: pre-trade-check runs the minimum necessary atomic skills to return one readiness verdict, and post-trade-debrief reconstructs the original plan so the lesson is separated from the outcome. That keeps an agent from running all 19 skills when the job needs two.

## Usage

| You say | What happens |
|---|---|
| "Is this swing idea actually ready to trade" | Loads pre-trade-check and routes the idea through the minimum skills for one readiness verdict. |
| "Size my position for a $125,000 account risking 0.5%" | Loads position-sizing and computes a conservative size from equity, risk budget, entry and stop. |
| "Pressure-test my semis thesis" | Loads thesis-validation and separates evidence from assumption, naming what would invalidate it. |
| "Review my book before I add more semis" | Loads portfolio-risk-review and checks concentration, correlated exposure and live-position fragility. |
| "Hold, trim or close this open long" | Loads position-management and compares current behavior against the original thesis and catalyst calendar. |
| "Summarize macro risk for the next 48 hours" | Loads macro-event-analysis and maps the events and transmission channels that matter. |
| "What is the real lesson from this closed trade" | Loads post-trade-debrief and separates trade-specific from repeatable patterns. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/marian2js/trading-skills/main/skills/workflows/pre-trade-check/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/marian2js/trading-skills/main/skills/thesis-validation/thesis-validation/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pre-trade-check | Pass | Pass | Pass |
| position-sizing | Pass | Pass | Pass |
| thesis-validation | Pass | Pass | Pass |
| earnings-preview | Pass | Pass | Warn |
| risk-reward-sanity-check | Pass | Pass | Pass |
| macro-event-analysis | Pass | Pass | Warn |
| post-trade-review | Pass | Pass | Pass |
| portfolio-risk-review | Pass | Pass | Pass |
| position-management | Pass | Pass | Pass |
| market-regime-analysis | Pass | Pass | Pass |
| journal-pattern-analyzer | Pass | Pass | Pass |
| execution-plan-check | Pass | Pass | Pass |
| post-trade-debrief | Pass | Pass | Pass |
| evidence-gap-check | Pass | Pass | Pass |
| catalyst-map | Pass | Pass | Pass |
| portfolio-concentration | Pass | Pass | Pass |
| watchlist-review | Pass | Pass | Pass |
| earnings-trade-prep | Pass | Pass | Pass |
| etoro | Pass | Pass | Warn |

The sample covers all 19 indexed listings with 54 Pass, 3 Warn and 0 Fail across the three scanners. The three Warn cells land in earnings-preview, macro-event-analysis and etoro (Snyk). No skill carries a Fail verdict.

## Limitations

- Snapshot data, verified 2027-01-01: 1,363 combined installs across 19 indexed listings; 37 GitHub stars; MIT; last pushed 2026-03-16. Counts drift over time.
- The three lowest listings (watchlist-review 59, earnings-trade-prep 58, etoro 54) sit below the 61-install table cutoff and are summarized above.
- The README skill index lists etoro with no guide link, unlike the other skills, which each point to a docs walkthrough.
- Live-trade skills such as etoro are provider-specific and optional; the core library stays analysis-first.
- CI runs the published marian2js/skill-doctor action and fails only on analyzer errors, so run make validate locally before adapting a skill.

## Related

- [Alpaca Skills - Trading and Broker API Setup Guide](/hermes/skills/catalog/alpacahq-alpaca-skills-setup)
- [Trading 212 API Agent Skills - Broker API Setup](/hermes/skills/catalog/trading212-labs-agent-skills-setup)
- [Binance.US Skills - Crypto Trading Suite Setup](/hermes/skills/catalog/cmeiliu-binance-us-skills-setup)
- [OpenFinance Skills - Onchain Trading Agent Setup](/hermes/skills/catalog/openfinance-tech-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start from the user's actual context and run the smallest skill or workflow that fits the job, not the full 19-skill set.
- Use pre-trade-check for one readiness verdict and earnings-trade-prep around a report instead of hand-chaining the atomic skills.
- Carry forward a compact markdown trade context between skills rather than a pile of chat history.
- Use provider data only when the user's material is not enough, and disclose the source each time.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
