---
title: "PancakeSwap AI Skills - DeFi Integration Setup"
description: "pancakeswap/pancakeswap-ai: 1.3K combined installs across 8 listings; swap, liquidity and farming planning skills plus PCS Hub integration."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pancakeswap-pancakeswap-ai-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "defi", "pancakeswap", "swaps"]
---

# PancakeSwap AI Skills - Setup Guide

**Source:** [pancakeswap/pancakeswap-ai](https://www.skills.sh/pancakeswap/pancakeswap-ai) via skills.sh - 1.3K combined installs across 8 indexed listings; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 53 stars, no LICENSE file, `main` branch, last pushed 2026-12-24, skills under `packages/plugins/<plugin>/skills/<name>/SKILL.md` with shared reference scripts, 126 files.
**Category:** DeFi agent tools for the PancakeSwap ecosystem (swap, liquidity and farming planning, fee collection, reward harvesting and PCS Hub integration)
**Quality Tier:** 🟠 Orange. 8 of 8 sampled skills, 3 scanners each: 13 Pass, 10 Warn, 1 Fail.

pancakeswap/pancakeswap-ai is the official PancakeSwap tool suite for developers and AI agents integrating the PancakeSwap ecosystem. The eight skills are grouped under three Claude Code plugins: pancakeswap-driver (swap and liquidity planning, fee collection), pancakeswap-farming (farming and harvesting) and pancakeswap-hub (PCS Hub integration). The suite ships skill definitions, plugin manifests, evals and shared reference scripts that fetch prices, pool APR, positions and farm data.

The execution model favors a plan-then-confirm flow: a skill like swap-planner discovers tokens, verifies contracts and generates a deep link for UI confirmation, so the agent plans the swap and the user approves it in the interface. Autonomous execution is available but opt-in. Supported chains include BNB Smart Chain, Ethereum, Arbitrum, Base, zkSync Era, Linea, opBNB and Monad.

## Installation

The README documents a Claude Code plugin flow and carries no `npx skills add` line; the skills.sh listing command is `npx skills add pancakeswap/pancakeswap-ai`:

```bash
/plugin marketplace add pancakeswap/pancakeswap-ai
/plugin install pancakeswap-driver
/plugin install pancakeswap-farming
```

For local development, clone the repository and install dependencies (Node.js >= 22.x and npm >= 11.7.0 required):

```bash
git clone https://github.com/pancakeswap/pancakeswap-ai.git
cd pancakeswap-ai
npm install
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| farming-planner | 180 | Plan yield farming and CAKE staking, stake or unstake LP, and fetch farm APR and syrup pool data. |
| swap-planner | 179 | Discover tokens, verify contracts, fetch prices and generate swap deep links without writing code. |
| liquidity-planner | 174 | Plan LP positions (V2, V3, StableSwap), assess pools and generate liquidity deep links. |
| collect-fees | 160 | Check and collect LP fees from PancakeSwap V3 and Infinity (v4) positions. |
| swap-integration | 157 | Integrate PancakeSwap swaps into applications with the smart router and Universal Router SDK. |
| hub-swap-planner | 150 | Plan swaps through PCS Hub and generate a channel-specific handoff link. |
| hub-api-integration | 149 | Integrate PCS Hub quote and swap functionality into an external frontend or distribution channel. |
| harvest-rewards | 149 | Harvest pending CAKE and partner-token rewards from PancakeSwap farming positions. |

No indexed listings fall below the table cutoff; all 8 appear above.

## Why This Matters for Hermes Agents

DeFi integration is dense with sharp edges: wrong pool, wrong slippage, a v2 route where v3 was intended, or fees left uncollected. This suite turns each of those into a scoped skill with an eval suite behind it, so a Hermes agent routes the request to a plan step that returns a deep link instead of immediately signing a transaction. That plan-then-confirm default is the key safety property for builders wiring an agent into real value.

The eval structure is the other signal: every planning skill carries promptfoo cases and rubrics (correctness, completeness, security pitfalls), and the README enforces an 85 percent pass bar on PRs. For a Hermes agent, that means the skills encode checked behavior rather than just prose, and the supported-chain matrix tells the agent up front which routes exist on which chain.

## Usage

| You say | What happens |
|---|---|
| "Swap 0.1 BNB for USDT on PancakeSwap" | Loads swap-planner, discovers the token, fetches the price and returns a swap deep link for confirmation. |
| "How do I earn yield on my two tokens?" | Loads liquidity-planner and plans an LP position with a liquidity deep link. |
| "Stake my CAKE" | Loads farming-planner and plans the staking or syrup pool step with a deep link. |
| "How much are my LP fees?" | Loads collect-fees and checks V3 and Infinity positions for pending and uncollected fees. |
| "Add a swap widget to my site" | Loads swap-integration and generates integration guidance with the smart router SDK. |
| "Harvest my pending rewards" | Loads harvest-rewards and lists pending CAKE and partner-token rewards. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/pancakeswap/pancakeswap-ai/main/packages/plugins/pancakeswap-driver/skills/swap-planner/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/pancakeswap/pancakeswap-ai/main/packages/plugins/pancakeswap-farming/skills/farming-planner/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| farming-planner | Fail | Warn | Warn |
| swap-planner | Pass | Pass | Warn |
| liquidity-planner | Pass | Pass | Warn |
| collect-fees | Pass | Pass | Warn |
| swap-integration | Pass | Warn | Warn |
| hub-swap-planner | Pass | Warn | Warn |
| hub-api-integration | Pass | Pass | Pass |
| harvest-rewards | Pass | Pass | Warn |

The sample covers all 8 indexed listings, with 13 Pass, 10 Warn and 1 Fail across the three scanners. The single Fail cell is farming-planner under Gen Agent Trust Hub, with Warn cells elsewhere on farming-planner and on swap-integration and hub-swap-planner under Socket.

## Limitations

- Snapshot data, verified 2026-12-30: 1,298 combined installs across 8 indexed listings; 53 GitHub stars; no LICENSE file; last pushed 2026-12-24. Counts drift over time.
- The README claims an MIT license, but no LICENSE file appears in the current repository tree, so treat licensing as unverified.
- Skills live under packages/plugins/<plugin>/skills, not a flat skills directory, so listing names do not map one-to-one to a single folder.
- Deep links hand swaps to a UI for confirmation; autonomous execution is opt-in, not the default.
- Local development requires Node.js >= 22.x and npm >= 11.7.0, and evals need an Anthropic API key.

## Related

- [Uniswap AI - DeFi Integration Skills Setup](/hermes/skills/catalog/uniswap-ai-skills-setup)
- [Alchemy Skills - Blockchain API and MCP Setup](/hermes/skills/catalog/alchemy-skills-setup)
- [DefiLlama Skills - DeFi Analytics Setup](/hermes/skills/catalog/defillama-skills-setup)
- [Bankr Skills - DeFi and Onchain Agent Toolkit](/hermes/skills/catalog/bankrbot-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for the deep link first and confirm in the UI before enabling autonomous execution.
- Pick the plugin per task: driver for swaps and liquidity, farming for yield, hub for partner integrations.
- Grab free BSC testnet BNB from the faucet at testnet.bnbchain.org when testing swap behavior.
- Treat farming-planner with extra care, since it carries the suite's only Fail verdict.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
