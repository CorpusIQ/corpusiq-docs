---
title: "VeChain AI Skills - Blockchain Development Setup"
description: "vechain/vechain-ai-skills: 1.5K combined installs across 21 listings; AI skills, plugins and agents for building on VeChain."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vechain-vechain-ai-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "vechain", "blockchain", "smart contracts", "web3"]
---

# VeChain AI Skills - Setup Guide

**Source:** [vechain/vechain-ai-skills](https://www.skills.sh/vechain/vechain-ai-skills) via skills.sh - 1.5K combined installs across 21 indexed listings; first seen Dec 26, 2026 (morning sweep)
**GitHub:** 15 stars, MIT license, `main` branch, last pushed 2026-12-13, one skill per `skills/<name>/SKILL.md` folder with a references subfolder, 106 files.
**Category:** Blockchain development on VeChainThor (smart contracts, dApps, indexers, node internals, governance, X2Earn apps)
**Quality Tier:** 🟠 Orange. 20 of 21 sampled skills, 3 scanners each: 52 Pass, 6 Warn, 2 Fail.

vechain/vechain-ai-skills is VeChain's set of AI skills, plugins and agents for building on VeChainThor, distributed for Claude Code, Cursor and the skills CLI. The indexed listings cover smart contract development, frontend dApps, VeChain Kit, indexers, node internals, governance and X2Earn apps, plus generic helpers like translation management and GitHub Actions hardening.

The repo also ships a Claude Code plugin and a Cursor plugin. The Cursor plugin bundles only the VeChain-specific skills; generic skills such as grill-me, translate and secure-github-actions are available through Claude Code and the skills CLI.

## Installation

Install every skill with the skills CLI:

```bash
npx skills add vechain/vechain-ai-skills
```

As a Claude Code plugin, run `/plugin marketplace add vechain/vechain-ai-skills`, then `/plugin install <skill>` for the skills you need. In Cursor, run `/add-plugin vechain`. The README recommends updating frequently to keep skills current.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| grill-me | 147 | Relentless plan interviewer that walks every branch of a design until shared understanding is reached. |
| smart-contract-development | 108 | Solidity on VeChainThor with Hardhat, ERC-20/721 patterns, gas optimization, testing and security audit. |
| vechain-kit | 105 | Frontend dApps with VeChain Kit and dapp-kit: wallet connection, social login, hooks, components and theming. |
| vebetterdao | 105 | VeBetterDAO and X2Earn app development: B3TR/VOT3 tokens, rewards, governance and quadratic funding. |
| translate | 101 | Manage react-i18next translation files across 15 languages with sorted keys and en.json sync checks. |
| stargate | 96 | StarGate staking on VeChainThor: NFT-based staking, tiered rewards, validator delegation and node management. |
| auto-voting-relayers | 94 | VeBetterDAO auto-voting and relayer system: contracts, relayer node, dashboard and fee mechanics. |
| frontend | 93 | Generic dApp frontend patterns: React Query, Turborepo, state management, Chakra UI, i18n and transaction UX. |
| create-vechain-dapp | 92 | Scaffold a VeChain dApp with Next.js, VeChain Kit, Chakra UI v3 and GitHub Pages deployment. |
| vechain-core | 91 | Core VeChain SDK use: fee delegation, multi-clause transactions, dual-token model and legacy migration. |
| vechain-react-native-dev | 85 | React Native VeWorld wallet integration with deep links, encryption and transaction signing. |
| indexer-core | 84 | VeChain indexer-core library: factory, runner, block vs logs indexing, rollback and integration. |
| x-2-earn-apps | 83 | Build X2Earn sustainability apps: reward distribution, sustainability proofs and app submission. |
| thor | 80 | VeChainThor node internals: architecture, consensus, built-in contracts, REST API, storage and P2P. |
| secure-github-actions | 78 | Harden GitHub Actions workflows with SHA pinning, least privilege and shell-injection defenses. |
| vebetterdao-navigators | 50 | VeBetterDAO Navigators: reward multipliers, delegation and navigator contract logic. |

The remaining 5 indexed listings range from 2 to 31 installs.

## Why This Matters for Hermes Agents

VeChain development spans Solidity contracts, node internals, indexers, governance and frontend dApps, and most of that knowledge is scattered across docs and reference repos. This suite packages it as small reference skills an agent loads per task, so a Hermes agent gets the exact fee-delegation, staking or governance patterns instead of reconstructing them from memory or web search.

Two of the highest-value skills are generic: grill-me interrogates a plan until shared understanding is reached, and secure-github-actions hardens CI against supply-chain and shell-injection risks, which matters before any public release. The scaffold skill, create-vechain-dapp, gives a working Next.js plus VeChain Kit plus Chakra UI base in one command.

Because the skills carry no runtime dependencies, they are cheap to install and safe to keep around; live on-chain data still flows through the VeChain MCP server rather than the skills themselves.

## Usage

| You say | What happens |
|---|---|
| "Scaffold a new VeChain dApp" | Loads create-vechain-dapp and boots a Next.js, VeChain Kit and Chakra UI project. |
| "Write and audit an ERC-20 contract" | Loads smart-contract-development for Solidity, Hardhat, testing and security review. |
| "Interview me on this plan before I commit" | Loads grill-me and walks every branch of the design until you agree. |
| "Add VeChain Kit wallet login to my frontend" | Loads vechain-kit for wallet connection, social login and hooks. |
| "Explain how Thor consensus works" | Loads thor and cites the node architecture, consensus and built-in contracts. |
| "Build an X2Earn app with sustainability proofs" | Loads x-2-earn-apps or vebetterdao for rewards, proofs and submission. |
| "Harden my GitHub Actions workflows" | Loads secure-github-actions and pins actions to full SHAs with least privilege. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/vechain/vechain-ai-skills/main/skills/vechain-kit/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/vechain/vechain-ai-skills/main/skills/secure-github-actions/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| grill-me | Pass | Pass | Pass |
| smart-contract-development | Pass | Pass | Pass |
| vechain-kit | Pass | Pass | Warn |
| vebetterdao | Pass | Pass | Pass |
| translate | Pass | Pass | Pass |
| stargate | Pass | Pass | Pass |
| auto-voting-relayers | Pass | Pass | Warn |
| frontend | Pass | Pass | Pass |
| create-vechain-dapp | Pass | Pass | Pass |
| vechain-core | Pass | Pass | Warn |
| vechain-react-native-dev | Pass | Pass | Warn |
| indexer-core | Pass | Pass | Pass |
| x-2-earn-apps | Pass | Pass | Fail |
| thor | Pass | Pass | Pass |
| secure-github-actions | Pass | Pass | Pass |
| vebetterdao-navigators | Pass | Pass | Pass |
| monkey | Pass | Pass | Warn |
| vechain-dev | Pass | Pass | Warn |
| prd | Pass | Fail | Pass |
| karpathy-guidelines | Pass | Pass | Pass |

The sample covers 20 of 21 indexed listings, with 52 Pass, 6 Warn and 2 Fail across the three scanners. The two Fail cells land in x-2-earn-apps (Snyk) and prd (Socket). ralph was not sampled, so check its skills.sh security page before relying on it.

## Limitations

- Snapshot data, verified 2026-12-26: 1,544 combined installs across 21 indexed listings; 15 GitHub stars; MIT; last pushed 2026-12-13. Counts drift over time.
- Only 20 of the 21 indexed listings carry a sampled security verdict; ralph is unreviewed here.
- The Cursor plugin bundles only the VeChain-specific skills; generic skills need Claude Code or the skills CLI.
- The skills document VeChainThor patterns; live on-chain data still requires the VeChain MCP server, which is not bundled.

## Related

- [Solidity Agent Kit - Solidity and DeFi Dev Skills Setup](/hermes/skills/catalog/0xlayerghost-solidity-agent-kit-setup)
- [Etherscan Skills - Blockchain Data Setup](/hermes/skills/catalog/etherscan-skills-setup)
- [MetaMask Agent Skills - Wallet and CLI Setup](/hermes/skills/catalog/metamask-agent-skills-setup)
- [NEAR Agent Skills - Blockchain and AI Cloud Setup](/hermes/skills/catalog/near-agent-skills-setup)
[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills a job needs with `--skill <name>` to keep the skill list short.
- Read the reference files first: each VeChain skill routes through its references subfolder for exact patterns.
- Keep the Cursor plugin for VeChain-specific work and use Claude Code or the CLI for generic skills.
- Pin GitHub Actions to full 40-character SHAs per secure-github-actions before any public release.
- Update frequently: the README recommends refreshing skills to stay current.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
