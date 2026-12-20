---
title: "BSC Contract Audit Skills - On-Chain Due Diligence"
description: "setyamickala/bsc-contract-audit-skill: 0.7K combined installs across 2 listings; on-chain audits for BSC tokens, NFTs and launch curves."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/setyamickala-bsc-contract-audit-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "blockchain", "smart contract", "security audit"]
---

# BSC Contract Audit Skills - Setup Guide

**Source:** [setyamickala/bsc-contract-audit-skill](https://www.skills.sh/setyamickala/bsc-contract-audit-skill) via skills.sh - 0.7K combined installs across 2 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 60 stars, MIT license, `main` branch, last pushed 2026-11-04, two skills at `skills/<name>/SKILL.md` each with `references/` and `scripts/` (15 files).
**Category:** Blockchain security / on-chain audit
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 2 Warn, 0 Fail.

BSC audit skills provide due diligence on BNB Smart Chain (chain id 56) as two complementary agent skills. The publisher, setyamickala, builds both around one discipline: evidence over claims, on-chain state over the homepage, and a block-pinned finding log that ends in a machine-readable decision line an agent wallet can gate on.

`bsc-contract-audit` reviews the asset and escrow side, covering tokens, NFT mints and deposit-refund lock-to-allocate escrows, and returns a 0 to 100 score with an avoid or review or pass verdict. `launch-curve-audit` reviews the sale mechanism pre-launch, modeling the price path of a bonding curve or tranche IEO and returning a ship or hold or block verdict. A full review of a trending launch usually runs both, with the curve audit handing off to the contract audit at graduation.

## Installation

```bash
npx skills add setyamickala/bsc-contract-audit-skill/skills/bsc-contract-audit
npx skills add setyamickala/bsc-contract-audit-skill/skills/launch-curve-audit
```

Set a BSC RPC endpoint for the read-only scripts:

```bash
export RPC_URL=https://bsc-rpc.publicnode.com
```

An optional `ETHERSCAN_KEY` enables Etherscan v2 source lookup. The scripts are dependency-free Python plus curl and jq, and run wherever the agent has a shell. No paid APIs are required; GoPlus is optional.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bsc-contract-audit | 340 | Evidence-based due-diligence audit for BSC tokens, NFT mints and lock-to-allocate escrows. |
| launch-curve-audit | 315 | Audit a token launch curve on BSC, pricing the path and returning a ship or hold or block verdict. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Crypto due diligence is full of claims that collapse under on-chain evidence, and a human reading a homepage cannot verify a honeypot, an unrenounced owner or an unlocked LP at a glance. These skills turn that into a repeatable procedure: reconstruct holder distribution from transfer logs, diff site claims against code, run a honeypot or mint simulation, and check privilege inventory, then score it.

The decision contract is the feature most worth copying. Every pre-trade audit ends in one line, `DECISION: GO | CAUTION | BLOCK`, with a reason, which a wallet agent can gate on directly. The two skills keep the mapping explicit, the stricter result wins on disagreement, and a fast check and a deep audit disagree cleanly rather than averaging into a false middle.

For a Hermes agent the workflow is also staged: a fast check gives a cheap screen, a deep audit gives the full register, and the block-pinned finding log makes every conclusion traceable to a specific block and query rather than a vibe.

## Usage

| You say | What happens |
|---|---|
| "Is this BSC token a scam or rug?" | Runs the contract audit for a score and an avoid or review or pass verdict. |
| "Is the LP locked? Did the owner renounce?" | Checks holder distribution, LP lock and owner privileges from on-chain state. |
| "Should I mint this NFT drop?" | Audits the mint for hidden mint, pause and blacklist privileges. |
| "Is this 24h lock-and-refund legit?" | Reviews the lock-to-allocate escrow and its refund path. |
| "Audit this launch before it opens" | Runs the curve audit for a ship or hold or block verdict with a finding register. |
| "Did they burn the LP? Can the owner change the curve?" | Prices the adversarial order book and runs lifecycle invariants. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/setyamickala/bsc-contract-audit-skill/main/skills/bsc-contract-audit/SKILL.md | head -12
```

After installing, run a fast check on a known contract address and confirm the output ends in a `DECISION: GO | CAUTION | BLOCK` line with a reason.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bsc-contract-audit | Pass | Pass | Warn |
| launch-curve-audit | Pass | Warn | Pass |

The sample covers 2 of 2 indexed listings. Gen Agent Trust Hub Passes on both; bsc-contract-audit carries a Snyk Warn and launch-curve-audit carries a Socket Warn, with no Fails. The scripts make RPC calls and fetch on-chain data, so review what endpoints they contact before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 655 combined installs across 2 indexed listings; 60 GitHub stars; MIT license; last pushed 2026-11-04. Counts drift over time.
- The README is explicit that the skills are reference only, not investment advice, and are not affiliated with or endorsed by Binance or Anthropic; a clean report is not a guarantee.
- On-chain state changes continuously, so a verdict is a snapshot at the block the finding log pins, not a durable promise.
- The scripts assume a shell with Python, curl and jq and a reachable BSC RPC; results depend on that endpoint's health and rate limits.
- The decision output is designed to gate an agent wallet, so wiring it into automated buy or mint flows is a high-stakes integration that should keep a human in the loop.

## Related

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the fast check first for a cheap screen, then the deep audit on anything that clears it.
- Treat the `DECISION` line as a gate input, not a substitute for reading the finding register behind it.
- Pin your own RPC and Etherscan key for reliable source lookup and holder reconstruction.
- Run both skills on a trending launch: the curve audit hands off to the contract audit at graduation.
- Record the block number the audit was pinned to, so the verdict can be re-verified if state changes.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
