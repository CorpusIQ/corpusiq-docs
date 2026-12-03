---
title: "Crypto.com Agent Trading - Exchange API Setup"
description: "crypto-com/crypto-agent-trading: 2.1K combined installs across 4 indexed listings of skills to trade crypto via the Crypto.com App and Exchange APIs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/crypto-com-agent-trading-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "crypto", "trading", "exchange"]
---

# Crypto.com Agent Trading - Setup Guide

**Source:** [crypto-com/crypto-agent-trading](https://www.skills.sh/crypto-com/crypto-agent-trading) via skills.sh - 2.1K combined installs across 4 indexed listings

**GitHub:** [crypto-com/crypto-agent-trading](https://github.com/crypto-com/crypto-agent-trading), 25 stars, Apache-2.0 license, branch main, last pushed 2026-08-29, not archived. The two README-documented skills live in crypto-com-app/ and crypto-com-exchange/; the repo-level and spot listings have no separate directories.

**Category:** Crypto Trading - buy, sell, swap, and query balances via the Crypto.com App and Exchange APIs

**Quality Tier:** 🟠 Orange. 4 of 4 skills sampled: 6 Pass, 5 Warn, 1 Fail verdicts across the three scanners.

crypto-com/crypto-agent-trading packages Crypto.com trading as agent skills for any SKILL.md-compatible platform (OpenClaw, Cursor, Claude Code, and others). The README documents two independent skills: the Main App skill (crypto-com-app), which trades, checks balances and prices, and manages cash across 200+ tokens via the Crypto.com App API, and the Exchange skill (crypto-com-exchange), which covers 52 endpoints for spot and derivatives orders, portfolio, and wallet operations with HMAC-SHA256 signing and a dry-run tier.

The install index lists 4 skills: those two plus a repo-level entry skill (crypto-agent-trading) and a focused Exchange Spot request skill (spot). The table below shows 3 of them; the low-install spot listing is noted underneath.

## Installation

Set the API key and secret, then install the Main App skill:

```bash
export CDC_API_KEY="your-api-key"
export CDC_API_SECRET="your-api-secret"
npx skills add crypto-com/crypto-agent-trading/crypto-com-app -g -y
```

Manual copy locations: `~/.openclaw/skills/crypto-com-app/` (OpenClaw), `~/.cursor/skills/crypto-com-app/` (Cursor), or `~/.claude/skills/crypto-com-app/` (Claude Code). The App skill uses relative script paths, so it runs from any install location. For the Exchange skill, copy the `crypto-com-exchange/` folder and provide an Exchange API key; it has no runtime dependencies because the agent reads the SKILL.md and handles signing itself.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| crypto-com-app | 1,542 | Trade, check balances and prices, and manage cash deposits and withdrawals via the Crypto.com App API (200+ tokens) |
| crypto-agent-trading | 337 | Repo-level entry skill: execute trades and query balances, prices, and transaction history via the Crypto.com API |
| crypto-com-exchange | 231 | Trade spot and derivatives on Crypto.com Exchange: 52 endpoints, advanced orders, wallet, and market data |

The remaining 1 indexed listing is spot (33 installs), a focused Crypto.com Exchange Spot request skill that uses authenticated API endpoints in production and the UAT sandbox.

## Why This Matters for Hermes Agents

This is a production-minded trading skill set that bakes financial guardrails into the procedure rather than leaving them to the model. The App skill's API key cannot withdraw funds, trades run through a quote-then-confirm flow that requires explicit user approval, a weekly trading limit caps total volume, and a kill switch can revoke API access in an emergency. The Exchange skill enforces a typed CONFIRM before any production order and masks credentials in output. For a builder, the takeaway is the pattern: run the risky operation through a small, signed, scripted layer and make confirmation a first-class step, so an agent cannot drift into an unapproved trade.

## Usage

| You say | What happens |
|---|---|
| "Buy CRO with 100 USD" | crypto-com-app quotes the trade, asks for confirmation, then confirms it |
| "What is my balance?" | crypto-com-app checks fiat and crypto holdings |
| "Swap 500 CRO to BTC" | crypto-com-app quotes the swap and confirms on approval |
| "Place a limit buy for 0.1 BTC at 93,000" | crypto-com-exchange places a LIMIT order after you type CONFIRM |
| "Set up an OCO sell limit and stop-loss" | crypto-com-exchange creates an OCO order group |
| "Withdraw funds to a saved address" | crypto-com-exchange handles withdrawals with pre-approved addresses |

## Verification

After install, confirm the skills registered:

```bash
npx skills list
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/crypto-com/crypto-agent-trading/main/crypto-com-app/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| crypto-com-app | Pass | Warn | Warn |
| crypto-agent-trading | Pass | Pass | Warn |
| crypto-com-exchange | Pass | Warn | Warn |
| spot | Pass | Pass | Fail |

All 4 skills were sampled. One skill (spot) fails Snyk, and the other three carry Warn cells on Socket or Snyk; none is fully clean across all three scanners.

## Limitations

- Snapshot data, verified 2026-12-02: 2,143 combined installs across 4 indexed listings; 25 GitHub stars; Apache-2.0 license; last pushed 2026-08-29. Counts drift over time.
- One skill (spot) fails Snyk; the other three carry Warn cells, so none is clean across all three scanners.
- The repo-level license field reports Apache-2.0, but the README licenses the Main App skill Apache-2.0 and the Exchange Spot skill MIT.
- The README documents two skills, but the index lists four; crypto-agent-trading and spot have no matching directories in the current tree.
- The App skill needs Node.js 18+ for its npx tsx scripts, plus an API key and secret with trading permissions.
- Production orders and withdrawals require explicit confirmation and pre-approved destinations; treat that as the safety floor, not a ceiling.

## Related

- [Binance Skills Hub - Crypto Trading Skills Setup](/hermes/skills/catalog/binance-skills-hub-setup)
- [BingX API Skills - Crypto Exchange Trading Setup](/hermes/skills/catalog/bingx-api-skills-setup)
- [Gate Skills - Crypto Exchange & DEX Agent Suite Setup](/hermes/skills/catalog/gate-skills-setup)
- [CCXT Skills - Unified Crypto Exchange API Setup](/hermes/skills/catalog/ccxt-setup)
- [Skills Catalog](/hermes/skills/catalog)
- [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the quote-then-confirm flow on for every trade; it is the primary guard against an unapproved order.
- Store the API key and secret in environment variables only; the scripts read them from there and never from files.
- Leave the kill switch and weekly trading limit configured so an emergency can stop all trading immediately.
- Verify a skill against the crypto-com-app and crypto-com-exchange SKILL.md files before first use, since two of the four listings have no directory of their own.
- Use the UAT sandbox for the Exchange skill until you have confirmed the signing and order shapes behave as expected.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
