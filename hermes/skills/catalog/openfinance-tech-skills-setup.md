---
title: "OpenFinance Skills - Onchain Trading Agent Setup"
description: "openfinance-tech/skills: 0.7K combined installs across 14 listings; playbooks teaching agents to trade Hyperliquid, Polymarket and Solana memecoins."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/openfinance-tech-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "onchain trading", "crypto", "Polymarket"]
---

# OpenFinance Skills - Setup Guide

**Source:** [openfinance-tech/skills](https://www.skills.sh/openfinance-tech/skills) via skills.sh - 0.7K combined installs across 14 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 4 stars, MIT license, `main` branch, last pushed 2026-12-17, skills under `skills/<skill>/SKILL.md`, 15 files.
**Category:** Onchain trading (Hyperliquid, Polymarket, Solana memecoins and onchain markets)
**Quality Tier:** 🟠 Orange. 14 of 14 sampled skills, 3 scanners each: 26 Pass, 15 Warn, 1 Fail.

OpenFinance Skills (openfinance-tech/skills) are curated playbooks that teach AI agents to research and trade on OpenFinance: Hyperliquid perps and spot, Polymarket, Solana memecoins, onchain stocks and forex, and transfers between the user's own wallets. Skills lead with the actual API routes (/agent/...) and WebSocket channels, so they work whether you integrate through direct HTTP, an SDK, or the hosted MCP server.

The 14 indexed listings map to 9 in-tree skills (openfin-setup, openfin-troubleshooting, openfin-polymarket, openfin-hyperliquid, openfin-relay, openfin-onchain, openfin-launchpad, openfin-pons, openfin-onramp) plus 5 skills.sh-only names with no directory in the current tree. Each transactional skill ships an explicit safety contract: read-only quote first, full disclosure of amounts and fees, and per-write user confirmation.

## Installation

```bash
npx skills add openfinance-tech/skills -y
```

Project-level is the recommended default; add `-g` for global or `-a claude-code` for a single agent. For Claude, ChatGPT, Grok and other MCP clients, also add the hosted server and sign in:

```text
https://api.openfinance.tech/agent/mcp
```

You need an OpenFinance account (wallets are created for you) and an API key that starts with `open_`, kept in the `OPENFINANCE_API_KEY` environment variable. There is nothing to host; start with openfin-setup, which checks the key before any other skill runs.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| openfin-polymarket | 89 | Research, price, trade, deposit and withdraw on Polymarket, resolving the deposit-wallet address first. |
| openfin-hyperliquid | 88 | Hyperliquid perps and spot trading: orders, leverage, margin, market data and deposits/withdrawals. |
| openfin-troubleshooting | 83 | Map an error signature to the fix for Polymarket, Relay, Hyperliquid, Solana RPC and account setup. |
| openfin-relay | 83 | Cross-chain bridging and swaps between the user's own wallets, with rules for when to use Relay. |
| openfin-setup | 81 | Auth check for the OpenFinance backend: confirm the API key before any other skill runs. |
| openfin-onchain | 74 | Multi-chain token data, same-chain transfers and Solana same-chain swaps via Jupiter. |
| openfin-onramp | 71 | Fiat to crypto onramp through Moonpay or Onramp.money, smart-routed by currency. |
| openfin-launchpad | 36 | Launch and trade Solana tokens on the Meteora dynamic bonding curve. |
| openfin-pons | 26 | Launch tokens on Robinhood Chain paired against ETH or tokenized stocks. |
| relay-bridging | 6 | No counterpart in the current skills/ tree; skills.sh-only listing. |
| openfinance-troubleshooting | 5 | No counterpart in the current skills/ tree; skills.sh-only listing. |
| openfinance-setup | 5 | No counterpart in the current skills/ tree; skills.sh-only listing. |
| polymarket | 5 | No counterpart in the current skills/ tree; skills.sh-only listing. |
| hyperliquid-perps | 5 | No counterpart in the current skills/ tree; skills.sh-only listing. |

No indexed listings fall below the threshold; all 14 appear above.

## Why This Matters for Hermes Agents

These skills are a complete, safety-first map of a live trading API, with every route spelled out and the routing rules (which endpoint handles which trade) written into the skills themselves. That is exactly the grounding an agent needs before it is allowed to move real funds.

The safety model is the standout: every transactional skill requires a read-only quote first, discloses amounts, chains and fees, and gets explicit per-write confirmation. The OpenFinance server also refuses any send, bridge, swap or withdrawal whose destination is not one of the caller's own wallets, which caps the blast radius of a bad agent decision.

For builders, the per-skill routing rules are a transferable pattern: openfin-onchain handles same-chain transfers, openfin-relay handles cross-chain and EVM swaps, and Jupiter handles Solana same-chain swaps, so the agent never has to reason from scratch about which tool to use.

The index-vs-tree drift is a useful caution: five listing names have no directory in the current tree, so anyone wiring these skills should trust the tree, not the install index.

## Usage

| You say | What happens |
|---|---|
| "Set up OpenFinance" | Loads openfin-setup to confirm the API key before any trading skill runs. |
| "Buy a Polymarket position on this event" | Loads openfin-polymarket, resolves the deposit wallet, quotes, then trades. |
| "Trade ETH perps on Hyperliquid" | Loads openfin-hyperliquid for order, leverage and margin handling. |
| "Bridge USDC to Solana" | Loads openfin-relay to quote and execute the cross-chain move. |
| "Swap SOL for BONK" | Loads openfin-onchain for a Jupiter same-chain swap. |
| "Launch a memecoin on Solana" | Loads openfin-launchpad for a DBC launch on the bonding curve. |
| "I hit a Blockhash not found error" | Loads openfin-troubleshooting to map the signature to the fix. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/openfinance-tech/skills/main/skills/openfin-setup/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/openfinance-tech/skills/main/skills/openfin-polymarket/SKILL.md | head -12
```

After installing, load openfin-setup and confirm the key resolves via GET /agent/wallets before attempting any trading skill.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| openfin-polymarket | Pass | Pass | Warn |
| openfin-hyperliquid | Pass | Pass | Fail |
| openfin-troubleshooting | Pass | Pass | Pass |
| openfin-relay | Pass | Pass | Warn |
| openfin-setup | Pass | Pass | Pass |
| openfin-onchain | Pass | Pass | Warn |
| openfin-onramp | Pass | Pass | Warn |
| openfin-launchpad | Pass | Pass | Warn |
| openfin-pons | Pass | Warn | Warn |
| relay-bridging | Pass | Warn | Warn |
| openfinance-troubleshooting | Pass | Pass | Warn |
| openfinance-setup | Pass | Pass | Warn |
| polymarket | Pass | Warn | Warn |
| hyperliquid-perps | Pass | Warn | Warn |

The sample covers all 14 indexed listings. Every skill passes Gen Agent Trust Hub; the flags are Socket- or Snyk-only, with 1 Fail (openfin-hyperliquid) and 15 Warn. The README states the registry auditors flag the trading skills as MEDIUM-risk because they can move funds, which is the point; re-check the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 657 combined installs across 14 indexed listings; 4 GitHub stars; MIT; last pushed 2026-12-17. Counts drift over time.
- Five listing names (relay-bridging, openfinance-troubleshooting, openfinance-setup, polymarket, hyperliquid-perps) have no directory in the current skills/ tree; the README documents only the 9 openfin-* skills.
- These skills sign real on-chain transactions on a user's wallet through OpenFinance, so they can move funds; treat the MEDIUM-risk flags seriously.
- Data calls (token search, prices, balances) are metered lookups after a free daily allowance, so an agent should avoid re-pricing what it already fetched.
- The repo contains only markdown; no secrets, scripts or binaries, and network calls happen from the agent and OpenFinance's servers, not from anything installed by npx skills add.

## Related

- [GitNexus - Code Intelligence Engine Skills Setup](/hermes/skills/catalog/abhigyanpatwari-gitnexus-setup)
- [AgentMail Skills - Agent Email Inbox Setup](/hermes/skills/catalog/agentmail-skills-setup)
- [ImageKit Developer Skills - MCP and Agent Skills Setup](/hermes/skills/catalog/imagekit-developer-skills-setup)
- [Teable Agent Skills - AI Spreadsheet Operations Setup](/hermes/skills/catalog/teable-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always run openfin-setup first so a missing or malformed API key fails before any trade is attempted.
- Trust the tree, not the install index: the 5 skills.sh-only names have no files behind them.
- Keep the routing rules in mind (onchain for same-chain, relay for cross-chain, Jupiter for Solana swaps) to avoid worse pricing or refused calls.
- Present Hyperliquid spot and perp balances as one unified-account figure, not two lines.
- Read openfin-troubleshooting before assuming a bug when a call returns an unexpected status.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
