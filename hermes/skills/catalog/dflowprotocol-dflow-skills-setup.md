---
title: "DFlow Skills - Solana Trading Agent Skills Setup"
description: "dflowprotocol/dflow-skills: 0.5K combined installs across 12 listings; Solana trading skills for DFlow swaps, equities and market data."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dflowprotocol-dflow-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "solana", "trading", "defi"]
---

# DFlow Skills - Setup Guide

**Source:** [dflowprotocol/dflow-skills](https://www.skills.sh/dflowprotocol/dflow-skills) via skills.sh - 0.5K combined installs across 12 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-11-12, four skills under skills/<name>/SKILL.md, 7 files.
**Category:** Onchain trading (Solana swaps, tokenized equities, and market data via DFlow)
**Quality Tier:** 🟠 Orange. 12 of 12 sampled skills, 3 scanners each: 26 Pass, 6 Warn, 4 Fail.

DFlow is trading infrastructure for Solana. These agent skills give a coding agent the journey, the decisions to raise with the developer, and a working example for building on DFlow. Parameters, response fields and error codes stay in the DFlow docs, which agents read through a docs MCP.

The README documents four skills: crypto trading, equities trading, crypto market data and sponsored swaps. skills.sh indexes twelve listings, so eight indexed names, including the dflow-kalshi family and dflow-spot-trading, have no matching directory in the current tree.

## Installation

Install the skills with the skills CLI:

```bash
npx skills add DFlowProtocol/dflow-skills
```

The skills point agents to the DFlow docs MCP for reference material, so an agent can look up exact parameters and error codes. Connect it for Claude Code with:

```bash
claude mcp add --transport http DFlow https://pond.dflow.net/mcp
```

The MCP server page has setup steps for Claude, Cursor, VS Code and Windsurf. Without the MCP, agents start from llms.txt. Update with `npx skills update` and list with `npx skills list`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| dflow-spot-trading | 94 | Indexed listing with no counterpart in the current repository tree. |
| dflow-proof-kyc | 85 | Indexed listing with no counterpart in the current repository tree. |
| dflow-platform-fees | 47 | Indexed listing with no counterpart in the current repository tree. |
| dflow-market-data | 44 | Indexed listing with no counterpart in the current repository tree. |
| dflow-kalshi-market-data | 44 | Indexed listing with no counterpart in the current repository tree. |
| dflow-kalshi-trading | 42 | Indexed listing with no counterpart in the current repository tree. |
| dflow-kalshi-portfolio | 42 | Indexed listing with no counterpart in the current repository tree. |
| dflow-kalshi-market-scanner | 42 | Indexed listing with no counterpart in the current repository tree. |
| dflow-crypto-trading | 24 | Swap one SPL token for another on Solana through the DFlow Trading API. |
| dflow-sponsored-swaps | 23 | Build gasless swaps where a sponsor wallet pays transaction fees and token account creation costs. |
| dflow-equities-trading | 23 | Buy or sell tokenized equities (stocks and ETFs) on Solana through the DFlow Trading API. |
| dflow-crypto-market-data | 23 | Build read-only market data feeds for Solana token pairs from DFlow WebSocket streams. |

No indexed listings fall below the threshold; all 12 appear above.

## Why This Matters for Hermes Agents

Trading integrations are high-stakes and detail-heavy: a wrong endpoint, a missing signature or a misinterpreted error code costs real money. These skills package the journey and the decisions an agent should raise with the developer before writing code, which is the right posture for a financial integration.

The docs-MCP split is the notable pattern. Instead of embedding every parameter and error code in the skill, the skills point the agent at a live docs source, so an agent can look up exact values that stay current. That keeps the skills small and the reference material authoritative.

The conventions matter too: examples use @solana/kit 8.0.0 or later, request v1 transactions, and default to developer endpoints that need no API key but have lower rate limits. A Hermes agent following these skills starts from a working, mainnet-compatible shape.

## Usage

| You say | What happens |
|---|---|
| "Build a swap for SPL tokens" | Loads dflow-crypto-trading and follows the quote, order, sign and send flow. |
| "Add a price display for a Solana pair" | Loads dflow-crypto-market-data and builds a read-only feed from WebSocket streams. |
| "Trade tokenized stocks on Solana" | Loads dflow-equities-trading and handles mint lookup plus sync and async orders. |
| "Make swaps gasless for my users" | Loads dflow-sponsored-swaps and wires a sponsor wallet to pay fees. |
| "Check the exact error codes" | Points the agent at the DFlow docs MCP for current parameters and errors. |

## Verification

Confirm the dflow-crypto-trading skill file exists on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/dflowprotocol/dflow-skills/main/skills/dflow-crypto-trading/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| dflow-spot-trading | Pass | Pass | Warn |
| dflow-proof-kyc | Pass | Pass | Pass |
| dflow-platform-fees | Pass | Pass | Fail |
| dflow-market-data | Pass | Pass | Warn |
| dflow-kalshi-market-data | Pass | Pass | Fail |
| dflow-kalshi-trading | Pass | Warn | Fail |
| dflow-kalshi-portfolio | Pass | Pass | Pass |
| dflow-kalshi-market-scanner | Pass | Pass | Fail |
| dflow-crypto-trading | Pass | Pass | Warn |
| dflow-sponsored-swaps | Pass | Pass | Warn |
| dflow-equities-trading | Pass | Pass | Warn |
| dflow-crypto-market-data | Pass | Pass | Pass |

All 12 listings were sampled, with 26 Pass, 6 Warn and 4 Fail across the three scanners. The Fail cells land in dflow-platform-fees (Snyk), dflow-kalshi-market-data (Snyk), dflow-kalshi-trading (Socket and Snyk) and dflow-kalshi-market-scanner (Snyk). Review those before production use.

## Limitations

- Snapshot data, verified 2027-01-01: 533 combined installs across 12 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-11-12. Counts drift over time.
- skills.sh indexes 12 listings, but the repository tree documents only 4 skills; the other 8 listings have no matching directory.
- Agents need the DFlow docs MCP (or llms.txt) for exact parameters, response fields and error codes.
- Examples default to developer endpoints, which need no API key but have lower rate limits.
- There is no LICENSE file, so default copyright applies.

## Related

- [Nansen CLI - Onchain Data and Trading Skills Setup](/hermes/skills/catalog/nansen-ai-nansen-cli-setup)
- [CCXT Skills - Unified Crypto Exchange API Setup](/hermes/skills/catalog/ccxt-setup)
- [OKX OnchainOS Skills - Wallet & DEX Setup](/hermes/skills/catalog/okx-onchainos-skills-setup)
- [Market Data Skills - Trading and Fundamentals Setup](/hermes/skills/catalog/gauss314-market-data-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Connect the DFlow docs MCP before building, so the agent can look up exact parameters and errors.
- Start from the developer endpoints for prototyping, then move to production endpoints for higher limits.
- Have the agent raise its decisions before writing code, as the skills are designed to prompt.
- Review the four Snyk Fail listings individually before trusting them in a live trading path.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
