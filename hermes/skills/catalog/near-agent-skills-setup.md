---
title: "NEAR Agent Skills - Blockchain and AI Cloud Setup"
description: "near/agent-skills: 1.9K combined installs across 11 indexed listings; cross-chain swaps, smart contracts and AI cloud skills for NEAR Protocol."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/near-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "blockchain", "near", "smart contracts", "ai"]
---

# NEAR Agent Skills - Setup Guide

**Source:** [near/agent-skills](https://www.skills.sh/near/agent-skills) via skills.sh - 1.9K combined installs across 11 indexed listings; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 18 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-17, eight skills at `skills/<name>/SKILL.md` plus MCP and plugin manifests (68 files).
**Category:** Blockchain / NEAR Protocol
**Quality Tier:** 🟠 Orange. 11 of 11 sampled skills, 3 scanners each: 19 Pass, 10 Warn, 4 Fail.

NEAR Agent Skills is NEAR Protocol's official collection of skills and MCP servers for building on NEAR. The skills cover moving tokens and taking crypto payments across chains with NEAR Intents, running private verifiable inference on NEAR AI Cloud, and building accounts and contracts. They are Markdown instructions and reference files and contain no scripts.

The install index carries 11 listings; the current tree holds eight skills. Three older listings (near-ai, near-connect, near-connect-hooks) were unified into near-ai-cloud and near-dapp in earlier commits and remain as reference files inside those skills. The plugin also wires four MCP servers for live docs search and the NEAR AI Agent Market.

## Installation

Install skills only via the skills CLI:

```bash
npx skills add near/agent-skills
```

Or install one skill at a time:

```bash
npx skills add near/agent-skills --skill near-intents
```

Replace the skill name with one of near-ai-cloud, near-api-js, near-cli-rs, near-contract-audit, near-dapp, near-intents, near-kit or near-smart-contracts. In Claude Code, the plugin form also installs NEAR's MCP servers (docs, NEAR Intents docs, NEAR AI docs and NEAR AI Agent Market):

```text
/plugin marketplace add near/agent-skills
/plugin install near@near
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| near-intents | 339 | Cross-chain token swaps and crypto payments via the NEAR Intents 1Click API across EVM, Solana, NEAR, TON, Stellar and Tron. |
| near-smart-contracts | 251 | Rust smart contract development on NEAR: structure, state, access control, cross-contract calls and security. |
| near-api-js | 249 | JavaScript and TypeScript blockchain interaction with near-api-js v7: transactions, tokens, keys, RPC and NEP-413. |
| near-kit | 227 | TypeScript SDK with type-safe contracts, wallet integration, sandbox testing and React hooks. |
| near-dapp | 226 | Full-stack NEAR dApp guide covering create-near-app, wallet connection and React and Next.js patterns. |
| near-contract-audit | 217 | Security audit workflow for NEAR Rust contracts: reentrancy, unhandled promises, math, access control and callbacks. |
| near-ai-cloud | 215 | Private verifiable AI inference in trusted execution environments with hardware attestation and signed responses. |
| near-cli-rs | 191 | near-cli-rs v0.14+ command generation for accounts, transfers, staking, contract deploys and signing. |
| near-ai | 9 | AI agent development and integration on NEAR, now unified into near-ai-cloud. |
| near-connect | 8 | Zero-dependency sandboxed wallet connector for NEAR dApps, now a reference under near-dapp. |
| near-connect-hooks | 6 | React hooks for NEAR wallet integration, now a reference under near-dapp. |

No indexed listings fall below the threshold; all 11 appear above.

## Why This Matters for Hermes Agents

NEAR's skills are a clean example of a chain bundling its whole developer surface into one SKILL.md collection, which is what a builder needs to give an agent trustworthy, current protocol knowledge. Instead of the agent improvising NEAR RPC calls, it reads reference files that pin the exact API patterns, key management and NEP-413 message signing.

The Intents skill matters for payment workflows: it lets an agent accept crypto in a token and on a chain the payer chooses, with no bridge handling and no API key needed to start. For a builder wiring an agent to payments or cross-chain movement, that removes the most error-prone integration surface.

The AI Cloud skill is the other standout: it runs inference inside confidential TEEs with attestation and verifiable response signatures, which is the pattern an agent needs before it can be trusted with private business data.

## Usage

| You say | What happens |
|---|---|
| "Swap USDC from Ethereum to Solana" | Uses near-intents to build a cross-chain swap through the 1Click API. |
| "Write a hello-world Rust contract for NEAR" | near-smart-contracts scaffolds a contract with near-sdk v5 syntax and access control. |
| "Run private inference on this sensitive data" | near-ai-cloud calls the confidential TEE models and returns a verifiable, signed response. |
| "Audit this NEAR contract for reentrancy" | near-contract-audit walks the high, medium and low severity checklists. |
| "Generate a command to send NEAR from this account" | near-cli-rs emits the account transfer command with the right flags. |
| "Add wallet sign-in to my React app" | near-dapp wires near-connect and near-connect-hooks into the frontend. |

## Verification

Confirm two representative skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/near/agent-skills/main/skills/near-intents/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/near/agent-skills/main/skills/near-ai-cloud/SKILL.md | head -12
```

The skills contain no scripts to execute; after installing, confirm they are discovered by your agent and that the plugin's MCP servers (if used) appear in the agent's tool list.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| near-intents | Pass | Pass | Fail |
| near-smart-contracts | Fail | Pass | Warn |
| near-api-js | Pass | Pass | Warn |
| near-kit | Pass | Warn | Warn |
| near-dapp | Pass | Pass | Warn |
| near-contract-audit | Pass | Pass | Pass |
| near-ai-cloud | Pass | Pass | Fail |
| near-cli-rs | Warn | Warn | Warn |
| near-ai | Pass | Pass | Pass |
| near-connect | Pass | Pass | Warn |
| near-connect-hooks | Fail | Pass | Warn |

The sample covers all 11 indexed listings: 19 Pass, 10 Warn and 4 Fail. Two listings fail the Gen Agent Trust Hub (near-smart-contracts, near-connect-hooks) and two carry Snyk Fails (near-intents, near-ai-cloud). The skills themselves are Markdown and reference files, but the MCP servers send search queries and hire requests to NEAR hosts, so review the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-17: 1,938 combined installs across 11 indexed listings; 18 GitHub stars; Apache-2.0 license; last pushed 2026-12-17. Counts drift over time.
- Three of the 11 listings (near-ai, near-connect, near-connect-hooks) are historical and were unified into near-ai-cloud and near-dapp; they have no standalone directory in the current tree.
- The skills bundle no scripts, so any CLI or SDK work depends on external tooling (near-cli-rs, near-api-js, near-kit).
- The NEAR AI Agent Market MCP server asks for sign-in on first use, and hires spend your market balance with each hire approved on market.near.ai.
- The sample carries 4 Fails and 10 Warns across the three scanners; review the flagged skills before production use.

## Related

- [Stellar Dev Skill - Stellar Blockchain Development Setup](/hermes/skills/catalog/stellar-stellar-dev-skill-setup)
- [Solana Dev Skill - Official Blockchain Development](/hermes/skills/catalog/solana-dev-skill-setup)
- [Kukapay Crypto Skills - Blockchain Operations Setup](/hermes/skills/catalog/crypto-skills-setup)
- [Etherscan Skills - Blockchain Data Setup](/hermes/skills/catalog/etherscan-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with unauthenticated near-intents quotes; they carry an extra 0.25% fee and need no API key.
- Use near-contract-audit's severity references as a pre-review checklist rather than reading the whole audit guide at once.
- Look up near-connect and near-connect-hooks under `skills/near-dapp/references/` since they are now folded in there.
- Install the plugin form if you want the live docs MCP servers alongside the skills.
- Keep near-api-js v7 for new work; older v6 patterns are covered in the reference migration notes.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
