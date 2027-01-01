---
title: "Flare AI Skills - Flare Blockchain Development Setup"
description: "flare-foundation/flare-ai-skills: 0.7K combined installs across 6 listings; agent skills for Flare development, FTSO, FAssets and Smart Accounts."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/flare-foundation-flare-ai-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "flare", "blockchain", "solidity"]
---

# Flare AI Skills - Setup Guide

**Source:** [flare-foundation/flare-ai-skills](https://www.skills.sh/flare-foundation/flare-ai-skills) via skills.sh - 0.7K combined installs across 6 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 22 stars, MIT license, `main` branch, last pushed 2026-12-16, one skill per folder under `skills/` (each `<name>-skill` with `SKILL.md` plus `reference.md` and example scripts), 56 files.
**Category:** Flare blockchain development (FTSO, FAssets, Smart Accounts, Data Connector, Confidential Compute)
**Quality Tier:** 🟠 Orange. 6 of 6 sampled skills, 3 scanners each: 12 Pass, 2 Warn, 4 Fail.

flare-foundation/flare-ai-skills is the official Flare Foundation skill collection for building on Flare, an EVM-compatible layer 1 with enshrined oracles. Six skills cover the platform's protocol surface: general Flare knowledge, the FTSO price-feed oracle, the FAssets wrapped-token bridge, the Flare Data Connector for cross-chain attestations, Smart Accounts for XRPL users, and Confidential Compute TEE extensions.

Each skill pairs a `SKILL.md` with a `reference.md` of Flare Developer Hub links and, for the code-heavy skills, example Solidity and TypeScript scripts. The repository doubles as a Claude Code plugin marketplace, so the same skills install through skills.sh, a plugin marketplace, or a manual folder copy.

## Installation

The quickest path is to just prompt any skills-compatible agent:

```text
Install the https://github.com/flare-foundation/flare-ai-skills skill
```

Install individual skills through skills.sh:

```bash
npx skills add https://github.com/flare-foundation/flare-ai-skills --skill flare-general
npx skills add https://github.com/flare-foundation/flare-ai-skills --skill flare-ftso
npx skills add https://github.com/flare-foundation/flare-ai-skills --skill flare-fassets
```

As a Claude Code plugin, add the marketplace and install each skill:

```text
/plugin marketplace add flare-foundation/flare-ai-skills
/plugin install flare-general@flare-ai-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| flare-fassets | 127 | Wrapped tokens (FXRP, FBTC, FDOGE) with minting, redemption, agents, collateral and contract integration. |
| flare-general | 124 | General Flare knowledge: core protocols, networks, chain IDs, RPC endpoints, faucets and developer tooling. |
| flare-smart-accounts | 121 | Account abstraction so XRPL users interact with Flare without owning FLR. |
| flare-fdc | 119 | Flare Data Connector attestations, request flow, Merkle proofs and contract verification. |
| flare-ftso | 117 | FTSO block-latency price feeds, anchor feeds, feed IDs, onchain and offchain consumption. |
| flare-fcc | 66 | Flare Confidential Compute TEE extensions, instructions vs direct actions and the fce CLI flow. |

No indexed listings fall below the table cutoff; all 6 appear above.

## Why This Matters for Hermes Agents

Flare's value is its enshrined protocols, and those are exactly the parts a general-purpose model gets wrong: chain IDs, RPC endpoints, the FTSO feed contract interface and the FDC attestation flow all post-date training and change quickly. These skills pin the current canonical answers and point at the Developer Hub, so an agent quotes the source instead of memory.

For builders, the suite shows how to structure protocol knowledge so it stays current: one skill per protocol, a shared reference file for links, and example scripts for the integration points that actually fail in practice, like feed consumption and minting transactions.

The spread of security verdicts is worth reading before you trust it: several skills carry Fail cells, so treat the collection as reference material to review rather than as pre-vetted code.

## Usage

| You say | What happens |
|---|---|
| "Set up a Hardhat project for Flare" | Loads flare-general and applies the current EVM setup and tooling. |
| "Read FTSO price feeds in Solidity" | Loads flare-ftso and uses FtsoV2Interface and ContractRegistry resolution. |
| "Mint FXRP step by step" | Loads flare-fassets and walks reserve, pay, proof and execute. |
| "Request an EVMTransaction attestation" | Loads flare-fdc and verifies the proof in a contract. |
| "Send a custom instruction from XRPL" | Loads flare-smart-accounts and encodes the XRPL transaction. |
| "Deploy a TEE extension" | Loads flare-fcc and uses the fce CLI for deploy and attestation. |

## Verification

Confirm two skill files exist on the `main` branch before installing (folders carry a `-skill` suffix):

```bash
curl -fsSL https://raw.githubusercontent.com/flare-foundation/flare-ai-skills/main/skills/flare-general-skill/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/flare-foundation/flare-ai-skills/main/skills/flare-fassets-skill/SKILL.md | head -8
```

After installing, confirm the skill landed in the agent's skills directory and read its `SKILL.md` frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| flare-fassets | Pass | Pass | Fail |
| flare-general | Fail | Pass | Fail |
| flare-smart-accounts | Pass | Pass | Pass |
| flare-fdc | Pass | Pass | Warn |
| flare-ftso | Pass | Warn | Pass |
| flare-fcc | Pass | Pass | Fail |

Across the 6 sampled skills there are 12 Pass, 2 Warn and 4 Fail. The Fail cells land on flare-fassets and flare-fcc (Snyk) and flare-general (Gen Agent Trust Hub and Snyk); flare-fdc (Snyk) and flare-ftso (Socket) carry the two Warns. Several skills bundle Solidity and TypeScript scripts, so review the Snyk findings before using them in production.

## Limitations

- Snapshot data, verified 2027-01-01: 674 combined installs across 6 indexed listings; 22 GitHub stars; MIT; last pushed 2026-12-16. Counts drift over time.
- The skills.sh listing has no per-skill descriptions, so the table's Use For cells are grounded in the GitHub README.
- The indexed skill names (flare-general) differ from the folder names (flare-general-skill) by a `-skill` suffix.
- Several skills carry Fail security verdicts; treat the collection as reference material to review, not pre-vetted code.
- Example scripts need Node tooling (ethers, ts-node or Hardhat) to run.

## Related

- [Solidity Agent Kit - Solidity and DeFi Dev Skills Setup](/hermes/skills/catalog/0xlayerghost-solidity-agent-kit-setup)
- [OpenZeppelin Skills - Secure Smart Contract Development](/hermes/skills/catalog/openzeppelin-skills-setup)
- [MetaMask Agent Skills - Wallet and CLI Setup](/hermes/skills/catalog/metamask-agent-skills-setup)
- [NEAR Agent Skills - Blockchain and AI Cloud Setup](/hermes/skills/catalog/near-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with flare-general for chain IDs and RPC endpoints before any protocol-specific work.
- Reference the flare contracts through ContractRegistry rather than hardcoding addresses.
- Verify FDC attestation proofs onchain before trusting offchain data.
- Use the plugin marketplace install when the whole team shares one Claude Code config.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
