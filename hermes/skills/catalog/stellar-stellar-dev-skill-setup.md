---
title: "Stellar Dev Skill - Stellar Blockchain Development Setup"
description: "Setup guide for stellar/stellar-dev-skill: 3.0K combined installs across 10 listings; skills for Stellar smart contracts, dApps, assets, and payments."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/stellar-stellar-dev-skill/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "stellar", "blockchain", "soroban"]
---

# Stellar Dev Skill - Setup Guide

**Source:** [stellar/stellar-dev-skill](https://www.skills.sh/stellar/stellar-dev-skill) via skills.sh - 3.0K combined installs across 10 indexed listings; first seen December 2026 (Dec 12, 2026 evening sweep)

**GitHub:** 61 stars, Apache-2.0 license, main branch, last pushed 2026-12-10. Eight sub-skills at skills/ (standards, dapp, data, assets, agentic-payments, zk-proofs, smart-contracts, cross-chain), each a self-contained Agent Skill with its own frontmatter; larger ones use a sub-500-line SKILL.md router plus companion files.

**Category:** Stellar blockchain development (smart contracts, dApps, assets, data, cross-chain, agentic payments)

**Quality Tier:** 🟠 Orange. 10 sampled skills, 3 scanners each: 21 Pass, 7 Warn, 2 Fail.

stellar/stellar-dev-skill is the Stellar Development Foundation's AI skill bundle for modern Stellar development. The eight sub-skills cover the whole stack: smart-contracts (Rust soroban-sdk), dapp (stellar-sdk, Varial, Stellar Wallets Kit, WalletConnect), assets (classic assets, trustlines, SAC bridge), data (Stellar RPC and Horizon), agentic-payments (x402 and MPP), zk-proofs (Groth16 verification), standards (SEPs and CAPs), and cross-chain (CCTP, Axelar, LayerZero).

The suite pairs with two live MCP servers: Raven for on-demand doc and ecosystem lookups, and the Stellar Docs MCP for official docs only. Two indexed listings, soroban and stellar-dev, have no counterpart directory in the current skills/ tree: Soroban work is covered by the smart-contracts skill, and stellar-dev is the marketplace and plugin name.

## Installation

The eight skills work with any agent that supports the Agent Skills standard. Clone the repo and copy the skills/ directory to your assistant's skills location, or install through a plugin marketplace:

```sh
git clone https://github.com/stellar/stellar-dev-skill
```

Claude Code:

```sh
/plugin marketplace add stellar/stellar-dev-skill
/plugin install stellar-dev@stellar-dev
```

Any agent via the skills CLI:

```sh
npx skills add https://github.com/stellar/stellar-dev-skill
```

OpenAI Codex:

```sh
git clone https://github.com/stellar/stellar-dev-skill ~/.agents/skills/stellar-dev-skill
```

Optionally pair the skills with the live Raven MCP server for on-demand Stellar docs and ecosystem lookups:

```sh
claude mcp add --transport http stellar-raven "https://raven.stellar.org/mcp"
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| standards | 408 | Stellar standards and ecosystem reference: SEPs, CAPs, and a map for picking the right standard for wallets, anchors, payments, and KYC. |
| dapp | 404 | Stellar dApp and frontend development with stellar-sdk, Varial, Stellar Wallets Kit, WalletConnect, and contract invocation. |
| data | 392 | Query Stellar chain data via Stellar RPC (preferred) and Horizon (legacy) for balances, transactions, and indexers. |
| assets | 385 | Stellar Assets, trustlines, and the SAC bridge that exposes classic assets as SEP-41 contract tokens. |
| agentic-payments | 363 | Agentic and machine-to-machine payments via x402 (HTTP 402 paid APIs) and MPP in Charge and Session modes. |
| zk-proofs | 352 | Zero-knowledge proofs on Stellar with Groth16 verification and Circom, Noir, and RISC Zero walkthroughs. |
| smart-contracts | 227 | Stellar smart contract development in Rust with soroban-sdk, including testing and security. |
| soroban | 184 | Soroban contract work; covered by the smart-contracts skill (no separate soroban directory in the current skills/ tree). |
| stellar-dev | 158 | The marketplace and plugin name, installed as stellar-dev@stellar-dev; no separate directory in the current skills/ tree. |

The remaining 1 indexed listings range from 99 to 99 installs.

## Why This Matters for Hermes Agents

Building on Stellar means touching smart contracts, dApps, assets, RPC and Horizon data, cross-chain bridges, and now agent-native payments, each with its own tooling and footguns. These eight skills give a Hermes agent durable, best-practice context for the whole stack, and the progressive-disclosure layout keeps each SKILL.md router under 500 lines so the agent loads only the files a task needs. agentic-payments is the standout for Hermes itself: it teaches x402 and MPP so a paid API can charge AI agents per request, the machinery behind agent-to-agent commerce on Stellar. For lookups that change fast, pair the skills with the Raven MCP server, and keep the skills for the durable best practices.

## Usage

| You say | What happens |
|---|---|
| "Help me write a Stellar smart contract for a token" | smart-contracts loads the Rust soroban-sdk workflow for setup, build, and deploy. |
| "Set up a Next.js app with Varial wallet connection" | dapp loads the stellar-sdk and Varial guidance for frontend wallet integration. |
| "How do I deploy a contract to Stellar Testnet?" | smart-contracts walks through the build and deploy workflow to Testnet. |
| "Create unit tests for my smart contract" | smart-contracts routes to testing.md for unit, fuzz, and integration tests. |
| "Review this contract for security issues" | smart-contracts routes to security.md for vulnerability classes and audit checklists. |
| "Bridge USDC between Stellar and Ethereum" | cross-chain routes to cctp.md for CCTP V2 burn-and-mint guidance. |
| "Sell a paid API to AI agents" | agentic-payments loads x402 and MPP guidance for charging agents per request. |

## Verification

Confirm the skills landed in the agent skills directory, then probe one shipped SKILL.md on the main branch before reviewing (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/stellar/stellar-dev-skill/main/skills/standards/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 12, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| standards | Pass | Pass | Fail |
| dapp | Pass | Pass | Warn |
| data | Pass | Pass | Warn |
| assets | Pass | Pass | Warn |
| agentic-payments | Pass | Pass | Fail |
| zk-proofs | Pass | Pass | Pass |
| smart-contracts | Pass | Pass | Warn |
| soroban | Pass | Pass | Warn |
| stellar-dev | Pass | Pass | Warn |
| cross-chain | Pass | Pass | Warn |

All 10 indexed listings are sampled. Gen Agent Trust Hub and Socket Pass on all 10; the 2 Snyk Fail cells sit on standards and agentic-payments, with 7 Snyk Warn cells across the rest.

## Limitations

- Snapshot data, verified December 12, 2026: 2,972 combined installs across 10 indexed listings; 61 GitHub stars; Apache-2.0; last pushed 2026-12-10. Counts drift over time.
- Two indexed listings have no matching directory in the current skills/ tree: soroban (covered by the smart-contracts skill) and stellar-dev (the marketplace and plugin name).
- The README flags the skill as AI-generated and under manual review; treat the guidance as a starting point, not an audited reference.
- This repository is not in scope for the Stellar Development Foundation bug bounty program; vulnerabilities found here are not eligible for rewards.
- The evals/ set encodes task scenarios per skill, but no baseline transcripts are committed yet, so the evaluations are still unvalidated.

## Related

- [Solana Dev Skill - Official Blockchain Development](/hermes/skills/catalog/solana-dev-skill-setup)
- [Alchemy Skills - Blockchain API and MCP Setup](/hermes/skills/catalog/alchemy-skills-setup)
- [Goldsky Agent Skills - Blockchain Data Pipeline Setup](/hermes/skills/catalog/goldsky-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install through the plugin marketplace first so version bumps flow through, then fall back to git clone for a pinned copy.
- Reference "Soroban" and "smart contracts" interchangeably; both route to the smart-contracts skill.
- Pair with Raven MCP for current ecosystem data and keep the skills for durable best practices; they serve different jobs.
- For high-frequency agent traffic, agentic-payments Session mode uses channel-backed off-chain commits rather than per-request on-chain operations.
- Keep each SKILL.md body under ~500 lines and move deep dives into companion files, matching the repo's own contribution guideline.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
