---
title: "Zerion AI - Agent Wallet and Trading CLI Setup"
description: "zeriontech/zerion-ai: 1.1K combined installs across 32 listings; a wallet-analysis skill and JSON-first CLI for agent wallets, trading and signing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/zeriontech-zerion-ai-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "crypto", "wallets", "defi"]
---

# Zerion AI - Setup Guide

**Source:** [zeriontech/zerion-ai](https://www.skills.sh/zeriontech/zerion-ai) via skills.sh - 1.1K combined installs across 32 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 72 stars, MIT license, `main` branch, last pushed 2026-11-26, single `skills/zerion/SKILL.md` with nested capability and partner docs plus a Node.js CLI under `cli/`, 195 files.
**Category:** crypto wallet / DeFi (agent wallets, trading, signing, agent tokens and policies)
**Quality Tier:** 🟠 Orange. 20 of 32 sampled skills, 3 scanners each: 33 Pass, 25 Warn, 2 Fail.

zeriontech/zerion-ai is Zerion's AI surface for crypto wallets: a single zerion skill with progressive-disclosure capability docs, a JSON-first CLI, and a hosted MCP server for the Zerion API docs. The CLI handles wallet analysis, on-chain trading, off-chain signing, wallet management, agent tokens and policies, and partner integrations across EVM chains and Solana.

The 32 indexed listings are mostly partner-integration names (0x, Bankr, Li.Fi, Moonpay, Uniswap, Vaults.fyi, Trails, Umbra, Somnia, Monad, Sendai, Yellow) that load on demand from the zerion skill's `partners/` tree. Wallet management and agent-token setup are manual by design; analysis, signing and trading are the parts handed to agents, with a review threshold and read-only wallets that route sensitive transactions to a human in the browser.

## Installation

```bash
npx zerion-cli@latest init
```

This authenticates in the browser and installs the skills into every detected coding agent. Or install the CLI alone with `npm install -g zerion-cli`, then run `zerion setup skills`. For Claude Code: `/plugin marketplace add zeriontech/zerion-ai` then `/plugin install zerion-agent@zerion`. Cursor installs `zerion-agent` from the Cursor Marketplace, Codex via `codex plugin marketplace add zeriontech/zerion-ai`, and Gemini via `gemini extensions install https://github.com/zeriontech/zerion-ai`. The skills CLI works too: `npx skills add zeriontech/zerion-ai`. Requires Node.js 22.12+.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| zerion | 474 | Single entry point for wallet analysis, trading, signing, wallet management and partner integrations. |
| zerion-analyze | 50 | Portfolio, positions, history and PnL analysis (read-only). |
| zerion-wallet | 44 | Create, import, back up and manage agent wallets. |
| zerion-trading | 42 | Swap, bridge and send tokens on-chain. |
| zerion-sign | 42 | Off-chain EIP-191 and EIP-712 message signing. |
| zerion-agent-management | 42 | Agent tokens and policies for autonomous trading. |
| zerion-trails-crosschainswap | 28 | Cross-chain swaps to and from Polygon via the Trails SDK. |
| zerion-trails-deposit | 26 | Bridge plus DeFi vault deposit on Polygon in one intent. |
| zerion-partner-skill-creator | 24 | Contribute a partner integration to the zerion skill. |
| zerion-sendai-ideas | 23 | Crypto idea discovery, validation and DeFi research. |
| zerion-vaultsfyi-watchlist | 21 | Vaults.fyi watchlist integration. |
| zerion-vaultsfyi-risk-monitor | 21 | Vaults.fyi risk monitoring. |
| zerion-umbra-privateTxn | 21 | Private stealth-address transfers. |
| zerion-monad-addresses | 21 | Canonical Monad mainnet contract addresses for policy allowlists. |
| zerion-vaultsfyi-deposit | 20 | Vaults.fyi deposit integration. |
| zerion-lifi-earn | 20 | Cross-chain yield routing via Li.Fi. |
| zerion-bankr | 20 | Twitter/X-native trading bot patterns. |

The remaining 15 indexed listings range from 1 to 19 installs.

## Why This Matters for Hermes Agents

The single-skill progressive-disclosure design matters: one install and one picker entry exposes wallet analysis, trading, signing and every partner, with only the matching capability doc loading into context. That keeps a Hermes agent's context clean while still covering the whole surface.

The manual/automatic split is the safety model. Wallet creation, key export and agent-token issuance are human gestures with passphrases; analysis, signing and trading are the agent's job, scoped by agent policies that say what a token may never do. A review threshold and read-only wallets put a human back in the loop per wallet, so an agent token is never a blank cheque.

JSON-first output on stdout and structured errors on stderr make the CLI scriptable by an agent without parsing prose, and the hosted MCP docs server means endpoint reference is reachable without leaving the editor.

## Usage

| You say | What happens |
|---|---|
| "Analyze vitalik.eth's portfolio" | Loads zerion and runs read-only portfolio, positions and history. |
| "Swap 100 USDC to ETH on Base" | Runs the swap through the signing route after the API key and agent token are set. |
| "Ask me before anything over $500" | Sets a review threshold so sell-side trades above it hand off to the web app. |
| "Create an agent token for bot-1" | Staged by hand; the CLI mints a scoped trading credential with a policy. |
| "Sign the EIP-712 message in typed.json" | Loads zerion and signs typed data with the named wallet. |
| "Bridge 50 USDC from Arbitrum to Optimism" | Runs the bridge, optionally with --cheapest or --fast routing. |
| "Track my Ledger address as cold" | Adds a read-only wallet so all signing hands off to the browser. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/zeriontech/zerion-ai/main/skills/zerion/SKILL.md | head -12
```

After installing, confirm the CLI works with `zerion --help`, then list supported chains with `zerion chains` and read `skills/zerion/capabilities/` to see which capability docs load for your task.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| zerion | Pass | Warn | Fail |
| zerion-analyze | Pass | Pass | Warn |
| zerion-wallet | Pass | Pass | Warn |
| zerion-trading | Pass | Pass | Warn |
| zerion-sign | Pass | Pass | Warn |
| zerion-agent-management | Pass | Pass | Warn |
| zerion-trails-crosschainswap | Pass | Warn | Warn |
| zerion-trails-deposit | Pass | Warn | Fail |
| zerion-partner-skill-creator | Pass | Pass | Warn |
| zerion-sendai-ideas | Pass | Pass | Warn |
| zerion-vaultsfyi-watchlist | Pass | Pass | Warn |
| zerion-vaultsfyi-risk-monitor | Pass | Pass | Warn |
| zerion-umbra-privateTxn | Pass | Warn | Warn |
| zerion-monad-addresses | Pass | Pass | Warn |
| zerion-vaultsfyi-deposit | Pass | Warn | Warn |
| zerion-lifi-earn | Pass | Warn | Warn |
| zerion-bankr | Pass | Warn | Warn |
| zerion-vaultsfyi-yield-optimizer | Pass | Pass | Warn |
| zerion-vaultsfyi-strategist | Pass | Pass | Warn |
| zerion-vaultsfyi-market-intel | Pass | Pass | Warn |

The sample covers 20 of 32 indexed listings. Two listings carry a Snyk Fail (zerion and zerion-trails-deposit), seven carry a Socket Warn, and the rest are Snyk Warn; the Gen Agent Trust Hub passes across the board. The CLI manages spending credentials, so treat agent tokens like API keys with spending power and scope them with policies; re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 1,123 combined installs across 32 indexed listings; 72 GitHub stars; MIT license; last pushed 2026-11-26. Counts drift over time.
- The CLI is an Alpha Preview; commands, flags and output formats may change or be removed without notice, so do not depend on current behavior in production workflows.
- Most indexed listings are partner-integration names with no separate skill directory; they load on demand from the single zerion skill's partners/ tree.
- Agent tokens are spending credentials; the policy model (chains, expiry, transfer and approval gates, allowlists) is the mitigation, not a replacement for review thresholds.
- Several tail listings (for example zerion-0x, wallet-analysis, somnia-blockchain, chains, wallet-trading, somnia-reactivity, zerion-cli) map to nested capability or partner files and CLI commands rather than their own skill directories.

## Related

- [belt CLI - Cloud Platform Control for Agents](/hermes/skills/catalog/belt-cli-setup)
- [Slack CLI Skill - Agent-Driven Workspace Automation Setup](/hermes/skills/catalog/paymog-slack-cli-setup)
- [Sosumi AI - Apple Docs as Markdown Skill](/hermes/skills/catalog/sosumi-ai-skill-setup)
- [Coinbase Agentic Wallet - USDC Payments Skill](/hermes/skills/catalog/coinbase-agentic-wallet-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `zerion init` once to install the CLI, authenticate in the browser and install skills into every detected agent in one shot.
- Treat agent tokens like API keys with spending power; attach a policy that scopes chains, expiry and transfer/approval gates.
- Add read-only wallets or set a review threshold for any wallet you do not want auto-signed.
- Use `--json` (the default) and read structured errors on stderr when scripting; every command also supports `--help`.
- Set ZERION_API_KEY, or use x402/MPP pay-per-call for analytics commands when you do not want a full API key.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
