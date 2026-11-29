---
title: "OpenZeppelin Skills - Secure Smart Contract Development"
description: "openzeppelin/openzeppelin-skills: 3.6K combined installs. Secure smart contract development with OpenZeppelin Contracts and Defender-to-CRE migration."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/openzeppelin-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "openzeppelin", "smart contracts", "solidity", "web3"]
---

# OpenZeppelin Skills - Setup Guide

**Source:** [openzeppelin/openzeppelin-skills](https://www.skills.sh/openzeppelin/openzeppelin-skills) via skills.sh - 3.6K combined installs across 12 indexed listings; first seen 2026-11-29 (Nov 29 morning sweep)

**GitHub:** [openzeppelin/openzeppelin-skills](https://github.com/openzeppelin/openzeppelin-skills) - 226 stars, AGPL-3.0 license (copyleft; check license obligations before redistributing), branch main, last pushed 2026-11-11; skills live under `skills/<name>/SKILL.md`, with a Claude Code plugin marketplace under `.claude-plugin/`.

**Category:** Development

**Quality Tier:** 🟠 Orange - AGPL-3.0 and 226 stars, but one of the 12 sampled listings carries a Fail on Gen Agent Trust Hub (setup-cairo-contracts) and four listings carry Snyk Warn cells (setup-stylus-contracts, setup-cairo-contracts, review-sui-contracts, setup-sui-contracts); eight pass all three auditors.

OpenZeppelin publishes its agent skills as a single repository that doubles as a standalone skill pack and a Claude Code plugin. The set covers setting up, developing and upgrading smart contracts across five runtimes (Solidity on the EVM, Stellar/Soroban, Stylus on Arbitrum, Cairo on Starknet, and Sui Move), plus a migration path from OpenZeppelin Defender to Chainlink CRE. skills.sh indexes 12 skills at 3,582 combined installs.

The skills split into per-runtime setup and upgrade pairs for Solidity, Stellar, Stylus and Cairo, a Sui Move setup and review pair, one cross-cutting secure-development skill, and one migration skill. All 12 indexed listings have a matching SKILL.md in the current `skills/` tree, and the whole suite ships under AGPL-3.0, a copyleft license.

## Installation

Any Agent Skills-compatible agent can add the whole pack with one command:

```bash
npx skills add OpenZeppelin/openzeppelin-skills
```

Or install it as a Claude Code plugin:

```
/plugin marketplace add OpenZeppelin/openzeppelin-skills
/plugin install openzeppelin-skills
```

Manual install copies the skill folders into the Claude skills directory:

```bash
mkdir -p ~/.claude/skills
cp -r skills/* ~/.claude/skills/
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| setup-solidity-contracts | 628 | Set up a Solidity smart contract project with OpenZeppelin Contracts: create a Hardhat or Foundry project, install dependencies, configure Foundry remappings and use Solidity import conventions. |
| develop-secure-contracts | 621 | Develop secure smart contracts with OpenZeppelin Contracts libraries: token standards, access control, security primitives, governance and account components across Solidity, Cairo, Stylus, Stellar and Sui Move. |
| upgrade-solidity-contracts | 529 | Upgrade Solidity contracts with OpenZeppelin proxy patterns: UUPS, Transparent or Beacon proxies, initializers, upgrade plugins, storage layout and ERC-7201 namespaced storage. |
| setup-stellar-contracts | 313 | Set up a Stellar/Soroban project with OpenZeppelin Contracts for Stellar: install the Stellar CLI and Rust toolchain, create a Soroban project and add Cargo.toml dependencies. |
| upgrade-stellar-contracts | 288 | Upgrade Stellar/Soroban contracts with OpenZeppelin's upgradeable module: native WASM replacement, Upgradeable macros, atomic upgrade-and-migrate and storage compatibility. |
| setup-stylus-contracts | 242 | Set up a Stylus project with OpenZeppelin Contracts for Stylus on Arbitrum: install the Rust toolchain and WASM target, create a Cargo Stylus project and add dependencies. |
| upgrade-stylus-contracts | 240 | Upgrade Stylus contracts with OpenZeppelin proxy patterns on Arbitrum: UUPS or Beacon proxies, Stylus proxy mechanics, access control and storage compatibility. |
| upgrade-cairo-contracts | 240 | Upgrade Cairo contracts with OpenZeppelin's UpgradeableComponent on Starknet: class-based upgrades, storage compatibility, access control guards and upgrade testing. |
| setup-cairo-contracts | 233 | Set up a Cairo project with OpenZeppelin Contracts for Cairo on Starknet: create a Scarb project, add dependencies to Scarb.toml and configure OpenZeppelin packages. |
| review-sui-contracts | 108 | Review a Sui Move integration of OpenZeppelin Contracts for Sui against the library's patterns and conventions before shipping. |
| setup-sui-contracts | 106 | Set up a Sui Move project with OpenZeppelin Contracts for Sui: install the Sui CLI, create a package, add dependencies via the Move Registry and learn the integration pattern. |

The remaining 1 indexed listing is migrate-defender-to-cre (34 installs), Defender workflow migration to Chainlink CRE.

## Why This Matters for Hermes Agents

OpenZeppelin Skills is a clean example of a vendor packaging a security library's operational knowledge as agent skills across five smart contract runtimes from one repo. The structure is worth copying: per-runtime setup and upgrade skills do the work, while develop-secure-contracts holds the cross-cutting library knowledge (token standards, access control, security primitives, governance, accounts) so the runtime skills stay small. Each setup skill walks the toolchain install, project scaffold and dependency wiring for its runtime, which is directly reusable guidance for a Hermes builder wiring a new contract stack. The migration skill shows how to encode a multi-stage vendor migration (Defender Actions, Autotasks, Monitors and Relayer workflows to Chainlink CRE) with reference files split by topic, a pattern that maps onto any Hermes integration or migration task. The upgrade skills encode chain-specific upgrade mechanics (EVM proxies, Stylus logic_flag, Cairo class-based replacement, Soroban WASM swap) that an agent would otherwise derive from docs each time. The review-sui-contracts skill is an AI code review rather than a formal audit, which is the right framing for an agent that reads code against a library's own conventions.

## Usage

| You say | What happens |
|---|---|
| "Set up a new Solidity project" | Uses setup-solidity-contracts to scaffold Hardhat or Foundry, install OpenZeppelin Contracts and configure remappings. |
| "Develop an ERC20 token with ownership" | Uses develop-secure-contracts to integrate token, access control and security primitives from the library. |
| "Make my contract upgradeable" | Uses upgrade-solidity-contracts to apply UUPS, Transparent or Beacon proxy patterns with initializers and storage layout checks. |
| "Set up a Soroban contract on Stellar" | Uses setup-stellar-contracts to install the Stellar CLI and Rust toolchain and scaffold a Soroban project. |
| "Review my Sui Move integration before shipping" | Uses review-sui-contracts to check the code against OpenZeppelin patterns and conventions. |
| "Migrate our Defender Autotasks to Chainlink CRE" | Uses migrate-defender-to-cre to assess feasibility, adapt workflows and validate event delivery. |

## Verification

The skills live under `skills/<name>/SKILL.md` on branch main. Fetch one directly to review its frontmatter and instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/openzeppelin/openzeppelin-skills/main/skills/setup-solidity-contracts/SKILL.md
```

After a clone, list the skill folders to confirm the set:

```bash
git clone --depth 1 https://github.com/openzeppelin/openzeppelin-skills.git /tmp/openzeppelin-skills
ls /tmp/openzeppelin-skills/skills/
```

All 12 indexed listings have a matching SKILL.md in the `skills/` tree; migrate-defender-to-cre also ships four reference files under `skills/migrate-defender-to-cre/references/`.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| setup-solidity-contracts | Pass | Pass | Pass |
| develop-secure-contracts | Pass | Pass | Pass |
| upgrade-solidity-contracts | Pass | Pass | Pass |
| setup-stellar-contracts | Pass | Pass | Pass |
| upgrade-stellar-contracts | Pass | Pass | Pass |
| setup-stylus-contracts | Pass | Pass | Warn |
| upgrade-stylus-contracts | Pass | Pass | Pass |
| upgrade-cairo-contracts | Pass | Pass | Pass |
| setup-cairo-contracts | Fail | Pass | Warn |
| review-sui-contracts | Pass | Pass | Warn |
| setup-sui-contracts | Pass | Pass | Warn |
| migrate-defender-to-cre | Pass | Pass | Pass |

One listing carries a Fail on Gen Agent Trust Hub (setup-cairo-contracts) and four carry Warn cells on Snyk (setup-stylus-contracts, setup-cairo-contracts, review-sui-contracts, setup-sui-contracts). This guide is Orange because of that Fail, so review each skill's security page before relying on it in production.

## Limitations

- Snapshot data, verified 2026-11-29: 3,582 combined installs across 12 indexed listings; 226 GitHub stars; AGPL-3.0 license; last pushed 2026-11-11. Counts drift over time.
- The suite ships under AGPL-3.0, a copyleft license; teams must check the license obligations before redistributing the skills or any derived works.
- review-sui-contracts is an AI code review against the library's conventions, not a formal security audit; do not treat its output as an audit.
- migrate-defender-to-cre (34 installs) is the least-adopted skill and its reference files are specific to Defender and Chainlink CRE.
- The security verdicts are a point-in-time sample from skills.sh; re-check them before production use.

## Related

- [Chainlink Agent Skills Setup Guide](/hermes/skills/catalog/chainlink-agent-skills-setup)
- [Alchemy Skills - Blockchain API and MCP Setup](/hermes/skills/catalog/alchemy-skills-setup)
- [DefiLlama Skills - DeFi Analytics Setup](/hermes/skills/catalog/defillama-skills-setup)
- [Coinbase Agentic Wallet - USDC Payments Skill](/hermes/skills/catalog/coinbase-agentic-wallet-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read a skill's SKILL.md before installing; the curl path above gives you the whole skill to review.
- Prefer npx skills add OpenZeppelin/openzeppelin-skills for reproducibility, or the Claude Code plugin for slash-command integration.
- develop-secure-contracts is the shared library reference; let the per-runtime setup and upgrade skills do the runtime-specific work.
- review-sui-contracts is an AI review, not an audit; pair it with a real audit before production.
- migrate-defender-to-cre carries topic-split references under skills/migrate-defender-to-cre/references/; read them before a migration.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
