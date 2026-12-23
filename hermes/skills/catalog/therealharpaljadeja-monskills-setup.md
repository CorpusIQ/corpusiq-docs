---
title: "Monskills - Monad App Development Skills Setup"
description: "therealharpaljadeja/monskills: 2.7K combined installs across 11 listings; knowledge skills for building apps on the Monad blockchain."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/therealharpaljadeja-monskills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "monad", "blockchain", "web3"]
---

# Monskills - Setup Guide

**Source:** [therealharpaljadeja/monskills](https://www.skills.sh/therealharpaljadeja/monskills) via skills.sh - 2.7K combined installs across 11 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 15 stars, no LICENSE file, `main` branch, last pushed 2026-12-02, `skills/<skill-name>/SKILL.md` layout with 98 files.
**Category:** Monad blockchain app development skills
**Quality Tier:** 🟠 Orange. 11 of 11 sampled skills, 3 scanners each: 24 Pass, 7 Warn, 2 Fail.

MONSKILLS is a set of knowledge skills for AI agents building on Monad, the EVM-compatible layer-1 blockchain. Each skill is a standalone markdown file that an agent fetches and reads into context, covering Monad's execution model, gas pricing, smart contract addresses, wallet integration and a routing skill that picks the right skill for the task. The collection is served from a live site at skills.devnads.com and carries Chinese translations (`SKILL.zh.md`) for several skills.

The flagship listing is monskill (622 installs), the routing skill that every task starts from, followed by the concepts, scaffold and gas skills around 260 installs each. The skills encode Monad-specific behavior that differs from Ethereum, such as async execution, gas charged on gas_limit and reserve balance, so an agent does not apply Ethereum assumptions where they do not hold.

## Installation

The README carries no bundled install command; the skills are standalone markdown files meant to be fetched and read into the agent's context. The skills.sh listing command for the collection is:

```bash
npx skills add therealharpaljadeja/monskills
```

The repository itself is a static site with Vercel serverless functions, so its own setup (`npm install`, a Neon database and a Vercel deploy) is for hosting the skills site, not for consuming the skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| monskill | 622 | Routing skill to start from; guides the agent to the right topic skill for the task. |
| concepts | 263 | Monad architecture concepts that differ from Ethereum, such as async execution and block states. |
| scaffold | 260 | End-to-end guide to take an idea to a production app on Monad. |
| gas | 260 | How Monad gas pricing works, charged on gas_limit rather than gas used. |
| addresses | 259 | Smart contract addresses for well known protocols on Monad testnet and mainnet. |
| wallet-integration | 258 | Add wallet connection and auth to a Monad frontend using Para embedded wallets and external wallets. |
| tooling-and-infra | 257 | Directory of tools, services and infrastructure providers that support Monad. |
| indexer | 252 | Set up an Envio HyperIndex indexer to capture onchain smart contract events. |
| why-monad | 250 | Why to build a web3 app on Monad and how it compares to other chains. |
| wallet | 6 | Manage the agent's own onchain wallet on Monad via the Alchemy CLI Agent Wallet. |
| feedback | 1 | Prepare consent-gated anonymous feedback about monskills for the maintainers. |

No indexed listings fall below the threshold; all 11 appear above.

## Why This Matters for Hermes Agents

Monad's execution model deliberately diverges from Ethereum in ways that cost real money if an agent gets them wrong, and these skills are the reference for that divergence. Gas is charged on gas_limit rather than gas used, execution is asynchronous, and reserve balances behave differently, so a coding agent that carries over EVM defaults will mis-estimate fees and mis-time transactions.

The routing skill turns the collection into a small on-demand knowledge base: an agent starts at monskill, which points to the right topic skill, rather than loading eleven files blind. That matters for context budgets, since each skill is a compact markdown file that can be fetched only when needed.

The wallet skills split a real security boundary cleanly: wallet-integration handles end-user frontends, while wallet keeps the agent's own signing key inside Alchemy's enclave so the agent signs without ever touching a raw private key. That separation is exactly the kind of guidance a builder wants baked into the tools they hand an agent.

## Usage

| You say | What happens |
|---|---|
| "Build an app on Monad from scratch" | Starts at monskill, which routes to scaffold for the idea-to-production path. |
| "Why does my Monad transaction cost more than I expected?" | Loads gas to explain gas_limit-based charging and the base fee controller. |
| "Deploy my token contract to Monad testnet" | Uses wallet to sign and broadcast through the Alchemy CLI Agent Wallet. |
| "Add wallet login to my Next.js frontend" | Loads wallet-integration to wire Para embedded and external wallets. |
| "Which providers support Monad?" | Reads tooling-and-infra for RPC, explorer, oracle, bridge and indexer options. |
| "I need an activity feed of onchain events" | Uses indexer to set up an Envio HyperIndex for contract events. |
| "Send feedback about a skill" | Runs the feedback command to prepare an anonymized payload for maintainer review. |

## Verification

Confirm the skill files exist on the `main` branch before using them:

```bash
curl -fsSL https://raw.githubusercontent.com/therealharpaljadeja/monskills/main/skills/monskill/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/therealharpaljadeja/monskills/main/skills/gas/SKILL.md | head -12
```

After installing or fetching, confirm the skill reads correctly and check its `description` frontmatter states the trigger scenario.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| monskill | Pass | Pass | Warn |
| concepts | Pass | Fail | Warn |
| scaffold | Pass | Pass | Pass |
| gas | Pass | Pass | Warn |
| addresses | Pass | Pass | Pass |
| wallet-integration | Pass | Pass | Warn |
| tooling-and-infra | Pass | Pass | Warn |
| indexer | Pass | Pass | Pass |
| why-monad | Pass | Pass | Warn |
| wallet | Pass | Warn | Fail |
| feedback | Pass | Pass | Pass |

The sample covers all 11 indexed listings with 24 Pass, 7 Warn and 2 Fail verdicts. concepts carries a Socket Fail, and wallet carries a Socket Warn and a Snyk Fail. The wallet skill drives the Alchemy CLI Agent Wallet, so read its dependency surface before letting an agent sign and broadcast on it.

## Limitations

- Snapshot data, verified 2026-12-22: 2,688 combined installs across 11 indexed listings; 15 GitHub stars; no LICENSE file; last pushed 2026-12-02. Counts drift over time.
- The repo has no LICENSE file in the tree, but the README embeds the full MIT License text; treat the code as MIT-licensed per the README while noting GitHub reports no license.
- The skills are knowledge markdown rather than runnable tooling, but wallet, wallet-integration and indexer assume CLI access to Alchemy, Para and Envio, which need their own API keys.
- feedback is a slash command (`commands/feedback.md`) rather than a `skills/` directory, and it posts to the skills.devnads.com API only after explicit user confirmation.
- Several skills ship Chinese translations (`SKILL.zh.md`) alongside the English source.

## Related

- [Balloob LLM Skills - Home Assistant and Ollama Setup](/hermes/skills/catalog/balloob-llm-skills-setup)
- [Absolute Skills - AI Coding Workflow Engine Setup Guide](/hermes/skills/catalog/absolute-skills-setup)
- [Anthropic Healthcare Skills - Clinical Workflow Suite Setup](/hermes/skills/catalog/anthropic-healthcare-skills-setup)
- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always start a Monad task at monskill so the routing skill picks the right topic skill for you.
- Fetch gas and concepts together when writing transactions; the fee model and execution model interact.
- Keep the agent's signing key out of reach by using the wallet skill's Alchemy enclave instead of pasting a private key.
- Use wallet-integration for end-user frontends and wallet for the agent's own signing; they are not interchangeable.
- When gas estimates look off, check gas_limit-based charging before assuming an Ethereum-style gas-used model.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
