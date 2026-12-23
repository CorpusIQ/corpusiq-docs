---
title: "Bithumb AI Trade Kit - Crypto Exchange Skills Setup"
description: "bithumb-official/bithumb-ai-trade-kit: 2.0K combined installs across 6 listings; skills for market data, account, orders, deposits and withdrawals."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bithumb-official-bithumb-ai-trade-kit-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "crypto", "trading", "bithumb"]
---

# Bithumb AI Trade Kit - Setup Guide

**Source:** [bithumb-official/bithumb-ai-trade-kit](https://www.skills.sh/bithumb-official/bithumb-ai-trade-kit) via skills.sh - 2.0K combined installs across 6 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 7 stars, MIT, `main` branch, last pushed 2026-06-09, skills in `skills/<name>/SKILL.md` with references, plus an MCP server and a CLI, 25 files.
**Category:** Cryptocurrency exchange / trading (Bithumb API)
**Quality Tier:** 🟠 Orange. 6 of 6 sampled skills, 3 scanners each: 14 Pass, 3 Warn, 1 Fail.

bithumb-official/bithumb-ai-trade-kit is a toolkit for AI agents to handle market data, account queries, orders, deposits and withdrawals through the Bithumb API. It ships three components: an MCP server, a terminal CLI, and six agent skills that structure how an agent executes each kind of task, compatible with Claude, Cursor, VS Code, Windsurf, Codex and more.

The skills are cleanly split by surface: read-only public market data needs no credentials, while account, order, deposit and withdrawal skills require a Bithumb API key. A read-only gate separates the two so an agent does not cross from reading to moving funds without intent. The project is inspired by the OKX Agent Trade Kit.

## Installation

Install all six skills:

```bash
npx skills@latest add bithumb-official/bithumb-ai-trade-kit --all
```

The kit also ships an MCP server and a CLI. Install the CLI with `npm install -g @bithumb-official/bithumb-cli`, or add the `@bithumb-official/bithumb-mcp` server to your MCP client config with `BITHUMB_ACCESS_KEY` and `BITHUMB_SECRET_KEY` environment variables. Market data needs no key; account, orders, deposits and withdrawals require a Bithumb API key, created on the Bithumb API management page.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bithumb-market | 343 | Read-only public market data: prices, ticker, order book, candles, recent trades, market list, notices and fees. No credentials needed. |
| bithumb-system | 334 | Inspect local audit logs and run connection and credential diagnostics; the diagnose command tests credentials without auth. |
| bithumb-account | 332 | Read account state: balances, order chance, withdrawal chance, wallet status, blockchain sync and API key info. Requires credentials. |
| bithumb-trade | 328 | Place, cancel and query spot orders: limit and market orders, batch orders, batch cancel, TWAP and order history. |
| bithumb-deposit | 320 | Manage deposits: address generation and lookup, crypto and KRW deposit history, and KRW deposit requests. |
| bithumb-withdraw | 316 | Manage withdrawals: crypto and KRW withdrawals, cancellation, history, fee lookup and allowed-address management. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

Exchange APIs are easy for an agent to get wrong in costly ways: wrong parameter shapes, crossed read/write boundaries, or an order placed when the user only wanted a price. This kit splits those surfaces into separate skills with a read-only gate, so a market-data request never escalates into a trade without an explicit step.

The bithumb-system skill is useful before anything else: it tests credentials and reads local audit logs without touching the account, which is a cheap smoke test for a fresh API key.

## Usage

| You say | What happens |
|---|---|
| "Show me the BTC price and order book" | Returns read-only market data with no API key. |
| "What's my KRW balance?" | Reads account balances, order chance and withdrawal chance from the account skill. |
| "Place a limit buy for KRW-BTC" | Submits a single limit order through the trade skill. |
| "Check my deposit history" | Lists crypto and KRW deposit records and generates deposit addresses. |
| "Withdraw to my whitelisted address" | Runs a crypto withdrawal and records it in the history. |
| "Diagnose my API connection" | Tests credentials and reads local audit logs without placing any order. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/bithumb-official/bithumb-ai-trade-kit/main/skills/bithumb-trade/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/bithumb-official/bithumb-ai-trade-kit/main/skills/bithumb-market/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bithumb-market | Pass | Pass | Pass |
| bithumb-system | Pass | Pass | Pass |
| bithumb-account | Pass | Pass | Fail |
| bithumb-trade | Pass | Pass | Warn |
| bithumb-deposit | Pass | Pass | Warn |
| bithumb-withdraw | Pass | Pass | Warn |

The sample covers all 6 indexed listings. bithumb-account carries a Snyk Fail and three skills carry a Warn (bithumb-trade, bithumb-deposit, bithumb-withdraw). These skills drive an exchange API that can move real funds, so secure your API keys, use the read-only gate, and re-check the security pages before trading.

## Limitations

- Snapshot data, verified 2026-12-23: 1,973 combined installs across 6 indexed listings; 7 GitHub stars; MIT; last pushed 2026-06-09. Counts drift over time.
- The repository has not been pushed since June 2026; the Bithumb API surface may have changed since the skills were written.
- Account, order, deposit and withdrawal skills require a Bithumb API key with the matching permissions; market data does not.
- The skill descriptions are bilingual (English and Korean), which may matter for agents that split on language.
- This is one of several crypto exchange skill packs; compare coverage before committing to it.

## Related

- [BingX API Skills - Crypto Exchange Trading Setup](/hermes/skills/catalog/bingx-api-skills-setup)
- [Gate Skills - Crypto Exchange & DEX Agent Suite Setup](/hermes/skills/catalog/gate-skills-setup)
- [Moomoo Agent Hub Skills - Trading and Market Data Setup](/hermes/skills/catalog/moomooopen-moomoo-agent-hub-setup)
- [System Design Skills - Reasoning-Driven Architecture](/hermes/skills/catalog/system-design-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with bithumb-system's diagnose command to confirm your API key works before any read or write.
- Keep market-data requests on bithumb-market so they never require credentials or escalate into orders.
- Use the read-only gate in bithumb-trade and bithumb-withdraw to prevent an agent from crossing into writes.
- Store keys as environment variables and use named CLI profiles rather than pasting them into prompts.
- Treat the account skill as the single source for balances and availability, and do not mix it up with deposit or withdraw status.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
