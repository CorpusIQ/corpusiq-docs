---
title: "Solidity DeFi Vault Rules - Smart Contract Security Setup"
description: "uniteassembly/solidity-defi-vault-rules: 23.3K combined installs across 8 listings; production Solidity, DeFi and Web3 security skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/uniteassembly-solidity-defi-vault-rules-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "solidity", "defi", "web3", "smart contracts"]
---

# Solidity DeFi Vault Rules - Setup Guide

**Source:** [uniteassembly/solidity-defi-vault-rules](https://www.skills.sh/uniteassembly/solidity-defi-vault-rules) via skills.sh - 23.3K combined installs across 8 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 4 stars, MIT license, `main` branch, last pushed 2027-01-01, eight domain skills each under `skills/<name>/` with a SKILL.md, package.json, references and a diagnostic script, 43 files.
**Category:** Web3 and blockchain smart contract security (Solidity, DeFi, EVM, crypto)
**Quality Tier:** 🟡 Yellow. 8 of 8 sampled skills, 3 scanners each: 23 Pass, 1 Warn, 0 Fail.

Unite Assembly's solidity-defi-vault-rules suite ships eight domain-native production Agent Skills covering Solidity smart contracts, DeFi vault accounting, Web3 client indexing, cryptocurrency market data, image pipelines, iOS and landing pages. Every skill pairs a SKILL.md with a zero-dependency Node.js diagnostic script (built-ins only, no npm install, no network calls, no subprocesses) plus architecture rules and a verification checklist.

The two most-installed skills are solidity and solidity-kit at 9,807 installs each, targeting Solidity 0.8.28 with Checks-Effects-Interactions, EIP-712 permits and pull-over-push payouts. The repository last pushed 2027-01-01, the same day as this snapshot.

## Installation

Install the full suite, list available skills, or install selectively:

```bash
npx skills add UniteAssembly/solidity-defi-vault-rules
npx skills add UniteAssembly/solidity-defi-vault-rules --list
npx skills add UniteAssembly/solidity-defi-vault-rules --skill defi
npx skills add UniteAssembly/solidity-defi-vault-rules --skill defi --skill solidity
```

Each skill's diagnostic script runs with plain Node.js and no install step, and supports `--json`, `--strict`, `--schema` and `--cwd <dir>`:

```bash
node --check skills/defi/scripts/check-defi.mjs
node skills/defi/scripts/check-defi.mjs --json --cwd .
node skills/defi/scripts/check-defi.mjs --schema --cwd .
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| solidity | 9,807 | Production Solidity 0.8.28 smart-contract engineering: Checks-Effects-Interactions, EIP-712 chain-bound signatures with monotonic nonces, pull-over-push ETH payouts and Foundry fuzz/invariant verification. |
| solidity-kit | 9,807 | Production EVM smart-contract kit for Solidity 0.8.28 with SafeERC20, EIP-1153 ReentrancyGuardTransient, Ownable2Step, strict Checks-Effects-Interactions and custom errors. |
| web3 | 3,416 | Production EVM Web3 client and indexing using viem fallback RPC transports, strict bigint wei arithmetic, confirmation-depth finality buffers, parent-hash reorg rollback and EIP-4361 SIWE authentication. |
| crypto | 109 | Production cryptocurrency market-data and execution engineering with fixed-point Decimal accounting, L2 orderbook slippage bounds, stale-quote circuit breakers and recvWindow-guarded HMAC-SHA256 signing. |
| defi | 60 | Production DeFi smart-contract architecture enforcing Checks-Effects-Interactions, SafeERC20 non-standard token handling, ERC-4626 inflation guards and Foundry stateful invariant testing. |
| image | 50 | Production image processing and media pipeline patterns: magic-byte validation, decompression-bomb pixel caps, EXIF stripping and bounded libvips streaming. |
| ios | 49 | Production iOS native patterns for Swift 6 strict concurrency, actor isolation, @Observable SwiftUI state, structured cancellation and Keychain-safe networking. |
| landing-page | 19 | Production landing-page architecture optimizing LCP <= 2.5s, CLS <= 0.1, INP <= 200ms, semantic conversion hierarchy, progressive HTML forms and zero-hydration static delivery. |

No indexed listings fall below the threshold; all 8 appear above.

## Why This Matters for Hermes Agents

Smart contracts are the highest-stakes code an agent writes, and the failure modes (reentrancy, ERC-4626 inflation, stale price quotes) are all avoidable when the invariants are stated up front. This suite gives a Hermes agent those invariants as small, domain-scoped skills it can load per task, so a DeFi vault review actually checks Checks-Effects-Interactions instead of summarizing Solidity syntax.

The diagnostic scripts are the notable part: they run with Node.js built-ins only, no install and no network, so an agent can run a baseline check on a workspace before touching anything. Each skill also ships an architecture-rules reference and a verification checklist, which turns "review this contract" into a checklist-driven pass rather than freeform advice.

For builders the cheap check matters: a zero-dependency preflight that catches a missing reentrancy guard or a pull-over-push violation costs nothing and runs before any deployment work. The web3 and crypto skills extend the same discipline to RPC failover, bigint wei arithmetic, orderbook slippage and exchange signing.

## Usage

| You say | What happens |
|---|---|
| "Review my ERC-4626 vault for inflation attacks" | Loads defi and checks inflation guards, SafeERC20 handling and Foundry invariant coverage. |
| "Harden this Solidity contract against reentrancy" | Loads solidity and applies Checks-Effects-Interactions, EIP-712 permits and pull-over-push payouts. |
| "Scaffold a secure EVM contract from scratch" | Loads solidity-kit and produces 0.8.28 code with SafeERC20, ReentrancyGuardTransient and Ownable2Step. |
| "Check my RPC setup for reorg safety" | Loads web3 and verifies fallback transports, finality buffers and parent-hash rollback handling. |
| "Add slippage bounds to my orderbook bot" | Loads crypto and applies fixed-point Decimal accounting and stale-quote circuit breakers. |
| "Run a baseline diagnostic on this workspace" | Runs the skill's zero-dependency check script and reports findings. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/UniteAssembly/solidity-defi-vault-rules/main/skills/solidity/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/UniteAssembly/solidity-defi-vault-rules/main/skills/defi/SKILL.md | head -8
```

After installing, run the skill's diagnostic with `--schema` to confirm the workspace baseline parses, then read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| solidity | Pass | Pass | Pass |
| solidity-kit | Pass | Pass | Pass |
| web3 | Pass | Pass | Pass |
| crypto | Pass | Warn | Pass |
| defi | Pass | Pass | Pass |
| image | Pass | Pass | Pass |
| ios | Pass | Pass | Pass |
| landing-page | Pass | Pass | Pass |

The sample covers 8 of 8 indexed listings, with 23 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn lands on crypto (Socket). No Fail cells, but re-check the skills.sh security pages for the skills you plan to rely on before production use.

## Limitations

- Snapshot data, verified 2027-01-01: 23,317 combined installs across 8 indexed listings; 4 GitHub stars; MIT; last pushed 2027-01-01. Counts drift over time.
- The repository is small and recent (4 stars), so treat it as community code and review the SKILL.md and check scripts before trusting them in production.
- Install commands use the UniteAssembly casing; the skills.sh source and URL use lowercase uniteassembly.
- Diagnostic scripts cover workspace baseline checks, not a substitute for a full audit or fuzz campaign.
- The image, ios and landing-page skills sit outside the Solidity/DeFi core but ship the same zero-dependency check pattern.

## Related

- [Solidity Agent Kit - Solidity and DeFi Dev Skills Setup](/hermes/skills/catalog/0xlayerghost-solidity-agent-kit-setup)
- [OpenZeppelin Skills - Secure Smart Contract Development](/hermes/skills/catalog/openzeppelin-skills-setup)
- [Bankr Skills - DeFi and Onchain Agent Toolkit](/hermes/skills/catalog/bankrbot-skills-setup)
- [MetaMask Agent Skills - Wallet and CLI Setup](/hermes/skills/catalog/metamask-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; the suite spans Solidity, Web3, image and iOS and most jobs need only one.
- Run the zero-dependency check script with `--schema` first; it needs no npm install and catches baseline problems fast.
- Pair solidity with solidity-kit for new contracts and defi for vault-specific invariants.
- Keep the diagnostic flags (`--json`, `--strict`, `--schema`) in the agent's toolbox so results are machine-readable.
- Review the architecture-rules reference before accepting a skill's advice on a live contract.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
