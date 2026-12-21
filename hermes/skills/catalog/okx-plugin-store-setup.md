---
title: "OKX Plugin Store - DeFi & Trading Agent Skills Setup"
description: "okx/plugin-store: 4.9K combined installs across 93 listings; DeFi, trading and Web3 agent plugins for Claude Code, Cursor and OpenClaw."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/okx-plugin-store-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "defi", "crypto", "trading", "web3"]
---

# OKX Plugin Store - Setup Guide

**Source:** [okx/plugin-store](https://www.skills.sh/okx/plugin-store) via skills.sh - 4.9K combined installs across 93 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 12 stars, MIT license, `main` branch, last pushed 2026-11-24, 93 indexed listings under `skills/<name>/SKILL.md` with Rust plugin CLIs and Python bots (1,230 files).
**Category:** DeFi, crypto trading and Web3 agent plugins
**Quality Tier:** 🟠 Orange. 20 of 93 sampled skills, 3 scanners each: 20 Pass, 37 Warn, 3 Fail.

OKX Plugin Store is a curated marketplace of agent plugins for DeFi, trading and Web3, published by OKX and targeting Claude Code, Cursor and OpenClaw. The flagship `plugin-store` skill is the entry point: it answers strategy, plugin, capability and DApp discovery questions, then installs, uninstalls, lists, searches and updates the individual plugins.

The rest of the catalog splits into two families. Rust-based protocol plugins wrap a single DeFi protocol with command-line operations (Aave, Compound, Pendle, PancakeSwap, Hyperliquid, Polymarket, Morpho and more), while Python-based bots automate a strategy end to end (meme-trench-scanner, smart-money-signal-copy-trade, top-rank-tokens-sniper, starter-coach). Several listings are aliases of the protocol plugins rather than separate skills, and a few carry spaces in their names, which is why the index count reads higher than the plugin directory count.

## Installation

The README installs the Plugin Store skill first, then individual plugins on demand:

```bash
npx skills add okx/plugin-store --skill plugin-store
npx skills add okx/plugin-store --skill <plugin-name>
```

Supported platforms are Claude Code, Cursor and OpenClaw. Each plugin ships a SKILL.md plus a Rust or Python runtime; the store publishes the full source of every curated plugin for reference.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| polymarket-plugin | 520 | Trade Polymarket prediction markets: buy or sell outcome tokens, check positions, list markets, manage orders, redeem winners and deposit on Polygon. |
| plugin-store | 505 | Main on-chain DeFi skill for strategy, plugin, capability and DApp discovery, plus plugin install, uninstall, list and search. |
| hyperliquid-plugin | 375 | Trade perps and spot on Hyperliquid DEX, deposit and withdraw from Arbitrum, and move funds between perp and spot accounts. |
| aave-v3-plugin | 160 | Supply, borrow and repay on Aave V3, and check health factor, positions and interest rates, e-mode and collateral. |
| uniswap-ai | 140 | AI-assisted Uniswap developer tools across V2, V3 and V4: trading, hooks, drivers and on-chain analysis. |
| starter-coach | 124 | Conversational 6-step coach that builds an automated OKX DEX spot-trading bot, from onboarding through paper trading to going live. |
| meme-trench-scanner | 120 | Automated meme-token scanner and trader with TEE-signed agentic wallet, 11 Solana launchpads and crash detection. |
| pump-fun-plugin | 112 | Buy and sell pump.fun tokens on Solana bonding curves and check prices and bonding progress. |
| smart-money-signal-copy-trade | 100 | Copy-trading bot that follows smart-money and whale signals with cost-aware take profit and dev/bundler safety filters. |
| pancakeswap-v3-plugin | 94 | Swap tokens and manage liquidity on PancakeSwap V3 across Ethereum, BNB Chain, Base, Arbitrum and Linea. |
| raydium-plugin | 91 | Swap tokens and query prices and pool info on the Raydium AMM on Solana. |
| macro-intelligence | 91 | Unified macro feed that reads seven sources, classifies events, scores sentiment and exposes signals over HTTP. |
| top-rank-tokens-sniper | 75 | Snipes newly listed tokens off the OKX leaderboard through slot-guard, safety and holder-risk filters with a 6-layer exit system. |
| pendle-plugin | 75 | Buy and sell PT and YT yield tokens on Pendle, provide AMM liquidity, and mint or redeem PT+YT pairs. |
| meteora-plugin | 74 | Meteora DLMM plugin for Solana: search pools, get swap quotes, view positions, swap and manage liquidity. |
| morpho-plugin | 69 | Supply, borrow and earn yield on Morpho lending markets and MetaMorpho vaults. |

The remaining 77 indexed listings range from 7 to 68 installs.

## Why This Matters for Hermes Agents

On-chain work is repetitive and multi-step, and the failure modes are financial rather than cosmetic. A plugin that wraps a protocol turns "supply collateral, check the health factor, repay on time" into typed commands instead of improvised Web3 calls, and a bot plugin encodes a whole strategy with its risk filters so the agent does not reinvent exit logic under pressure.

The discovery problem is real too: dozens of protocols each have their own SDK, addresses and quirks, and an agent cannot hold all of them. The plugin-store skill is a router that answers "what can I do on-chain" and "which plugin does X", then installs only what is needed, which keeps the context budget down.

The two-tier design matters for builders. Rust protocol plugins are thin, deterministic wrappers you can audit quickly, while the Python bots (scanners, snipers, copy-traders) are full strategies with dashboards. Mixing the two in one catalog means a single install command covers both "give me a safe Aave wrapper" and "run this meme scanner".

## Usage

| You say | What happens |
|---|---|
| "What yield strategies are available on-chain?" | plugin-store lists DeFi yield strategies and the plugins that implement them. |
| "Help me trade on Hyperliquid" | hyperliquid-plugin exposes perps and spot trading, Arbitrum deposits and account transfers. |
| "Buy YES tokens on this Polymarket market" | polymarket-plugin buys outcome tokens, checks positions and lists markets on Polygon. |
| "Build me a spot-trading bot for OKX DEX" | starter-coach runs a 6-step onboarding that emits a validated JSON strategy spec. |
| "Scan for new meme tokens on Solana" | meme-trench-scanner watches 11 launchpads and auto-trades through safety filters. |
| "Find copy-trade targets from whales" | smart-money-signal-copy-trade follows smart-money signals with take profit and risk controls. |

## Verification

Confirm the two core skills exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/okx/plugin-store/main/skills/plugin-store/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/okx/plugin-store/main/skills/polymarket-plugin/SKILL.md | head -12
```

Each plugin directory also carries a SUMMARY.md and, for the Rust plugins, a `src/` tree you can read before trusting it with keys or funds.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| polymarket-plugin | Pass | Warn | Warn |
| plugin-store | Pass | Warn | Warn |
| hyperliquid-plugin | Pass | Warn | Warn |
| aave-v3-plugin | Pass | Warn | Warn |
| uniswap-ai | Pass | Warn | Fail |
| starter-coach | Fail | Warn | Fail |
| meme-trench-scanner | Pass | Warn | Warn |
| pump-fun-plugin | Pass | Warn | Warn |
| smart-money-signal-copy-trade | Pass | Warn | Warn |
| pancakeswap-v3-plugin | Pass | Warn | Warn |
| raydium-plugin | Pass | Warn | Warn |
| macro-intelligence | Pass | Pass | Warn |
| top-rank-tokens-sniper | Pass | Warn | Warn |
| pendle-plugin | Pass | Warn | Warn |
| meteora-plugin | Pass | Warn | Warn |
| morpho-plugin | Pass | Warn | Warn |
| wallet-tracker-mcap | Pass | Warn | Warn |
| okx-buildx-hackathon-agent-track | Pass | Warn | Warn |
| orca-plugin | Pass | Warn | Warn |
| pancakeswap-clmm-plugin | Pass | Warn | Warn |

The sample covers 20 of 93 indexed listings. Every skill passes the Gen Agent Trust Hub except starter-coach, which fails it and Snyk; uniswap-ai fails Snyk, and Socket warns on all but macro-intelligence. These plugins sign transactions and move real funds, so read the security pages and the plugin source before production use.

## Limitations

- Snapshot data, verified 2026-12-21: 4,873 combined installs across 93 indexed listings; 12 GitHub stars; MIT license; last pushed 2026-11-24. Counts drift over time.
- The install index outruns the plugin directory tree: many listings are aliases of the protocol plugins (morpho, meteora, curve, raydium, lido, etherfi), and a few carry spaces in their names (Aerodrome Slipstream, SushiSwap V3, Aerodrome AMM, QuickSwap V3 DEX).
- GitHub reports an MIT license while the README footer says Apache-2.0; confirm the actual LICENSE file before redistributing.
- These are real-money trading skills: three sampled skills carry a Fail verdict, and the bots execute trades autonomously once configured.

## Related

- [Coinbase Agentic Wallet - USDC Payments Skill](/hermes/skills/catalog/coinbase-agentic-wallet-setup)
- [Gate Skills - Crypto Exchange & DEX Agent Suite Setup](/hermes/skills/catalog/gate-skills-setup)
- [Polymarket Agent Skills - Web3 Prediction Market Setup](/hermes/skills/catalog/polymarket-agent-skills-setup)
- [GitNexus - Code Intelligence Engine Skills Setup](/hermes/skills/catalog/abhigyanpatwari-gitnexus-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install plugin-store first, then pull individual plugins with `npx skills add okx/plugin-store --skill <plugin-name>`.
- Rust plugins are thin wrappers; read their `src/commands/` to see exactly what each command does before wiring a wallet.
- Run starter-coach in paper-trade mode and study its emitted JSON strategy spec before going live.
- Several Python bots ship a local web dashboard; open it only on localhost and never expose it publicly.
- The store publishes full source for every curated plugin, so treat the repo as the audit trail for anything you install.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
