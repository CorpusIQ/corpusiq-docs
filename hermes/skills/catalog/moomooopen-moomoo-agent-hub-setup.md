---
title: "Moomoo Agent Hub Skills - Trading and Market Data Setup"
description: "moomooopen/moomoo-agent-hub: 4.8K combined installs across 13 listings; trade, query market data and surface news and sentiment."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/moomooopen-moomoo-agent-hub-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "trading", "market data", "finance", "sentiment"]
---

# Moomoo Agent Hub - Setup Guide

**Source:** [moomooopen/moomoo-agent-hub](https://www.skills.sh/moomooopen/moomoo-agent-hub) via skills.sh - 4.8K combined installs across 13 indexed listings; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 28 stars, no LICENSE file, `main` branch, last pushed 2026-12-02, skills under `skills/` grouped into `quote-trade-skills/`, `search-skills/`, `strategy-skills/` and `unusual-skills/` (30 files).
**Category:** Trading, market data and financial news
**Quality Tier:** 🟠 Orange. 13 of 13 sampled skills, 3 scanners each: 19 Pass, 10 Warn, 10 Fail.

Moomoo Agent Hub is the official AI-agent skill set from moomoo, packaging the Moomoo OpenAPI plus financial-content services into standardized skills. It connects assistants to real-time market data, trade execution, financial news, anomaly detection and market sentiment, all through natural language, and works with Claude Code, Cursor, Claude Desktop, VS Code, JetBrains and other MCP-compatible tools.

The 11 in-tree skills split into four groups: quote and trade (moomoo-quote, moomoo-trading, moomoo-sim-trading, moomoo-crypto), technical analysis (the three moomoo-unusual-* skills), content analysis (moomoo-news-search, moomoo-stock-digest, moomoo-comment-sentiment) and the quantitative grid strategy (moomoo-grid-strategy). Two further indexed listings, install-moomoo-opend and install-opend, are removed legacy OpenD installers with no counterpart in the current tree.

## Installation

The README installs skills with `npx` (Node.js 18+ required):

```bash
npx skills add -y -g MoomooOpen/moomoo-agent-hub --skill <slug>
npx skills update <slug> -g -y
```

`-y` bypasses interactive prompts and `-g` installs globally; omit `--skill` to install every skill, or drop `-g` for a project-only install. `npx skills add` auto-detects the host. Quote, trade and technical skills also need the `moomoo` CLI (the skill prompts before running the official installer); content skills need only `curl`. If an older short name is still installed, run `bash scripts/migrate-renamed-skills.sh` once, then reinstall.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| moomoo-quote | 495 | Quotes, K-line, snapshots, order book, capital flow, company data and screeners for stocks, options, futures and crypto; does not place orders. |
| moomoo-sim-trading | 456 | Paper/sim accounts via `moomoo sim`: simulated funds, positions, max quantity and order placement, modification and cancellation; not for live or crypto orders. |
| moomoo-news-search | 437 | Listing moomoo news, notices, announcements and research reports for a stock; information retrieval only, no interpretation. |
| moomoo-trading | 432 | The user's live stock account: funds, positions, cash logs, fees, margin ratio and buy/sell order placement, modification and cancellation. |
| moomoo-stock-digest | 432 | Interpreting the latest news for one stock into a structured digest with impact direction and evidence links. |
| moomoo-comment-sentiment | 428 | Aggregating community posts and KOL views into a bull/bear sentiment snapshot for one or more symbols. |
| moomoo-unusual-derivatives-activity | 424 | Detecting unusual options and warrant activity (large trades, volatility, sentiment) via `moomoo unusual derivatives-activity`. |
| moomoo-unusual-technical-signal-alerts | 421 | Detecting unusual candlestick patterns and technical indicators via `moomoo unusual technical-signals`. |
| moomoo-unusual-capital-flows | 419 | Detecting unusual capital flows, broker activity, order-size distribution and short selling via `moomoo unusual capital-flows`. |
| moomoo-grid-strategy | 409 | Guiding the agent to write a single-symbol base-price grid program from the OpenAPI docs, paper account by default. |
| moomoo-crypto | 408 | Crypto account balances, max quantity, orders and fills; crypto quotes stay on moomoo-quote. |
| install-moomoo-opend | 36 | Removed legacy OpenD installer; no counterpart in the current skills/ tree (the README lists it under "Removed"). |
| install-opend | 28 | Removed legacy OpenD installer short name; no counterpart in the current skills/ tree. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

Trading and market-data agents fail when they can only talk to a single endpoint. Moomoo Agent Hub packages quotes, orders, news, sentiment and anomaly detection behind one npx-installable skill set, so an agent can answer "show me Tesla's quote", "list my accounts" and "is anything odd happening with NVDA" from the same toolset.

The skills are explicit about safety boundaries worth copying. Quote skills do not place orders; trading skills confirm account, symbol, side, quantity, order type and price before submitting, and treat a submit as not-a-fill. Grid strategy defaults to a paper account and only touches live pages when the user asks.

The content skills need no credentials and no CLI, which makes them easy to add to a research or summarization agent without any brokerage wiring. The suite is a good reference for partitioning a domain (quotes versus trading versus content) so each skill's trigger rules and skip clauses keep the agent out of the wrong job.

## Usage

| You say | What happens |
|---|---|
| "Show me Tesla's real-time quote" | moomoo-quote returns the symbol, price, change, currency, time and source. |
| "List my live accounts, then submit a limit buy only after I confirm" | moomoo-trading lists accounts, keeps your choice and only places the order after confirmation. |
| "Search the latest news for NVIDIA" | moomoo-news-search returns news, notices and research reports as a plain list. |
| "Interpret what happened with BYD recently" | moomoo-stock-digest turns recent news into a digest with impact direction and source links. |
| "What is community sentiment on Xiaomi?" | moomoo-comment-sentiment returns a bull/bear share with a time window and sample size. |
| "Are there any anomalies for NVDA today?" | The three moomoo-unusual-* skills check technical signals, capital flows and derivatives activity. |
| "Write me a grid strategy for AAPL" | moomoo-grid-strategy validates parameters and writes a restart-safe grid program on a paper account. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/MoomooOpen/moomoo-agent-hub/main/skills/quote-trade-skills/moomoo-quote/SKILL.md | head -20
```

After installing, confirm the skill directory landed and run `moomoo --help` (or `moomoo update` if the CLI is already present). Quote, trade and technical skills need `moomoo auth login` plus the matching account permission; content skills do not.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| moomoo-quote | Fail | Pass | Fail |
| moomoo-sim-trading | Fail | Pass | Fail |
| moomoo-news-search | Pass | Pass | Warn |
| moomoo-trading | Fail | Pass | Fail |
| moomoo-stock-digest | Pass | Pass | Warn |
| moomoo-comment-sentiment | Pass | Pass | Warn |
| moomoo-unusual-derivatives-activity | Fail | Pass | Warn |
| moomoo-unusual-technical-signal-alerts | Fail | Pass | Pass |
| moomoo-unusual-capital-flows | Fail | Pass | Warn |
| moomoo-grid-strategy | Pass | Pass | Warn |
| moomoo-crypto | Fail | Pass | Warn |
| install-moomoo-opend | Pass | Warn | Pass |
| install-opend | Warn | Pass | Warn |

The sample covers all 13 indexed listings and every listing passes Socket. Seven quote, trading, crypto and unusual skills carry a Fail on the Gen Agent Trust Hub, and three of them (moomoo-quote, moomoo-sim-trading, moomoo-trading) also carry a Snyk Fail. The skills call the local moomoo CLI and hold OAuth tokens locally, so review the security pages before giving an agent trade authority.

## Limitations

- Snapshot data, verified 2026-12-19: 4,825 combined installs across 13 indexed listings; 28 GitHub stars; no LICENSE file; last pushed 2026-12-02. Counts drift over time.
- The README badges an MIT license and links to a LICENSE file, but no LICENSE file is present in the current tree.
- Two indexed listings (install-moomoo-opend, install-opend) are removed legacy OpenD installers with no counterpart in the current skills/ tree.
- Quote, trade and technical-analysis skills require the moomoo CLI plus OAuth and the matching account permission; installing a skill does not grant an account or market-data permission.
- Trading is at the user's own risk and AI-generated analysis is not investment advice, per the repo's disclaimer.
- Seven sampled skills carry a Gen Agent Trust Hub Fail and three carry a Snyk Fail; read the security pages before production use.

## Related

- [Agentic QE Skills - Test Automation and Quality Engineering](/hermes/skills/catalog/agentic-qe-skills-setup)
- [Awesome Finance Skills - Market Analysis Pack](/hermes/skills/catalog/awesome-finance-skills-setup)
- [BingX API Skills - Crypto Exchange Trading Setup](/hermes/skills/catalog/bingx-api-skills-setup)
- [Brave Search Skills - Web Grounding for Agents](/hermes/skills/catalog/brave-search-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <slug>` while you learn the roster, then omit `--skill` to grab the whole hub.
- Run the migrate script once if you upgraded from an older short name, then reinstall the current skills.
- Paper-test with moomoo-sim-trading before touching the live account, and keep crypto quotes on moomoo-quote.
- Ask content questions (news, digest, sentiment) without the CLI or credentials; they hit public HTTP endpoints only.
- Confirm account, symbol, side, quantity, order type and price before any order; a submit is not a fill.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
