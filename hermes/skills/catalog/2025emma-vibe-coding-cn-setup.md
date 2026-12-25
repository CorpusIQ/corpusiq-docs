---
title: "Vibe Coding CN - AI Pair Programming Skills Setup"
description: "2025emma/vibe-coding-cn: 2.4K combined installs across 13 listings; crypto trading, prediction markets, PostgreSQL and Claude Code reference skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/2025emma-vibe-coding-cn-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "crypto trading", "prediction markets", "postgresql", "claude code"]
---

# Vibe Coding CN - Setup Guide

**Source:** [2025emma/vibe-coding-cn](https://www.skills.sh/2025emma/vibe-coding-cn) via skills.sh - 2.4K combined installs across 13 indexed listings; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 23,265 stars, MIT license, `main` branch, last pushed 2025-12-17, skills live under `i18n/<lang>/skills/<skill>/SKILL.md` with per-skill references, 1,122 files.
**Category:** Crypto trading and market-data reference skills, plus PostgreSQL, Telegram and Claude Code documentation.
**Quality Tier:** 🟠 Orange. 13 of 13 sampled skills, 3 scanners each: 35 Pass, 2 Warn, 2 Fail.

2025emma/vibe-coding-cn is a large multilingual knowledge and skill repository (23,265 GitHub stars) that packages reference documentation for crypto trading, market data, prediction markets and developer tools as installable skills. The 13 indexed listings cover Polymarket, Cryptofeed, CoinGecko, Hummingbot and CCXT on the trading side, plus PostgreSQL, TimescaleDB, Telegram bot development and Claude Code guidance on the tooling side.

Each skill lives under `i18n/<lang>/skills/<skill>/SKILL.md` with per-skill references, mirrored across many languages. The skills are reference documentation rather than code libraries, so an agent loads them to answer API and workflow questions instead of bundling SDKs.

## Installation

The README is a vibe-coding workflow guide and carries no skills-install command. Install via the skills.sh listing command, or one skill by name:

```bash
npx skills add 2025emma/vibe-coding-cn
npx skills add 2025emma/vibe-coding-cn --skill polymarket
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| polymarket | 463 | Prediction markets: Polymarket API, trading, market data and real-time WebSocket streaming. |
| cryptofeed | 252 | Real-time crypto market data feeds from 40+ exchanges: WebSocket streaming, order books, trades, tickers. |
| postgresql | 217 | PostgreSQL documentation: SQL queries, database design, administration and performance tuning. |
| ccxt | 189 | CCXT trading library across 150+ exchange APIs: trading, market data and order management. |
| telegram-dev | 181 | Telegram ecosystem development: Bot API, Mini Apps, MTProto clients, payments and webhooks. |
| timescaledb | 174 | TimescaleDB: PostgreSQL extension for time-series analytics, hypertables, continuous aggregates and compression. |
| claude-code-guide | 157 | Claude Code advanced development guide: tool use, REPL environment, workflows and MCP integration. |
| proxychains | 156 | Auto-detect network failures and force traffic through proxychains4. |
| hummingbot | 149 | Hummingbot trading bot framework: market making, arbitrage and exchange connectors. |
| coingecko | 134 | CoinGecko API documentation: crypto prices, market cap, volume and historical data. |
| claude-skills | 130 | Meta-skill to extract docs, APIs and specs into reusable skills and refactor existing ones. |
| claude-cookbooks | 127 | Claude API cookbooks: code examples, tutorials and best practices for Claude-powered apps. |
| snapdom | 113 | snapDOM: capture HTML elements as scalable SVG, PNG, JPG or WebP images. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

A Hermes agent answering a crypto or database question wastes cycles either guessing an API surface or fetching scattered docs at runtime. These skills pre-package the reference material (endpoints, WebSocket topics, SQL patterns, CLI flags) so the agent loads one file and answers from it, which keeps output consistent across runs.

The trading skills span the full data path: cryptofeed and coingecko feed prices, ccxt and hummingbot execute across exchanges, and polymarket covers prediction markets with a real-time streaming client. For a builder wiring up a trading or market-data agent, that is a ready reference stack rather than five separate doc dives.

The developer skills pair well too: postgresql and timescaledb cover the persistence layer, telegram-dev covers bot and Mini App development, and claude-code-guide plus claude-skills help you build and refine the agent itself. Several skills carry references directories, so the agent can drill into a specific topic without reloading the whole repo.

## Usage

| You say | What happens |
|---|---|
| "Build a Polymarket app" | Loads polymarket and returns API, trading and WebSocket streaming details. |
| "Get live crypto prices" | Loads cryptofeed or coingecko for real-time feeds and price data. |
| "Write a PostgreSQL query" | Loads postgresql for SQL, schema design and tuning guidance. |
| "Trade across exchanges" | Loads ccxt for the 150+ exchange API reference. |
| "Fix blocked network access" | Loads proxychains and walks through forcing traffic through a proxy. |
| "Capture this element as an image" | Loads snapdom to convert HTML elements to SVG or PNG. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/2025emma/vibe-coding-cn/main/i18n/en/skills/polymarket/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| polymarket | Pass | Pass | Warn |
| cryptofeed | Pass | Pass | Pass |
| postgresql | Fail | Pass | Pass |
| ccxt | Pass | Pass | Pass |
| telegram-dev | Pass | Pass | Warn |
| timescaledb | Pass | Pass | Pass |
| claude-code-guide | Pass | Pass | Pass |
| proxychains | Pass | Pass | Pass |
| hummingbot | Fail | Pass | Pass |
| coingecko | Pass | Pass | Pass |
| claude-skills | Pass | Pass | Pass |
| claude-cookbooks | Pass | Pass | Pass |
| snapdom | Pass | Pass | Pass |

The sample covers all 13 indexed listings with 35 Pass, 2 Warn and 2 Fail across the three scanners. Both Fail cells are Gen Agent Trust Hub results (postgresql and hummingbot), and the two Warn cells are Snyk results (polymarket and telegram-dev).

## Limitations

- Snapshot data, verified 2026-12-25: 2,442 combined installs across 13 indexed listings; 23,265 GitHub stars; MIT; last pushed 2025-12-17. Counts drift over time.
- The skills are reference documentation, not code libraries; they assume the underlying tools (trading libraries, databases, proxychains) are installed separately.
- Descriptions are mirrored across many languages, and several English SKILL.md files carry no frontmatter description in the repository listing.
- The README carries no skills-install command; it is a vibe-coding workflow guide.
- proxychains routes traffic through a default local proxy (http://127.0.0.1:9910); review that setting before use.

## Related

- [AISkillStore Marketplace - Agent Skills Setup Guide](/hermes/skills/catalog/aiskillstore-marketplace-setup)
- [Casper Marketplace - Workflow Skills Setup Guide](/hermes/skills/catalog/casper-studios-casper-marketplace-setup)
- [Daymade Claude Code Skills Setup Guide for Hermes Agents](/hermes/skills/catalog/daymade-claude-code-skills-setup)
- [Claude Code Game Studios - Game Dev Agent Suite Setup](/hermes/skills/catalog/donchitos-game-studios-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; the full repo spans many languages and is heavy.
- Ask for the result, not the skill name; the agent picks the right reference from its description.
- For live market data, point the agent at cryptofeed or coingecko first; polymarket adds prediction-market streaming.
- Read the `references/` directory inside a skill before wiring up an integration; the SKILL.md is an index, not the whole API.
- The proxychains skill assumes a local proxy; confirm the proxy address matches your setup before routing traffic.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
