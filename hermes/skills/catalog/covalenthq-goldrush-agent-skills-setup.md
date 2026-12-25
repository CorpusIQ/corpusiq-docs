---
title: "GoldRush Agent Skills - Blockchain Data Setup"
description: "covalenthq/goldrush-agent-skills: 0.5K combined installs across 7 listings; specification-compliant blockchain API skills for AI agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/covalenthq-goldrush-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "blockchain", "web3 api", "json-rpc", "solana"]
---

# GoldRush Agent Skills - Setup Guide

**Source:** [covalenthq/goldrush-agent-skills](https://www.skills.sh/covalenthq/goldrush-agent-skills) via skills.sh - 0.5K combined installs across 7 indexed listings; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 4 stars, MIT license, `main` branch, last pushed 2026-12-21, one folder per skill (`<name>/SKILL.md` with a `references/` directory), 31 files.
**Category:** Blockchain data APIs (REST, JSON-RPC, CLI, streaming) for AI agents
**Quality Tier:** 🟠 Orange. 7 of 7 sampled skills, 3 scanners each: 13 Pass, 7 Warn, 1 Fail.

GoldRush Agent Skills embed specification-compliant blockchain API documentation directly into an agent's context, so it makes correct calls on the first try instead of working from stale training data. The skills cover the Foundational REST API, JSON-RPC, the Hyperliquid data layer, Solana, the CLI and pay-per-request x402, and run in Claude Code, OpenClaw, Cursor, Windsurf, Cline and any agent that supports SKILL.md.

skills.sh indexes 7 listings. Six map to folders in the repo; goldrush-streaming-api carries installs but has no counterpart in the current tree, and the README does not document it.

## Installation

The README ships no `npx skills add` line, so the skills.sh listing command is:

```bash
npx skills add covalenthq/goldrush-agent-skills
```

The README's own install step is manual: copy the relevant skill folder into your agent's skills directory. Each skill has a `SKILL.md` entry point plus a `references/` directory with detailed docs. Sign up at goldrush.dev for an API key, then run the CLI:

```bash
npx @covalenthq/goldrush-cli auth
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| goldrush-foundational-api | 131 | REST API for historical and near-real-time blockchain data across 100+ chains: balances, transactions, NFTs, prices. |
| goldrush-cli | 120 | Terminal-first blockchain data tool with MCP support, for one-off wallet, gas and token lookups. |
| goldrush-streaming-api | 109 | Indexed listing with no counterpart in the current repo tree; the README and skill files do not document it. |
| goldrush-x402 | 102 | Pay-per-request blockchain data via the x402 protocol: no API key, no signup, just a funded wallet. |
| goldrush-solana | 6 | SPL token balances for Solana wallets via REST. |
| goldrush-json-rpc | 6 | Multi-chain EVM and Solana JSON-RPC with archive depth and an analytics-driven upstream router. |
| goldrush-hyperliquid | 6 | Complete data layer for Hyperliquid (HyperCore + HIP-3 + HyperEVM) with wire-compatible Info API and WebSocket. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

An agent that calls a blockchain API from memory will hallucinate endpoints, drop required parameters and burn credits on bad requests. These skills put the exact routing logic, endpoint details and workflow patterns into context, so the agent makes correct calls on the first try without web scraping or a RAG pipeline.

For builders, the suite maps cleanly to use case: the Foundational API for historical and portfolio data, JSON-RPC for raw archive traces, Hyperliquid for order books, Solana for SPL balances, the CLI for ad-hoc terminal lookups and x402 for autonomous agents that pay per request without an API key. The same GOLDRUSH_API_KEY authenticates every product.

## Usage

| You say | What happens |
|---|---|
| "Get the token balances for vitalik.eth" | Loads goldrush-foundational-api and queries balances via REST. |
| "Check this wallet's balance from the terminal" | Loads goldrush-cli and runs a one-off CLI query. |
| "Migrate my dApp off Infura" | Loads goldrush-json-rpc and routes calls through archive EVM JSON-RPC. |
| "Subscribe to Hyperliquid order books" | Loads goldrush-hyperliquid and uses the wire-compatible WebSocket. |
| "Get SPL token balances for this Solana wallet" | Loads goldrush-solana and queries Solana REST. |
| "Let my agent pay per request with no API key" | Loads goldrush-x402 and uses a funded wallet via the x402 protocol. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/covalenthq/goldrush-agent-skills/main/goldrush-foundational-api/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/covalenthq/goldrush-agent-skills/main/goldrush-cli/SKILL.md | head -8
```

After installing, check the skill folder is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| goldrush-foundational-api | Pass | Pass | Warn |
| goldrush-cli | Pass | Pass | Warn |
| goldrush-streaming-api | Pass | Pass | Warn |
| goldrush-x402 | Pass | Warn | Warn |
| goldrush-solana | Pass | Pass | Warn |
| goldrush-json-rpc | Pass | Pass | Fail |
| goldrush-hyperliquid | Pass | Pass | Warn |

The sample covers all 7 indexed listings, with 13 Pass, 7 Warn and 1 Fail across the three scanners. The single Fail lands in goldrush-json-rpc (Snyk); the other six skills carry Snyk Warns, with goldrush-x402 also Warn in Socket.

## Limitations

- Snapshot data, verified 2026-12-25: 480 combined installs across 7 indexed listings; 4 GitHub stars; MIT; last pushed 2026-12-21. Counts drift over time.
- goldrush-streaming-api is indexed by skills.sh but has no matching folder in the current repo tree, and the README does not document it.
- The README install step is a manual folder copy; there is no `npx skills add` line of its own.
- Most skills need a GOLDRUSH_API_KEY from goldrush.dev, and x402 needs a funded wallet.
- The repo is small and early: 4 stars and low install counts, so treat it as young rather than battle-tested.

## Related

- [Notion CLI - Full Notion API from the Terminal Setup](/hermes/skills/catalog/4ier-notion-cli-setup)
- [Alchemy Skills - Blockchain API and MCP Setup](/hermes/skills/catalog/alchemy-skills-setup)
- [Apifox CLI Skills - API Design and Test Automation Setup](/hermes/skills/catalog/apifox-cli-skills-setup)
- [AutoCLI Skill - Social and Web CLI Automation](/hermes/skills/catalog/autocli-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pick the skill by use case: Foundational API for portfolio data, JSON-RPC for raw traces, Hyperliquid for order books.
- Authenticate the CLI once with `npx @covalenthq/goldrush-cli auth`; the same API key works across all GoldRush products.
- Confirm goldrush-streaming-api exists in the tree before relying on it; it may have moved or been removed.
- Use x402 when the agent must pay per request without storing an API key.
- Read a skill's `references/` directory only when a task needs depth; the SKILL.md entry point stays lean.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
