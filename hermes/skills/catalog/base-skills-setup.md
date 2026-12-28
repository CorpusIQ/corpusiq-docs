---
title: "Base Skills - Building on Base Agent Suite Setup"
description: "base/skills: 1.8K combined installs across 4 indexed listings; agent skills to connect to Base, deploy contracts, register agents and run nodes."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/base-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "base", "onchain", "smart contracts"]
---

# Base Skills - Setup Guide

**Source:** [base/skills](https://www.skills.sh/base/skills) via skills.sh - 1.8K combined installs across 4 indexed listings; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 124 stars, MIT license, `master` branch, last pushed 2026-10-27, skills in `.claude/skills/skill-creator` and `skills/<name>` with references and scripts, 33 files.
**Category:** Web3 and onchain development (Base L2 network access, contract deployment, builder codes, agent registration, node operation)
**Quality Tier:** 🟠 Orange. 4 of 4 sampled skills, 3 scanners each: 7 Pass, 3 Warn, 2 Fail.

base/skills is the official Agent Skills repository for Base, the Ethereum layer-2 network from Coinbase. The indexed listings let AI agents connect to Base, deploy contracts, register agents, and run nodes. The repository publishes through agentskills.io and is indexed on skills.sh.

The README recommends two consolidated skills (build-on-base and vibenet) that pull detailed references only when needed. Two indexed listings predate the current tree: base-mcp was renamed to wallet-mcp and later removed, and building-with-base-account was folded into build-on-base.

## Installation

Install everything, or one skill by name:

```bash
npx skills add base/skills
npx skills add base/skills --skill build-on-base
```

The README also lists `npx skills add base/skills --skill vibenet` for the Base Vibes devnet skill.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| skill-creator | 570 | Guide for creating or updating a skill that extends an agent with specialized knowledge, workflows or tool integrations. |
| base-mcp | 502 | Deprecated wallet-mcp skill: Base MCP server access for wallet, portfolio, sending, swapping, signing, x402 payments and batched contract calls. |
| build-on-base | 419 | Complete Base development playbook: network config, contract deployment, ERC-8021 builder codes, agent registration and node operation. |
| building-with-base-account | 357 | Base Account SDK (ERC-4337 smart wallet): Sign in with Base, Base Pay, Paymasters, Sub Accounts, Spend Permissions and Prolinks. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Base-specific work is full of exact values an agent should not guess: RPC URLs, chain IDs (8453 for mainnet, 84532 for Sepolia), ERC-8021 builder-code suffixes, and faucet endpoints. A Hermes agent that reaches for these from memory will often get one wrong, and a wrong chain ID or RPC endpoint fails silently. This suite pins those values in skill references.

The consolidated build-on-base skill is the pragmatic default: it loads one entry point and pulls references only for the task, so a Hermes agent gets the full playbook without a long always-loaded context. The skill-creator skill is useful in the other direction, giving an agent the packaging and validation scripts to ship its own skills.

Two of the four indexed listings are stale: base-mcp and building-with-base-account no longer exist in the tree. A Hermes agent that installs them by name today may get nothing, so routing toward build-on-base (or wallet-mcp for wallet work) matters.

## Usage

| You say | What happens |
|---|---|
| "Deploy my contract to Base Sepolia" | Loads build-on-base for Foundry deploy, forge create, BaseScan verification and the CDP faucet. |
| "How do I connect to Base mainnet?" | Loads build-on-base network reference for RPC URLs and chain IDs. |
| "Register my trading bot with builder code attribution" | Loads build-on-base agent registration and ERC-8021 attribution wiring. |
| "Run a Base node" | Loads build-on-base node operation for Reth setup, hardware and self-hosted RPC. |
| "Create an EIP-8130 smart account on vibenet" | Loads the vibenet skill for native account abstraction and 200ms blocks. |
| "Create a new skill for my team" | Loads skill-creator for workflows, references and the packaging scripts. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/base/skills/master/skills/build-on-base/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/base/skills/master/.claude/skills/skill-creator/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| skill-creator | Fail | Pass | Pass |
| base-mcp | Fail | Warn | Warn |
| build-on-base | Pass | Pass | Pass |
| building-with-base-account | Pass | Pass | Warn |

The sample covers all 4 indexed listings, with 7 Pass, 3 Warn and 2 Fail across the three scanners. The two Fail cells land in skill-creator and base-mcp on Gen Agent Trust Hub; the three Warn cells land in base-mcp (Socket and Snyk) and building-with-base-account (Snyk).

## Limitations

- Snapshot data, verified 2026-12-27: 1,848 combined installs across 4 indexed listings; 124 GitHub stars; MIT; last pushed 2026-10-27. Counts drift over time.
- base-mcp and building-with-base-account carry install counts but have no counterpart in the current tree: base-mcp was renamed to wallet-mcp and removed, and building-with-base-account was folded into build-on-base.
- The repository branch is `master`, not `main`, so raw file URLs must use `master`.
- vibenet appears in the tree and README but is not an indexed listing, so its install count is not tracked here.

## Related

- [Kukapay Crypto Skills - Blockchain Operations Setup](/hermes/skills/catalog/crypto-skills-setup)
- [Dune Skills - Onchain Data and Dashboard Setup](/hermes/skills/catalog/duneanalytics-skills-setup)
- [Hedera Skills - Hedera Web3 Dev Tools Setup](/hermes/skills/catalog/hedera-skills-setup)
- [Allium Skills - Onchain Data Analysis Setup](/hermes/skills/catalog/allium-labs-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; build-on-base pulls references only when the task needs them.
- Route most Base work to build-on-base, which consolidates network, contracts, attribution, agent registration and nodes.
- Keep raw review URLs on the `master` branch; `main` returns 404.
- For wallet work, use wallet-mcp rather than the removed base-mcp listing.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
