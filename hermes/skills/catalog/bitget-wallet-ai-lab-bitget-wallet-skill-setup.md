---
title: "Bitget Wallet Skill - Agent Swap and Bridge Setup"
description: "bitget-wallet-ai-lab/bitget-wallet-skill: 0.2K combined installs across 1 listing; a Bitget Wallet skill for swaps, bridge and gasless transactions."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bitget-wallet-ai-lab-bitget-wallet-skill-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "crypto", "wallet", "defi", "swap"]
---

# Bitget Wallet Skill - Setup Guide

**Source:** [bitget-wallet-ai-lab/bitget-wallet-skill](https://www.skills.sh/bitget-wallet-ai-lab/bitget-wallet-skill) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 269 stars, MIT license, `main` branch, last pushed 2026-12-29, a root SKILL.md with `docs/` and `scripts/` helpers, 27 files.
**Category:** Crypto wallet operations (token swap, cross-chain bridge, gasless transactions, x402 payments)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

bitget-wallet-ai-lab/bitget-wallet-skill wraps the Bitget Wallet API for natural-language token discovery, analysis, swaps, transfers and x402 payments. It supports 7 EVM chains plus Solana, with gasless (EIP-7702) and one-step cross-chain swaps via Order Mode.

The README's official distribution notice states the skill is published only in this GitHub repository and not through npm or plugin marketplaces. Design is human-in-the-loop by default: swaps generate transaction data but never sign autonomously.

## Installation

Install the skills.sh listing with the skills CLI:

```bash
npx skills add bitget-wallet-ai-lab/bitget-wallet-skill
```

The README carries no `npx skills add` command; it documents cloning the repository and running the Python helpers with Python 3.9+ and the `requests` library. The main helper is `python3 scripts/bitget-wallet-agent-api.py`, with separate scripts for transfers, order signing and x402 payments.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bitget-wallet | 185 | Bitget Wallet API: token search, security audit, swap quotes and orders, gasless transfer, and x402 payments. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The skill gives a Hermes agent on-chain data queries and swap tooling through one Python helper, with human-in-the-loop signing so an agent can propose a swap route and slippage without ever holding the power to sign alone.

Gasless and one-step cross-chain swaps are the differentiators: an agent can move USDC on Base to USDT on BNB Chain in a single order with no native gas, which is unusual among agent swap skills.

The market-side tools (token find, check, analyze, alpha) are read-only and separate from signing, so research agents can scan for tokens without any wallet or key access.

## Usage

| You say | What happens |
|---|---|
| "Check if this Solana meme coin is safe" | Runs a security audit plus a price quote for the token. |
| "Quote a swap from USDT to USDC on BNB Chain" | Runs the quote helper with from/to chain and contract arguments. |
| "Send 100 USDT to this address" | Runs the transfer script, signing with the wallet key and broadcasting. |
| "Pay this x402 API endpoint" | Runs the x402 helper to sign a USDC authorization and retry the request. |
| "What's my portfolio worth?" | Queries balances across chains and tokens, then calculates net value. |
| "Find top smart money on Solana" | Uses address discovery to find KOL and smart-money addresses by win rate. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/bitget-wallet-ai-lab/bitget-wallet-skill/main/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bitget-wallet | Pass | Warn | Warn |

The single sampled listing carries a Gen Agent Trust Hub Pass and a Socket and Snyk Warn each.

## Limitations

- Snapshot data, verified 2027-01-02: 185 combined installs across 1 indexed listing; 269 GitHub stars; MIT; last pushed 2026-12-29. Counts drift over time.
- The README's distribution notice warns the skill is published only in this repository; any same-named package elsewhere may be malicious.
- Swap amounts are human-readable (pass 0.1 for 0.1 USDT), which differs from most on-chain APIs.
- Fund-moving actions are human-in-the-loop; the agent generates transaction data but never signs autonomously.
- Signing needs explicit wallet key access, and the wallet mnemonic is the only persistent secret.
- Market data commands support 32+ chains, while swap and gasless support is documented for 7 EVM chains plus Solana.

## Related

- [Bankr Skills - DeFi and Onchain Agent Toolkit](/hermes/skills/catalog/bankrbot-skills-setup)
- [Kukapay Crypto Skills - Blockchain Operations Setup](/hermes/skills/catalog/crypto-skills-setup)
- [Alchemy Skills - Blockchain API and MCP Setup](/hermes/skills/catalog/alchemy-skills-setup)
- [EthSkills - Ethereum Knowledge Base for Agents Setup](/hermes/skills/catalog/ethskills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run a security audit before interacting with any token.
- Keep swap amounts human-readable: pass 0.1 for 0.1 USDT, not the raw integer.
- Let the agent show the route and slippage before any wallet signs.
- Treat the wallet mnemonic as the only persistent secret; private keys are derived and discarded per operation.
- Verify the source repository matches this repo before trusting any same-named package.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
