---
title: "Futu Agent Hub Skills - Trading, Quotes and News Setup"
description: "futunnopen/futu-agent-hub: 6.2K combined installs across 14 listings; trading, quotes, unusual-signal, news and sentiment skills for the futu CLI."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/futunnopen-futu-agent-hub-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "trading", "finance", "market data", "futu"]
---

# Futu Agent Hub Skills - Setup Guide

**Source:** [futunnopen/futu-agent-hub](https://www.skills.sh/futunnopen/futu-agent-hub) via skills.sh - 6.2K combined installs across 14 indexed listings; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 49 stars, no LICENSE file (the README declares MIT), `main` branch, last pushed 2026-12-02, 12 skills under `skills/quote-trade-skills`, `skills/search-skills`, `skills/strategy-skills` and `skills/unusual-skills` (31 files).
**Category:** Finance / trading / market data
**Quality Tier:** 🟠 Orange. 14 of 14 sampled skills, 3 scanners each: 21 Pass, 11 Warn, 10 Fail.

Futu Agent Hub is Futu's official skill suite that wires an AI agent to the Futu brokerage through the `futu` CLI and public content endpoints. Market data and trading reach the CLI over OAuth (no OpenD gateway), while the news, digest and sentiment skills hit public HTTP APIs. The README is written in Chinese; individual skill descriptions ship in both Chinese and English.

The hub organizes 11 current skills into four groups: quotes and trading (futu-quote, futu-trading, futu-sim-trading, futu-crypto), technical analysis (three unusual-signal skills), content analysis (futu-news-search, futu-stock-digest, futu-comment-sentiment), and one quantitative strategy (futu-grid-strategy). Three more indexed listings (futuapi, install-futu-opend, install-opend) are legacy OpenD-era helpers that the README marks as removed.

## Installation

The README installs skills with `npx skills add`:

```bash
npx skills add -y -g FutunnOpen/futu-agent-hub --skill futu-quote
```

Replace `futu-quote` with another slug to install one skill; drop `--skill` to install the whole repo, and drop `-g` to install into the current project only. Update installed skills with:

```bash
npx skills update -g
```

Quote, trading and unusual-signal skills also need the official `futu` CLI (OAuth, no OpenD):

```bash
futu version
futu auth login
futu check
```

Content skills (news search, stock digest, comment sentiment) need only `curl` and work without account authorization. If an earlier install used renamed slugs, run `bash scripts/migrate-renamed-skills.sh` before reinstalling.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| futu-quote | 611 | Real-time and historical quotes, K-lines, order books, rankings, capital flow, company profiles and watchlists; no order placement. |
| futu-news-search | 562 | Search Futu news, announcements, research and articles for a stock; list only, no interpretation. |
| futu-stock-digest | 559 | Interpret the latest news for one stock: key events and a bullish/bearish/neutral direction. |
| futu-comment-sentiment | 558 | Aggregate community posts to judge BULLISH vs BEARISH sentiment for a stock. |
| futu-trading | 553 | Live securities trading: accounts, funds, positions, order placement, modification, cancellation and fills. |
| futu-unusual-capital-flows | 551 | Detect unusual capital flows, broker activity, order-size distribution and short selling. |
| futu-unusual-technical-signal-alerts | 547 | Detect unusual candlestick patterns and technical-indicator signals. |
| futu-sim-trading | 547 | Paper trading on a simulated account: funds, positions, paper orders and queries. |
| futu-unusual-derivatives-activity | 544 | Detect unusual options and warrant activity: large trades, volatility and sentiment. |
| futu-crypto | 528 | Crypto accounts, balances, order placement and fills via the `futu` CLI. |
| futu-grid-strategy | 527 | Guide an agent to build a single-symbol base-price grid program on Futu OpenAPI. |
| futuapi | 79 | Legacy Futu API/OpenD helper; the README says it is removed in favor of the `futu` CLI. |
| install-futu-opend | 53 | Legacy OpenD installer; removed per the README, with the upgrade path in docs/install.md. |
| install-opend | 8 | Legacy OpenD setup listing with no counterpart in the current skills tree. |

No indexed listings fall below the threshold; all 14 appear above.

## Why This Matters for Hermes Agents

Brokerage access is one of the highest-stakes things an agent can be given, and this suite splits the responsibility deliberately: a quote skill that never places orders, separate live, paper and crypto trading skills that each pin a single account, and content skills that need no credentials at all. That separation is a sound model for any agent that touches money.

The `futu` CLI means the agent does not parse or store token files: OAuth lives in the CLI, and skills call commands rather than reading secrets. The content skills are plain `curl` calls to public endpoints, so an agent can start with news and sentiment before any trading account is wired up.

The unusual-signal trio is a useful pattern for anomaly work: three skills for technical, capital-flow and derivatives signals that are designed to fire together on a broad request such as "is anything unusual happening with Nvidia?" so the agent returns a full picture instead of one narrow signal.

## Usage

| You say | What happens |
|---|---|
| "What is Tencent's latest quote?" | futu-quote returns the price, change, currency, data time and source. |
| "Buy 1000 shares of Tencent at HKD 150 limit" | futu-trading confirms account, symbol, side, quantity and price before placing the order. |
| "List my paper accounts" | futu-sim-trading lists simulated accounts, funds and positions. |
| "Any unusual activity in Nvidia this week?" | The three unusual-signal skills run together and report technical, capital-flow and derivatives anomalies. |
| "Search Tencent's recent news" | futu-news-search returns titles, publish times and links. |
| "Interpret what happened to BYD lately" | futu-stock-digest summarizes the events and direction with sources. |
| "Is community sentiment on Xiaomi bullish?" | futu-comment-sentiment reports the long/short ratio, window and sample size. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/FutunnOpen/futu-agent-hub/main/skills/quote-trade-skills/futu-quote/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/FutunnOpen/futu-agent-hub/main/skills/strategy-skills/futu-grid-strategy/SKILL.md | head -8
```

After installing, confirm the CLI is present and authorized:

```bash
futu version
futu auth status --format json
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| futu-quote | Fail | Pass | Fail |
| futu-news-search | Pass | Pass | Warn |
| futu-stock-digest | Pass | Pass | Warn |
| futu-comment-sentiment | Pass | Pass | Warn |
| futu-trading | Fail | Pass | Fail |
| futu-unusual-capital-flows | Fail | Pass | Pass |
| futu-unusual-technical-signal-alerts | Fail | Pass | Pass |
| futu-sim-trading | Fail | Pass | Warn |
| futu-unusual-derivatives-activity | Fail | Pass | Fail |
| futu-crypto | Fail | Pass | Warn |
| futu-grid-strategy | Pass | Pass | Warn |
| futuapi | Pass | Warn | Warn |
| install-futu-opend | Warn | Warn | Pass |
| install-opend | Pass | Pass | Warn |

The sample covers 14 of 14 indexed listings: 21 Pass, 11 Warn and 10 Fail across the three scanners. Seven quote, trading and unusual-signal skills carry a Fail on the Gen Agent Trust Hub and three carry a Snyk Fail, while every skill passes Socket; the order-placement skills reach a live brokerage account, so review those before production use.

## Limitations

- Snapshot data, verified 2026-12-19: 6,227 combined installs across 14 indexed listings; 49 GitHub stars; no LICENSE file (the README declares MIT); last pushed 2026-12-02. Counts drift over time.
- The README is Chinese-first; English readers get the skill descriptions and command names, but the surrounding prose is not translated.
- Three indexed listings (futuapi, install-futu-opend, install-opend) are legacy OpenD-era helpers with no counterpart in the current skills tree; the README marks them removed.
- Live trading changes real assets; the skill confirms account, symbol, side, quantity and price before any order and does not substitute for user confirmation, and a submitted order is not a fill.
- Quote, trading and unusual-signal skills need the `futu` CLI plus OAuth login; content skills need only `curl` and a public endpoint.
- The `futu` CLI is installed separately from the skills: install the CLI once, then add individual skills.

## Related

- [Agentic QE Skills - Test Automation and Quality Engineering](/hermes/skills/catalog/agentic-qe-skills-setup)
- [Awesome Finance Skills - Market Analysis Pack](/hermes/skills/catalog/awesome-finance-skills-setup)
- [BingX API Skills - Crypto Exchange Trading Setup](/hermes/skills/catalog/bingx-api-skills-setup)
- [Brave Search Skills - Web Grounding for Agents](/hermes/skills/catalog/brave-search-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the `futu` CLI once and authorize with `futu auth login`; skills reuse that OAuth session instead of reading token files.
- For orders, confirm account and symbol before submitting; a submitted order is not a fill, so query status when unsure.
- Start with the content skills (news, digest, sentiment) to validate the setup before wiring any trading account.
- If you upgraded from old directory names, run `bash scripts/migrate-renamed-skills.sh` before reinstalling.
- Ask broad anomaly questions such as "any unusual activity in Nvidia?" so all three unusual-signal skills fire together.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
