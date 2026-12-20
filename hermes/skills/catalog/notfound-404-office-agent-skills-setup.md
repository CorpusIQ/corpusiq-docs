---
title: "404 Office Agent Skills - BSC Private Wallet CLI Setup"
description: "notfound-404-office/agent-skills: 1.0K combined installs across 1 listing; operate 404 private wallets on BSC with a bundled CLI."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/notfound-404-office-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "bsc", "wallet", "defi", "zero-knowledge"]
---

# 404 Office Agent Skills - Setup Guide

**Source:** [notfound-404-office/agent-skills](https://www.skills.sh/notfound-404-office/agent-skills) via skills.sh - 1.0K combined installs across 1 indexed listing; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 0 stars, Apache-2.0 license, `main` branch, last pushed 2026-10-26, a single skill at `404-agent-wallet/SKILL.md` with scripts, an SDK and zero-knowledge circuits (213 files).
**Category:** Blockchain / wallet operations
**Quality Tier:** 🟡 Yellow. No parsed skills.sh verdicts for the sampled skill; treat as community code pending your own review.

404 Office Agent Skills is a single-skill repository, 404-agent-wallet, that lets an agent operate 404 private wallets and authorization packets on BSC through a bundled local CLI. The skill covers encrypted seed custody, wallet history recovery, zero-knowledge transaction preparation and cancellation, batch purchase quotes and packet inspection.

The skill also integrates with the Binance Agentic Wallet for preview and confirmed execution, and ships a TypeScript SDK plus Noir zero-knowledge circuits under the `sdk/` directory. With no stars and no parsed security verdicts, it is early-stage community code that should be reviewed before production use.

## Installation

The repository's GitHub metadata did not include a README, so no install commands are documented here. The skills.sh listing command is:

```bash
npx skills add notfound-404-office/agent-skills
```

The skill itself is at `404-agent-wallet/SKILL.md` with a `scripts/` directory and a `package.json`, so after installing, read the SKILL.md and the bundled `references/usage.md` for the CLI commands before running anything. Review the wallet and SDK scripts before use, since no skills.sh security verdicts are available.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| 404-agent-wallet | 1,009 | Operate 404 private wallets and authorization packets on BSC: encrypted seed custody, history recovery, ZK transaction prep and cancellation, batch quotes, and Binance Agentic Wallet execution. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Wallet operations are exactly the kind of task where an agent needs a deterministic local CLI instead of hand-rolled RPC calls. The 404-agent-wallet skill wraps seed custody, zero-knowledge proof preparation and transaction submission behind named commands, which gives an agent a repeatable path for private 404 wallet actions rather than prompting its way through a blockchain SDK.

The bundled SDK also encodes the on-chain specifics (BSC mainnet circuits, hold and transfer flows, market and pool contracts) so the skill can prepare and void actions without re-deriving the protocol each time. For a builder, the interesting part is the pattern: a SKILL.md that delegates to auditable local scripts, with references for usage and a test suite alongside the CLI.

The risk profile matches the domain. Wallet code moves real value, and this repo has no parsed security verdicts and no stars, so any integration should be gated on reading the scripts and confirming the custody model before use.

## Usage

| You say | What happens |
|---|---|
| "Create a 404 wallet" | Runs the bundled setup to create a wallet with encrypted seed custody. |
| "Restore my 404 wallet from seed" | Recovers wallet history through the local CLI. |
| "Quote a batch purchase" | Prepares a human-readable quote for the batch purchase. |
| "Void a pending 404 action" | Prepares or voids the 404 action through the transaction flow. |
| "Show my balances and history" | Inspects balances, orders and history through the CLI. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/notfound-404-office/agent-skills/main/404-agent-wallet/SKILL.md | head -20
```

After installing, read `404-agent-wallet/references/usage.md` and run the CLI's own help or test files before executing any on-chain action. There is no upstream runtime to verify beyond the skill and its scripts.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| 404-agent-wallet | not parsed | not parsed | not parsed |

skills.sh returned no parsed verdicts for the single sampled skill across any of the three scanners, so there is no automated security signal to lean on. Because the skill handles wallet seeds and prepares on-chain transactions, review the scripts and SDK manually before using it with real funds.

## Limitations

- Snapshot data, verified 2026-12-19: 1,009 combined installs across 1 indexed listing; 0 GitHub stars; Apache-2.0 license; last pushed 2026-10-26. Counts drift over time.
- The GitHub metadata did not include a README, so install and usage details beyond the SKILL.md description are not verified here.
- No skills.sh security verdicts parsed for the skill; the Fail and Warn counts are all zero only because no scanner returned a result.
- The skill handles real wallet operations and ZK proofs on BSC, so test on a non-custodial or low-value setup first.
- The repository bundles generated build artifacts and zero-knowledge circuits, which makes the tree large and harder to audit quickly.

## Related

- [Bankr Skills - DeFi and Onchain Agent Toolkit](/hermes/skills/catalog/bankrbot-skills-setup)
- [Coinbase Agentic Wallet - USDC Payments Skill](/hermes/skills/catalog/coinbase-agentic-wallet-setup)
- [MetaMask Agent Skills - Wallet and CLI Setup](/hermes/skills/catalog/metamask-agent-skills-setup)
- [OKX OnchainOS Skills - Wallet & DEX Setup](/hermes/skills/catalog/okx-onchainos-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read `references/usage.md` and the CLI help before the first on-chain command.
- Use a fresh or low-value wallet until you have reviewed the custody and transaction scripts.
- Treat the `sdk/dist` build artifacts as generated code; audit the source under `sdk/bsc-mainnet/circuits/` instead.
- Keep seed material out of prompts and logs; the skill's encrypted custody path is the intended way to handle it.
- Confirm the Binance Agentic Wallet preview before submitting a confirmed execution.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
