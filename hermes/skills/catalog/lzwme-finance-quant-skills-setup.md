---
title: "LZWme Finance Quant Skills - A-Share Quant Trading Setup"
description: "lzwme/finance-quant-skills: 3.3K combined installs across 17 listings; A-share quant trading skills for data, backtesting and research reports."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lzwme-finance-quant-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "quant trading", "a-share", "backtesting", "market data"]
---

# LZWme Finance Quant Skills - Setup Guide

**Source:** [lzwme/finance-quant-skills](https://www.skills.sh/lzwme/finance-quant-skills) via skills.sh - 3.3K combined installs across 17 indexed listings; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 547 stars, no LICENSE file, `main` branch, last pushed 2026-11-10, 13 skill folders under `skills/` plus a `template/` folder at the repo root, 216 files.
**Category:** A-share quantitative trading (market data, backtesting frameworks, strategy development, equity research reports)
**Quality Tier:** 🟠 Orange. 17 of 17 sampled skills, 3 scanners each: 42 Pass, 8 Warn, 1 Fail.

lzwme/finance-quant-skills is a Claude Skills repository for A-share quantitative trading, maintained by Zhiwen Studio (lzw.me). The 17 indexed listings span market data access (AKShare, BaoStock, Tushare, JQData, MiniQMT, TDX, WenCai), backtesting frameworks (Backtrader, RQAlpha, AKQuant), strategy development guides (QMT, JoinQuant) and an institutional research report generator (equity-researcher, described in the README as the official Kimi skill). Each skill sits in its own folder with reference docs and runnable Python scripts.

The README is written in Chinese and documents four install routes plus a multi-editor symlink pattern. It states the project is released under the MIT license, but the repository carries no LICENSE file, and three indexed listings (qmt-docs, joinquant-docs, akshare-docs) have no folder in the current tree.

## Installation

The README's recommended route is the skills CLI (its section 2.3):

```bash
npx skills add lzwme/finance-quant-skills
```

It also documents registering the repository as a Claude Code plugin marketplace and installing plugin bundles:

```bash
/plugin marketplace add lzwme/finance-quant-skills
/plugin install quant-skills@finance-quant-skills
/plugin install quant-docs@finance-quant-skills
```

And as a Codex plugin marketplace:

```bash
codex plugin marketplace add lzwme/finance-quant-skills
```

The README closes with a symlink pattern that shares one `skills/` directory across Claude Code, Cursor and Codex so edits live in a single source folder.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pywencai | 321 | Natural-language A-share, index, fund, HK/US and convertible bond queries through the Tonghuashun WenCai service, for screening and financial data. |
| akshare | 312 | AKShare open-source financial data across stocks, futures, options, funds, forex, bonds, indices and crypto. |
| baostock | 297 | Free, registration-free BaoStock A-share data: quotes, K-lines, financials, industry classification and index constituents. |
| tdxquant | 260 | TongDaXin (TDX) quant data: market snapshots, K-lines, financials, sectors, convertible bonds, new shares, trade calendar and formula execution. |
| backtrader | 251 | Backtrader event-driven backtesting over multiple data sources, strategies and timeframes, with live trading support. |
| miniqmt | 243 | MiniQMT (XtQuant) trading interface: real-time quotes, K-lines and order placement against a MiniQMT client. |
| rqalpha | 223 | RQAlpha (Ricequant) event-driven backtesting for A-shares and futures with bundled daily data and Mod plugins. |
| akquant | 219 | Executable AKQuant strategy code: data interfaces, event-driven logic, risk control and parameter optimization. |
| tushare | 214 | Tushare Pro financial data: A-share quotes, K-lines, financials, macro and index data; registration and a token required. |
| jqdatasdk | 212 | JoinQuant local data SDK for A-share quotes, K-lines, financials and factor data; requires a JoinQuant token. |
| qmt-docs | 195 | QMT (XunTou) trading interface documentation reference. |
| template-skill | 176 | A starter template for creating new quant skills, per the README's skill-creation section. |
| equity-researcher | 157 | Institutional research reports covering A-share, HK and US stocks: a 3-5 page investment brief or a 25+ page deep report with valuation and scenario analysis. |
| joinquant-docs | 114 | JoinQuant documentation reference. |
| qmt-strategy | 63 | QMT client built-in Python strategy engine guide: strategy writing, backtesting, live trading and built-in API reference. |
| joinquant-strategy | 59 | JoinQuant official strategy development guide: backtesting, simulation trading, data API and factor/technical indicators. |

The remaining 1 indexed listing is akshare-docs (14 installs), a documentation reference for the AKShare data library.

## Why This Matters for Hermes Agents

Quant work in the Chinese A-share market runs on a specific stack of data providers and brokers, and the failure mode is an agent guessing at a library's API. These skills pin the exact interfaces for BaoStock, AKShare, Tushare, JQData, MiniQMT and TDX, so a Hermes agent writes code against real, documented calls instead of hallucinating endpoints.

The data skills are deliberately interchangeable, and the descriptions route between them: BaoStock is free and registration-free, Tushare is fuller but needs a token, and JQData needs a JoinQuant account. A builder can point an agent at the cheapest source that satisfies a task.

Backtesting and strategy work is separated cleanly: Backtrader and RQAlpha cover strategy code, the QMT and JoinQuant skills cover broker-side docs, and equity-researcher produces the research output. That separation means an agent picks one skill per job rather than a catch-all.

## Usage

| You say | What happens |
|---|---|
| "Pull the daily K-line for this A-share ticker" | Loads baostock (or tushare) and returns the documented data call and result. |
| "Backtest this moving-average crossover strategy" | Loads backtrader and scaffolds an event-driven backtest with the strategy logic. |
| "Write a strategy for the QMT client" | Loads qmt-strategy and returns QMT built-in API code with passorder and ContextInfo. |
| "Get real-time quotes and place an order through MiniQMT" | Loads miniqmt and writes XtQuant code to connect and trade. |
| "Screen stocks using natural language" | Loads pywencai and queries WenCai for screening and financial data. |
| "Write an investment brief on this company" | Loads equity-researcher and produces a 3-5 page brief or a deep report. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/lzwme/finance-quant-skills/main/skills/akshare/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/lzwme/finance-quant-skills/main/skills/pywencai/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pywencai | Pass | Pass | Pass |
| akshare | Pass | Pass | Warn |
| baostock | Pass | Pass | Pass |
| tdxquant | Pass | Pass | Warn |
| backtrader | Pass | Pass | Pass |
| miniqmt | Pass | Pass | Warn |
| rqalpha | Pass | Pass | Pass |
| akquant | Fail | Pass | Pass |
| tushare | Pass | Pass | Pass |
| jqdatasdk | Pass | Pass | Pass |
| qmt-docs | Pass | Pass | Warn |
| template-skill | Pass | Pass | Pass |
| equity-researcher | Pass | Pass | Warn |
| joinquant-docs | Pass | Pass | Warn |
| qmt-strategy | Pass | Warn | Pass |
| joinquant-strategy | Pass | Pass | Pass |
| akshare-docs | Pass | Pass | Warn |

All 17 sampled skills were scanned by all three scanners, with 42 Pass, 8 Warn and 1 Fail. The single Fail lands on akquant in the Gen Agent Trust Hub column; the eight Warn cells sit across Socket and Snyk, and no skill failed Socket or Snyk.

## Limitations

- Snapshot data, verified 2026-12-30: 3,330 combined installs across 17 indexed listings; 547 GitHub stars; no LICENSE file; last pushed 2026-11-10. Counts drift over time.
- The README states the project is released under the MIT license, but the repository carries no LICENSE file, so the license claim is unverified.
- Three indexed listings (qmt-docs, joinquant-docs, akshare-docs) carry install counts but have no folder in the current tree, so their Use For cells are name-level documentation references only.
- The README's plugin install names `quant-docs`, but the current marketplace manifest lists `quant-skills` and `quant-data-api`, so the plugin list has drifted from the README.
- Most SKILL.md files and the README are written in Chinese; an English-only agent will need the descriptions translated.

## Related

- [Tushare Finance Skill - China Market Data for Agents](/hermes/skills/catalog/tushare-finance-skill-setup)
- [LLMQuant Skills - Quantitative Finance Workflows](/hermes/skills/catalog/llmquant-skills-setup)
- [VectorBT Backtesting Skills - Quant Workflow Setup](/hermes/skills/catalog/vectorbt-backtesting-skills-setup)
- [Fintech Algorithms - Quantitative Finance Library Setup](/hermes/skills/catalog/islambaraka90-fintech-algorithms-library-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills a job needs with the skills CLI; the repo covers data, backtesting and research, and a focused skill list loads faster.
- Point the agent at the cheapest data source first: BaoStock and AKShare need no token, while Tushare and JQData do.
- Route QMT work by intent: qmt-strategy for in-client built-in strategies, miniqmt for the external XtQuant connection.
- Use equity-researcher with an explicit output mode (brief versus deep report) so the agent does not default to the wrong length.
- Re-verify the license before redistribution: the README claims MIT but no LICENSE file is present in the tree.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
