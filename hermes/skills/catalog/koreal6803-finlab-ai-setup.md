---
title: "FinLab AI Skills - Taiwan and US Stock Backtesting Setup"
description: "koreal6803/finlab-ai: 2.1K combined installs across 1 listing; official FinLab skill to backtest Taiwan and US stocks in Claude Code or Codex."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/koreal6803-finlab-ai-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "quant trading", "backtesting", "stock data", "taiwan stocks"]
---

# FinLab AI Skills - Setup Guide

**Source:** [koreal6803/finlab-ai](https://www.skills.sh/koreal6803/finlab-ai) via skills.sh - 2.1K combined installs across 1 indexed listing; first seen Dec 31, 2026 (morning sweep)
**GitHub:** 430 stars, no LICENSE file, `main` branch, last pushed 2026-12-31, one skill folder (`skills/finlab/SKILL.md` with backtesting, best-practices, data-reproducibility, dataframe, factor-analysis, machine-learning and US-market reference docs plus Claude, Codex and Cursor plugin manifests), 30 files.
**Category:** Quantitative trading and stock backtesting (Taiwan and US equities, ETF rotation, factor analysis, strategy research)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 1 Warn, 1 Fail.

FinLab AI is the official skill for the FinLab Python package, published by koreal6803. It gives Claude Code, Codex, Cursor and Gemini CLI agents real Taiwan and U.S. market data plus the FinLab backtest engine, so an agent can screen stocks, pull adjusted prices, monthly revenue, financial statements and institutional flows, and run strategy backtests without writing its own scraping or backtest code.

The skill is documentation with no hooks and no bundled programs: it tells the agent to install the `finlab` package with uv, sign in with `python -m finlab login`, and download market data on demand. Strategy code runs on your machine and nothing is uploaded unless you ask.

## Installation

Install the single skill with the skills CLI, or use your tool's own plugin command:

```bash
npx skills add koreal6803/finlab-ai --skill finlab -g -y
```

Already on the `finlab` package (2.3.9+)? `python -m finlab skill install` does the same without Node.js. Plugin installs: Claude Code `/plugin install finlab-plugin --marketplace koreal6803/finlab-ai`; Codex `codex plugin marketplace add koreal6803/finlab-ai` then `codex plugin add finlab-plugin@finlab-ai`; Cursor Customize > From GitHub Repository > `koreal6803/finlab-ai`. The first run asks you to sign in to FinLab once in your browser, which creates a free account with a 7-day full trial, no credit card needed.

A hosted MCP server (streamable HTTP) is also available with no install required: `claude mcp add --transport http finlab https://mcp.finlab.finance/mcp`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| finlab | 2,090 | Backtest and research stock strategies with the FinLab Python package on real Taiwan, US, KR, JP and HK market data, with screening, factor analysis and ETF rotation. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Backtesting Taiwan and U.S. stocks needs real market data and a correct backtest engine; an agent that "remembers" prices or invents its own backtest code produces results nobody should trade on. This skill points the agent at FinLab's data and engine, so strategies run on real adjusted prices, monthly revenue and financial statements instead of model memory.

The skill is documentation only: no hooks, no bundled binaries, and strategy code runs locally with nothing uploaded unless asked. That makes it a clean fit for builders who care about data egress and reproducibility, and it keeps the agent's environment free of unvetted executables.

Coverage leads with Taiwan (monthly revenue, financial statements, institutional flows) and extends to US, KR, JP and HK equities plus sector and leveraged ETFs, so it serves both regional and global quant workflows. A hosted MCP server adds programmatic access for agents that prefer a hosted endpoint, with tools like get_strategy returning Python code and run_backtest running the sim() engine.

## Usage

| You say | What happens |
|---|---|
| "Backtest a Taiwan stock strategy that buys the strongest monthly revenue growth" | Installs finlab, signs in, runs the backtest on real data and returns the results. |
| "Screen Taiwan stocks by monthly revenue and institutional flows" | Pulls the data columns and ranks candidates against your criteria. |
| "Backtest a US strategy on SPY and QQQ with sector rotation" | Uses the US-market specifics and ETF backtesting reference. |
| "Run factor analysis on this stock universe" | Follows the factor-analysis reference to score and select factors. |
| "Give me the Python code for this strategy" | The MCP get_strategy tool returns the strategy's Python code. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/koreal6803/finlab-ai/main/skills/finlab/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| finlab | Warn | Pass | Fail |

The single sampled skill carries 1 Pass, 1 Warn and 1 Fail across the three scanners: Socket passes, Gen Agent Trust Hub warns, and Snyk fails. Review the finlab security page on skills.sh before relying on the skill in production.

## Limitations

- Snapshot data, verified 2026-12-31: 2,090 combined installs across 1 indexed listing; 430 GitHub stars; no LICENSE file; last pushed 2026-12-31. Counts drift over time.
- The suite is a single skill rather than a multi-skill catalog, so it covers one workflow family only.
- The repository carries no LICENSE file, so treat it as all-rights-reserved until you confirm otherwise.
- Backtesting needs a FinLab account (free 7-day trial, no credit card); data access depends on your plan.
- Coverage leads with Taiwan; the US, KR, JP and HK market paths are secondary.

## Related

- [VectorBT Backtesting Skills - Quant Workflow Setup](/hermes/skills/catalog/vectorbt-backtesting-skills-setup)
- [LZWme Finance Quant Skills - A-Share Quant Trading Setup](/hermes/skills/catalog/lzwme-finance-quant-skills-setup)
- [Tushare Finance Skill - China Market Data for Agents](/hermes/skills/catalog/tushare-finance-skill-setup)
- [Stock Checker - Ticker Analysis for Agents Setup](/hermes/skills/catalog/gracefullight-stock-checker-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the single skill globally with `-g` so every project on the machine can reach it.
- Approve the one-time browser sign-in on first run; the free trial needs no card.
- Ask for the strategy result, not the backtest code: the agent reads the reference docs and runs sim() for you.
- Use the hosted MCP for read-only tool access (list_strategies, get_data_catalog) without installing anything.
- Re-check the security page on skills.sh before production use, since Snyk flags this skill.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
