---
title: "SentiSense Skills - Financial Analysis for Agents Setup"
description: "sentisenseapp/skills: 0.8K combined installs across 21 listings; financial-analysis skills for sentiment, smart money, and SEC filings."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sentisenseapp-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "finance", "market data", "sentiment analysis"]
---

# SentiSense Skills - Setup Guide

**Source:** [sentisenseapp/skills](https://www.skills.sh/sentisenseapp/skills) via skills.sh - 0.8K combined installs across 21 indexed listings; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 2 stars, MIT license, `main` branch, last pushed 2026-12-24, one skill per folder under `skills/<name>/SKILL.md` with script and reference assets, 62 files.
**Category:** Financial market analysis (sentiment, smart-money positioning, SEC filings, options data, portfolio tools)
**Quality Tier:** 🟠 Orange. 20 of 21 sampled skills, 3 scanners each: 45 Pass, 2 Warn, 13 Fail.

SentiSense ships a financial-analysis skill collection for AI agents: sentiment and smart-money positioning, insider and institutional SEC filings, congressional trades, options data, earnings analysis, and an adversarial investment committee that reconciles a reasoned verdict. All 21 skills run on a single free API key and are read-only by design.

Each skill maps what a user types to an exact call sequence and a fixed output template, so the same question returns the same-shaped report every run with the source and as-of time on each number. About a thousand of the most-watched US stocks are covered, at 30 requests per minute on the free key.

## Installation

Install every skill with the skills CLI, or one skill by name:

```bash
npx skills add SentiSenseApp/skills
npx skills add SentiSenseApp/skills -s stock-terminal
```

As a Claude Code plugin: `claude plugin marketplace add SentiSenseApp/skills`, then `claude plugin install sentisense@sentisense`. Every skill runs on a free SentiSense API key; create one at https://app.sentisense.ai/get-api-key and set it as `SENTISENSE_API_KEY`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| institutional-13f-tracker | 44 | Quarterly 13F holdings by ticker or by manager: top holders, quarter-over-quarter buying and selling, and activist positions. |
| politicians-stock-tracker | 43 | Congressional STOCK Act trades from House Clerk and Senate eFD filings, by member or by ticker. |
| stocks-analysis | 42 | An adversarial investment committee: investor personas research a thesis, attack each other's cases, and reconcile into a verdict with recorded dissents. |
| stock-terminal | 41 | Turns chat into a financial terminal: typed commands return composite reports across price, sentiment, insider and institutional flows, analyst ratings, and news. |
| sentisense | 41 | The full read-only market-data reference: prices, sentiment, the SentiSense Score and daily A to F Rating, filings, options positioning, and analyst ratings. |
| unusual-options-activity | 40 | End-of-day IV rank, options sentiment, put/call percentile, 25-delta skew, open-interest walls, and max pain, each ranked against the ticker's own history. |
| stock-sentiment | 40 | Sentiment and smart-money positioning for US stocks. |
| 0-sentisense-onboarding | 40 | Read first: API key setup, which skill owns each task, and the patterns to adapt. |
| stock-market-dashboard | 39 | A morning market briefing as one self-contained HTML file: fear-to-greed mood gauge, sentiment breadth, sector heat, and the day's leaders. |
| stock-screener | 38 | Filter US stocks and ETFs on the SentiSense Score and Rating, sentiment, analyst ratings, technicals, momentum, price and market cap, or run 30 curated screens. |
| stock-earnings-analysis | 37 | Earnings the way a quarter reads: what was reported, marquee KPIs with year-over-year deltas, guidance language, and how analysts and the crowd reacted. |
| last-30-days-in-markets | 37 | What happened over the last 30 days as one synthesized brief: the mood arc, biggest story themes by impact, and which tickers and sectors dominated. |
| position-size-calculator | 36 | Share count and dollar risk from account size, risk percentage, and the ticker's real last price. |
| options-payoff-calculator | 36 | Profit and loss at expiry for common single-leg and spread strategies, loaded with the ticker's live chain. |
| expected-move-visualizer | 36 | Implied volatility turned into a 30, 60 and 90 day expected-move cone around the current price, skewed by put and call demand. |
| sentisense-cli | 35 | The official CLI: US stock quotes, sentiment, market mood, and market data in one npx sentisense command. |
| insider-trading-tracker | 35 | SEC Form 4 insider buying and selling by ticker and market-wide, cluster-buy signals, and 10b5-1 plan detection. |

The remaining 4 indexed listings range from 22 to 28 installs.

## Why This Matters for Hermes Agents

Free market data gives an agent prices and a few fundamentals, but the questions people actually ask need more: which firm said what and when, who is buying and selling, and where options positioning is stretched. SentiSense bundles that intelligence into task-scoped skills on one free, read-only key, so a Hermes agent can answer a research question with a sourced, repeatable report instead of a hand-waved summary.

The adversarial committee skill (stocks-analysis) is the standout: investor personas attack each other's theses against a shared evidence ledger and reconcile into a verdict with recorded dissents, which turns a single-stock question into a balanced case rather than a confirmation echo.

Because every skill maps the user's words to a fixed call sequence and output template, the same question returns the same shape every run, with the source and as-of time attached to each number. That consistency is what lets a builder trust an agent's market answers in production.

## Usage

| You say | What happens |
|---|---|
| "Who owns this stock?" | Loads institutional-13f-tracker and returns top holders with quarter-over-quarter changes. |
| "What did insiders buy last week?" | Loads insider-trading-tracker and returns Form 4 trades with cluster-buy signals. |
| "What's hot in the market today?" | Loads stock-market-dashboard and builds a morning briefing as one HTML file. |
| "Find oversold stocks with bullish sentiment" | Loads stock-screener and runs a natural-language screen over sentiment and the SentiSense Score. |
| "Analyze AAPL's last quarter" | Loads stock-earnings-analysis and returns reported KPIs, guidance language, and the market reaction. |
| "Build me a bull and bear case for NVDA" | Loads stocks-analysis and runs the adversarial committee to a reasoned verdict. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/SentiSenseApp/skills/main/skills/stock-terminal/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/SentiSenseApp/skills/main/skills/sentisense/SKILL.md | head -8
```

After installing, confirm `SENTISENSE_API_KEY` is set and read the onboarding skill's SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| institutional-13f-tracker | Pass | Pass | Fail |
| politicians-stock-tracker | Pass | Pass | Fail |
| stocks-analysis | Pass | Pass | Fail |
| stock-terminal | Pass | Pass | Fail |
| sentisense | Pass | Pass | Fail |
| unusual-options-activity | Pass | Pass | Fail |
| stock-sentiment | Pass | Pass | Warn |
| 0-sentisense-onboarding | Pass | Pass | Fail |
| stock-market-dashboard | Pass | Pass | Fail |
| stock-screener | Pass | Pass | Pass |
| stock-earnings-analysis | Pass | Pass | Fail |
| last-30-days-in-markets | Pass | Pass | Fail |
| position-size-calculator | Pass | Pass | Pass |
| options-payoff-calculator | Pass | Pass | Pass |
| expected-move-visualizer | Pass | Pass | Pass |
| sentisense-cli | Pass | Pass | Fail |
| insider-trading-tracker | Pass | Pass | Fail |
| market-heatmap | Pass | Pass | Pass |
| analyst-ratings-tracker | Pass | Pass | Warn |
| stock-ontology | Pass | Pass | Fail |

The sample covers 20 of 21 indexed listings, with 45 Pass, 2 Warn and 13 Fail across the three scanners. Thirteen Snyk cells fail (the trackers, terminals and dashboard skills), and two Snyk cells warn (stock-sentiment and analyst-ratings-tracker); company-kpi-tracker was not sampled, so check its skills.sh page before relying on it.

## Limitations

- Snapshot data, verified 2026-12-27: 756 combined installs across 21 indexed listings; 2 GitHub stars; MIT; last pushed 2026-12-24. Counts drift over time.
- Thirteen of the 20 sampled verdicts fail the Snyk scanner; review the flagged skills before production use.
- Data is read-only by design and covers about a thousand of the most-watched US stocks at 30 requests per minute on the free key.
- Two GitHub stars at snapshot time: the project is young and lightly adopted.

## Related

- [Awesome Finance Skills - Market Analysis Pack](/hermes/skills/catalog/awesome-finance-skills-setup)
- [Octagon Finance Skills - Market Data and Analyst Workflows](/hermes/skills/catalog/octagon-finance-skills-setup)
- [Stock Checker - Ticker Analysis for Agents Setup](/hermes/skills/catalog/gracefullight-stock-checker-setup)
- [China A-Share Research Skills - Agent Workflow Setup](/hermes/skills/catalog/spikehongg-china-stock-research-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with 0-sentisense-onboarding and sentisense: the first covers key setup, the second is the full data reference.
- Install one skill at a time with `-s <name>`; a short skill list routes more reliably.
- Keep the API key read-only: the collection does no trading, purchases, or account changes.
- Pair a calculator (position-size or options-payoff) with a tracker for a grounded decision.
- Every number carries a source and as-of time; cite them instead of restating.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
