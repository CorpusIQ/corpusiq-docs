---
title: "Awesome A-Stock Skills - OpenClaw Market Research Setup"
description: "kirkluokun/awesome-a-stock-openclawskills: 3.5K combined installs across 45 listings; A-stock research, capture, news and memory skills for OpenClaw."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kirkluokun-awesome-a-stock-openclawskills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "a-stock", "stock research", "openclaw", "news"]
---

# Awesome A-Stock Skills - Setup Guide

**Source:** [kirkluokun/awesome-a-stock-openclawskills](https://www.skills.sh/kirkluokun/awesome-a-stock-openclawskills) via skills.sh - 3.5K combined installs across 45 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 72 stars, no LICENSE file, `main` branch, last pushed 2026-03-16, Chinese-named skill directories (`capture-*`, `stock-*`, `news-*`, `memory-*`, `data-*`, `deep-*`, `swarm-*`, `tool-*`) each with a SKILL.md and _meta.json across 601 files.
**Category:** A-stock investment research and market data for OpenClaw agents
**Quality Tier:** 🟠 Orange. 20 of 45 sampled skills, 3 scanners each: 34 Pass, 18 Warn, 2 Fail.

Awesome A-Stock OpenClaw Skills is a curated collection of OpenClaw and Claude agent skills focused on A-share investment research and analysis, published by kirkluokun. The repo organizes skills into Chinese-named categories (Capture, Code, Data, Deep, Memory, News, Stock, Swarm, Tool), each a directory carrying a SKILL.md, a _meta.json and supporting scripts.

The skills.sh index lists 45 English-named listings that are the SKILL.md `name` frontmatter values, while the directories themselves carry Chinese names, so the two surfaces do not match one to one. The top listing is stock-trade-journal (777 installs), followed by financial-data-analysis (293) and capability-evolver (152).

## Installation

The README instructs copying a skill folder into your agent's `.agent/skills/` directory:

```bash
cp -r stock-tushare数据mcp /path/to/your-project/.agent/skills/
```

Some skills need an API key; see each directory's `.env.example` (for example `stock-tushare数据mcp` needs `TUSHARE_API_KEY`). The README carries no `npx skills add` command; as a skills.sh listing the equivalent is `npx skills add kirkluokun/awesome-a-stock-openclawskills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| stock-trade-journal | 777 | Record trades as per-stock Markdown plus a SQLite store for statistics and review. |
| financial-data-analysis | 293 | Financial time series analysis: forecasting, cross-asset relationships, volatility, and portfolio and factor models. |
| capability-evolver | 152 | Self-evolution engine that inspects an agent's runtime history and applies protocol-constrained improvements. |
| 持仓组合监控 | 131 | Monitor stock and crypto holdings with price alerts and portfolio performance tracking. |
| a股自选股监控 | 108 | Manage and monitor a personal A-share watchlist: add, remove, list and summarize stocks. |
| cctv-news-fetcher | 101 | Fetch and parse news highlights from CCTV News Broadcast (Xinwen Lianbo) for a given date. |
| news-summary | 98 | Fetch news from trusted international RSS feeds and create text or voice summaries. |
| stock-analysis | 84 | Analyze stocks and crypto via Yahoo Finance data with portfolio, watchlist, dividend and hot and rumor scanning. |
| reddit-search | 84 | Search Reddit subreddits and fetch related content. |
| gangtise-kb | 83 | Query the Gangtise investment-research platform for broker reports, earnings forecasts and economic indicators. |
| tushare-mcp | 77 | Pull China market data (A-share, HK, US, funds, futures, bonds, macro) through the Tushare Pro MCP across 158+ interfaces. |
| stock-research-group | 69 | Run a stock research group: earnings monitoring, broker report search and parsing, and balance sheet and main-business analysis. |
| data-visualization | 64 | Create charts and visualizations with Python (matplotlib, seaborn, plotly). |
| backtesting-trading-strategies | 63 | Backtest trading strategies against historical market data. |
| research-company | 60 | Produce a professional B2B company research PDF from a company URL. |
| stock-tech-analysis-step1 | 58 | Pull A-share daily bars, technical factors and capital flow via tushare-mcp and persist them for analysis. |

The remaining 29 indexed listings range from 5 to 56 installs.

## Why This Matters for Hermes Agents

A-share research is a data-heavy job that mixes price feeds, news, broker reports and memory across many sources. This collection encodes those sources as loadable skills, so a Hermes agent can pull Tushare data, fetch CCTV and Reddit content, backtest a strategy and log trades without re-learning each API.

The drift between the English index and the Chinese directory names is the main gotcha, and it is worth planning around before wiring these skills into a workflow. Locating a listing means finding the directory whose SKILL.md `name` field matches the indexed name.

The memory and self-evolution skills (capability-evolver, cognitive-memory, self-improvement) are the most unusual part of the set: they let an agent inspect its own history and rewrite its behavior, which is powerful but also the area with the weakest security verdicts.

## Usage

| You say | What happens |
|---|---|
| "Record this trade" | Uses stock-trade-journal to write the trade to per-stock Markdown and a SQLite store. |
| "Pull China market data for this ticker" | Calls the Tushare Pro MCP through tushare-mcp for price, financial, index and macro data. |
| "Research this company for a report" | Runs research-company to produce a downloadable PDF account profile from a company URL. |
| "What was on CCTV news yesterday" | Fetches and parses Xinwen Lianbo highlights for that date with cctv-news-fetcher. |
| "Backtest this trading strategy" | Runs backtesting-trading-strategies against historical data and reports the metrics. |
| "Monitor my A-share watchlist" | Tracks holdings and watchlist stocks with price alerts via 持仓组合监控 and a股自选股监控. |
| "Give me today's tech news" | Aggregates and summarizes feeds across Hacker News, GitHub Trending and more with news-aggregator-skill. |

## Verification

Confirm two ASCII-named skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/kirkluokun/awesome-a-stock-openclawskills/main/news-summary/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/kirkluokun/awesome-a-stock-openclawskills/main/news-aggregator-skill/SKILL.md | head -12
```

Many indexed names live in Chinese-named directories: the stock-trade-journal listing is the `name` field inside `stock-交易记录工具/SKILL.md`, which resolves to the same `main` branch.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| stock-trade-journal | Pass | Pass | Pass |
| financial-data-analysis | Pass | Warn | Pass |
| capability-evolver | Fail | Warn | Warn |
| 持仓组合监控 | not parsed | not parsed | not parsed |
| a股自选股监控 | not parsed | not parsed | not parsed |
| cctv-news-fetcher | Pass | Pass | Warn |
| news-summary | Pass | Pass | Warn |
| stock-analysis | Warn | Warn | Warn |
| reddit-search | Pass | Pass | Warn |
| gangtise-kb | Pass | Warn | Warn |
| tushare-mcp | Pass | Pass | Pass |
| stock-research-group | Pass | Pass | Pass |
| data-visualization | Pass | Pass | Pass |
| backtesting-trading-strategies | Pass | Pass | Pass |
| research-company | Pass | Pass | Warn |
| stock-tech-analysis-step1 | Pass | Warn | Pass |
| news-aggregator-skill | Fail | Pass | Warn |
| jiucai-capture | Pass | Pass | Warn |
| stock-cross-verify | Pass | Warn | Warn |
| arxiv-watcher | Pass | Pass | Warn |

The sample covers 20 of 45 indexed listings with 34 Pass, 18 Warn and 2 Fail verdicts. Two listings carry a Gen Agent Trust Hub Fail (capability-evolver and news-aggregator-skill), and the two CJK-named listings (持仓组合监控 and a股自选股监控) returned not parsed on all three scanners. Warns concentrate on Socket and Snyk across the news, search and analysis skills.

## Limitations

- Snapshot data, verified 2026-12-22: 3,462 combined installs across 45 indexed listings; 72 GitHub stars; no LICENSE file; last pushed 2026-03-16. Counts drift over time.
- The GitHub tree uses Chinese directory names while skills.sh lists English `name` frontmatter values; the two surfaces do not map one to one, so locating a listing means finding the directory whose SKILL.md `name` matches.
- GitHub reports no license and the tree carries no root LICENSE file, though the README's license section states MIT License; treat licensing as unconfirmed.
- Two of the 20 sampled skills carry a Gen Agent Trust Hub Fail (capability-evolver and news-aggregator-skill), and two CJK-named listings returned not parsed verdicts on all three scanners.
- Many skills require external API keys (Tushare, Serper, NewsAPI, Gangtise) configured through each directory's `.env.example`.

## Related

- [Stock Checker - Ticker Analysis for Agents Setup](/hermes/skills/catalog/gracefullight-stock-checker-setup)
- [ARIS Skills - Autonomous ML Research Setup](/hermes/skills/catalog/auto-claude-code-research-in-sleep-setup)
- [Awesome Finance Skills - Market Analysis Pack](/hermes/skills/catalog/awesome-finance-skills-setup)
- [Gate Skills - Crypto Exchange & DEX Agent Suite Setup](/hermes/skills/catalog/gate-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Match indexed names to directories by grepping the `name:` line in each SKILL.md, since directory names are Chinese.
- Set required API keys from `.env.example` before first use; tushare-mcp needs TUSHARE_API_KEY.
- Treat the README's claimed MIT license as unconfirmed until the repo ships a LICENSE file.
- Install only the skills your workflow needs; the full set spans capture, data, memory, news and stock tooling.
- Prefer tushare-mcp for China market data and research-company for structured company PDFs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
