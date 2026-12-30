---
title: "Cryptorefills Agent Skills - Crypto Gift Cards and eSIMs"
description: "cryptorefills/agents: 0.3K combined installs across 3 listings; buy gift cards, top-ups and eSIMs with crypto over MCP and the x402 protocol."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cryptorefills-agents-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "crypto", "payments", "gift cards", "x402", "mcp"]
---

# Cryptorefills Agent Skills - Setup Guide

**Source:** [cryptorefills/agents](https://www.skills.sh/cryptorefills/agents) via skills.sh - 0.3K combined installs across 3 indexed listings; first seen Dec 30, 2026 (morning sweep)
**GitHub:** 0 stars, MIT license, `master` branch, last pushed 2026-12-24, one skill per folder under `skills/<name>/SKILL.md` with per-skill `references/`, 22 files.
**Category:** Crypto commerce for agents - gift cards, mobile top-ups and eSIMs bought with crypto over MCP and x402.
**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 6 Pass, 3 Warn, 0 Fail.

cryptorefills/agents turns the Cryptorefills catalog into an MCP-native skill set for AI agents. It buys gift cards, phone top-ups and travel eSIMs with 15+ cryptocurrencies across 10,500+ brands and 180+ countries, with no CLI install: browsing over MCP needs no account, and purchasing needs only a free API key.

The suite ships three skills. cryptorefills-catalog browses; cryptorefills-buy runs the full purchase lifecycle; cryptorefills-x402 enables fully autonomous agent commerce over the x402 protocol (HTTP 402 Payment Required), settling in USDC on Base or USDC SPL on Solana with no account, OAuth or API key.

## Installation

Install every skill with the skills CLI:

```bash
npx skills add cryptorefills/agents
```

For a specific agent:

```bash
npx skills add cryptorefills/agents -a cursor -y
```

As a Claude Code plugin, add the marketplace then install:

```text
/plugin marketplace add cryptorefills/agents
/plugin install cryptorefills@cryptorefills-skills
```

Claude Cowork: Settings > Plugins > Add marketplace `cryptorefills/agents` > Install cryptorefills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cryptorefills-buy | 114 | Buy gift cards, phone top-ups and travel eSIMs with 15+ cryptocurrencies via MCP; a free API key is required for purchases. |
| cryptorefills-catalog | 96 | Search gift cards, top-ups and eSIMs across 10,500+ brands and 180+ countries; no account needed to browse. |
| cryptorefills-x402 | 95 | Autonomous agent commerce over x402: settle in USDC on Base or USDC SPL on Solana with no account, OAuth or API key. |

No indexed listings fall below the table cutoff; all 3 appear above.

## Why This Matters for Hermes Agents

Payments are where agents meet real money, and this suite makes the gap between "browse" and "buy" explicit. Browsing the catalog is free and credential-less; buying needs a key, and the x402 path needs neither but moves real USDC on-chain. A Hermes agent that routes the wrong skill into a purchase path either fails on a missing key or spends funds without the right checks.

The x402 skill is the notable one for autonomous work: HTTP 402 as a machine-to-machine payment standard, with two settlement rails (USDC on Base via EIP-3009, USDC SPL on Solana via a partial-signed v0 transaction) and no native gas on either. That makes agent-to-merchant payment viable without holding ETH or SOL for fees.

One gotcha is case: the MCP skills use uppercase country codes (US, IT, BR) while the x402 skill uses lowercase (us, it, br). The suite documents this so an agent does not send the wrong casing to the wrong endpoint.

## Usage

| You say | What happens |
|---|---|
| "What gift cards can I buy with crypto?" | Loads cryptorefills-catalog and searches the catalog by brand, country or category, no account needed. |
| "Buy a $50 Steam gift card with USDC" | Loads cryptorefills-buy and walks the purchase lifecycle from search to payment, using the free API key. |
| "Top up this phone with crypto" | Loads cryptorefills-buy and runs the guided purchase flow for a mobile top-up. |
| "Buy an eSIM for my trip, fully autonomous" | Loads cryptorefills-x402 and settles in USDC on Base or Solana with no account or key. |
| "Check the status of my order" | Uses the open getOrderStatus tool over MCP without a key. |

## Verification

Confirm the skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/cryptorefills/agents/master/skills/cryptorefills-buy/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/cryptorefills/agents/master/skills/cryptorefills-x402/SKILL.md | head -8
```

After adding the marketplace, confirm the skills directory has the three skills and read the buy skill's SKILL.md for the full error-code list.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cryptorefills-buy | Pass | Pass | Warn |
| cryptorefills-catalog | Pass | Pass | Pass |
| cryptorefills-x402 | Pass | Warn | Warn |

The sample covers all 3 indexed listings, with 6 Pass, 3 Warn and no Fail across the three scanners. The three Warn cells are cryptorefills-buy (Snyk) and cryptorefills-x402 (Socket and Snyk); no Fail cells were reported.

## Limitations

- Snapshot data, verified 2026-12-30: 305 combined installs across 3 indexed listings; 0 GitHub stars; MIT; last pushed 2026-12-24. Counts drift over time.
- Purchases need a free API key that requires manual approval from Cryptorefills; the key is shown once and must be stored as a header, never in a URL, prompt or public code.
- The x402 path moves real funds on-chain (USDC on Base or Solana); it needs a wallet and is not reversible, so treat it as spend-capable production code.
- The default branch is `master`, not `main`; keep that in mind when fetching skill files or pinning versions.
- Country codes are case-sensitive across the two surfaces: uppercase for MCP, lowercase for x402.

## Related

- [Coinbase Agentic Wallet - USDC Payments Skill](/hermes/skills/catalog/coinbase-agentic-wallet-setup)
- [Circle Skills - USDC and Arc Payments Setup](/hermes/skills/catalog/circlefin-skills-setup)
- [ATXP CLI - Web Agent OAuth and Payments Setup](/hermes/skills/catalog/atxp-cli-setup)
- [Lobstercash CLI Skills - Agent Payments Setup](/hermes/skills/catalog/crossmint-lobstercash-cli-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Browse with cryptorefills-catalog first; it needs no key and no account, so it is the safe first call.
- Keep the API key in an MCP client header (Authorization: Bearer), never inline in a URL or prompt.
- Remember the case rule: uppercase country codes for MCP, lowercase for x402.
- Route autonomous purchases to cryptorefills-x402 only when the agent actually holds a Base or Solana wallet.
- Read the buy skill's SKILL.md for the full error-code list before debugging a failed order.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
