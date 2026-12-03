---
title: "Kukapay Crypto Skills - Blockchain Operations Setup"
description: "kukapay/crypto-skills: 3.1K combined installs across 6 indexed listings, cryptocurrency and blockchain operation skills for AI agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/crypto-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "crypto", "blockchain", "defi"]
---

# Kukapay Crypto Skills - Setup Guide

**Source:** [kukapay/crypto-skills](https://www.skills.sh/kukapay/crypto-skills) via skills.sh - 3.1K combined installs across 6 indexed listings

**GitHub:** [kukapay/crypto-skills](https://github.com/kukapay/crypto-skills), 41 stars, MIT license, branch main, last pushed 2026-05-04, not archived. Skills ship under skills/<name>/SKILL.md with reference docs and helper scripts.

**Category:** Cryptocurrency - blockchain operations, trading, DeFi and token tooling

**Quality Tier:** 🟠 Orange. 6 of 6 skills sampled: 7 Pass, 9 Warn, 2 Fail verdicts across the three scanners.

kukapay/crypto-skills is a collection of six specialized agent skills for cryptocurrency and blockchain operations, installed through the skills CLI. It covers reading EVM chain state and sending transactions with Foundry's cast, aggregating news sentiment, scouting trending meme coins, generating trading strategies from Binance data, deploying ERC20 tokens, and comparing DeFi yield across protocols.

Each skill pairs a SKILL.md with reference docs and helper scripts (Python and shell) for the heavy lifting, so an agent has both the playbook and the runnable tooling. Several of the skills perform financial and blockchain actions such as sending transactions and minting tokens, so the security posture matters more than usual.

## Installation

```bash
npx skills add kukapay/crypto-skills
```

Install a single skill:

```bash
npx skills add kukapay/crypto-skills --skill "evm-swiss-knife"
```

This downloads and configures the crypto skills for the agent. The EVM and token skills need Foundry (forge and cast) on the machine.

## What It Provides

skills.sh publishes per-skill install counts for all 6 indexed listings, shown below.

| Skill | Installs | Use For |
|---|---|---|
| trading-strategist | 1,119 | Trading strategies from Binance data, technical indicators and sentiment |
| market-sentiment | 807 | Aggregate crypto news RSS feeds and score market sentiment |
| meme-scout | 413 | Scout trending meme coins on DexScreener with risk checks |
| evm-swiss-knife | 340 | EVM chain operations via Foundry cast: balances, calls, transactions |
| yield-opportunities | 283 | Find and compare DeFi yield across protocols and chains |
| token-minter | 163 | Generate and deploy custom ERC20 tokens |

All 6 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

This collection is a compact reference for how to package runnable crypto tooling as agent skills. Each skill ships a SKILL.md plus the scripts it needs (a sentiment analyzer, a DeFi yield fetcher, a token contract generator), so the agent reads the procedure and executes the tooling rather than improvising cast or solc commands. The coverage spans the whole lifecycle: read chain state, assess market mood, scout opportunities, build a strategy, deploy a token, and find yield. For a Hermes agent working with a wallet or a trading workflow, that means the risky low-level steps (sending funds, calling contracts, deploying tokens) are wrapped in named procedures with explicit parameters instead of being left to the model. Review the security verdicts first, since two of the six skills carry a Fail verdict and the rest carry Warn cells.

## Usage

| You say | What happens |
|---|---|
| "Give me a trading strategy for ETH" | trading-strategist combines Binance price data, technical indicators and market sentiment into entry and exit points |
| "What is the current market mood" | market-sentiment aggregates RSS news feeds, classifies each article, and scores the overall sentiment from -1 to +1 |
| "What meme coins are trending right now" | meme-scout pulls trending tokens from DexScreener across 5m, 1h, 6h and 24h windows with risk checks |
| "Check this wallet's balance and call this contract" | evm-swiss-knife drives Foundry's cast to read state, call functions and send transactions |
| "Deploy my ERC20 token" | token-minter generates the Solidity contract, sets up the Foundry project and deploys it |
| "Where can I earn yield right now" | yield-opportunities compares staking, lending, farming and aggregators across chains |

## Verification

After install, confirm the skills registered:

```bash
npx skills list
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/kukapay/crypto-skills/main/skills/trading-strategist/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| trading-strategist | Pass | Pass | Warn |
| market-sentiment | Pass | Pass | Warn |
| meme-scout | Fail | Warn | Warn |
| evm-swiss-knife | Fail | Warn | Warn |
| yield-opportunities | Pass | Pass | Warn |
| token-minter | Pass | Warn | Warn |

Two of the six sampled skills carry a Gen Agent Trust Hub Fail (meme-scout and evm-swiss-knife), and every skill carries at least one Warn across the Socket and Snyk scanners. Review the current verdicts on the skills.sh security pages before using these skills for live wallet or transaction work.

## Limitations

- Snapshot data, verified 2026-12-02: 3,125 combined installs across 6 indexed listings; 41 GitHub stars; MIT license; last pushed 2026-05-04. Counts drift over time.
- Two of the six skills (meme-scout, evm-swiss-knife) carry a Gen Agent Trust Hub Fail, and every skill carries at least one Warn.
- Several skills act on live state (sending transactions, deploying tokens, scouting meme coins), so outcomes depend on chain conditions and market data that can be stale or manipulated.
- The EVM and token skills need Foundry (forge and cast); the yield and sentiment skills rely on external APIs and RSS feeds.
- Trading strategies are generated from price data and indicators, not financial advice.

## Related

- [Binance Skills Hub - Crypto Trading Skills Setup](/hermes/skills/catalog/binance-skills-hub-setup)
- [CCXT Skills - Unified Crypto Exchange API Setup](/hermes/skills/catalog/ccxt-setup)
- [Coinos Skills - AiCoin Crypto Trading Suite Setup](/hermes/skills/catalog/coinos-trading-skills-setup)
- [OKX CEX Agent Skills - Exchange Trading Suite Setup](/hermes/skills/catalog/okx-cex-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install individual skills with --skill when you only need one capability, which keeps the agent's context small.
- Keep trading and token operations separate from read-only skills so a Fail-flagged skill is only loaded when its specific action is requested.
- Review the risk-assessment reference shipped with meme-scout and yield-opportunities before acting on a scout or yield result.
- For token and chain work, confirm Foundry is installed and the target network is correct before the agent sends anything.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
