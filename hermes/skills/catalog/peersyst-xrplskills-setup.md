---
title: "XRPL Skills - XRP Ledger Agent Skills Setup"
description: "peersyst/xrplskills: 1.7K combined installs across 4 listings; agent skills for XRPL builds with xrpl.js, XLS standards, xrpl-go and XRPL EVM."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/peersyst-xrplskills-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "xrp ledger", "xrpl", "blockchain", "xls standards", "xrpl evm"]
---

# XRPL Skills - Setup Guide

**Source:** [peersyst/xrplskills](https://www.skills.sh/peersyst/xrplskills) via skills.sh - 1.7K combined installs across 4 indexed listings; first seen Dec 31, 2026 (morning sweep)
**GitHub:** 3 stars, MIT license, `main` branch, last pushed 2026-05-22, one skill per folder under `skills/` (xrpl, xrpl-go, xrpl-standards, xrplevm) each with a SKILL.md, metadata.json and rules or references, 158 files.
**Category:** XRP Ledger development (xrpl.js and xrpl-go clients, XLS standards, XRPL EVM sidechain)
**Quality Tier:** 🟠 Orange. 4 of 4 sampled skills, 3 scanners each: 7 Pass, 2 Warn, 3 Fail.

peersyst/xrplskills is a small, focused set of four Agent Skills for the XRP Ledger ecosystem. Each skill loads on demand: the xrpl.js and xrpl-go client libraries, the full set of XLS standards, and the XRPL EVM sidechain. They follow the Agent Skills format and work with any agent that supports it, including Claude Code, Cursor and Codex.

The README frames the suite around the mistakes agents make on XRPL: crediting payments from the wrong field, signing without LastLedgerSequence, ignoring DestinationTag, treating any meta.TransactionResult as success, and hallucinating amendments that never shipped. The skills ship the actual spec text so the agent reads it instead of guessing.

## Installation

Install all four skills, or one by name:

```bash
npx skills add peersyst/xrpl-skills
npx skills add peersyst/xrpl-skills --skill xrpl
npx skills add peersyst/xrpl-skills --skill xrpl-go
npx skills add peersyst/xrpl-skills --skill xrpl-standards
npx skills add peersyst/xrpl-skills --skill xrplevm
```

The README spells the slug `peersyst/xrpl-skills`; the skills.sh source and GitHub repository use `peersyst/xrplskills` (no hyphen), so adjust the slug if the command does not resolve.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| xrpl | 658 | Rules and security patterns for xrpl.js in JavaScript and TypeScript: transactions, wallets, amounts, reads and audit. |
| xrpl-standards | 548 | Raw spec text for all XLS standards (XLS-1 through XLS-102), organized by topic, for implementing or reviewing any XRPL feature. |
| xrpl-go | 477 | Rules and security patterns for the Peersyst/xrpl-go client: clients, transaction autofill and signing, wallets, binary codec. |
| xrplevm | 13 | Reference for the XRPL EVM sidechain: Solidity deployment, chain IDs, RPC endpoints and Axelar bridging. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

XRPL is a ledger where the well-known failure modes are silent and costly: a payment credited from the wrong field, a transaction left pending without LastLedgerSequence, a deposit lost to a missing DestinationTag. A generic coding agent defaults to crypto patterns that trigger exactly these bugs. These skills package the guardrails, so a Hermes agent applies the correct rules before it writes the transaction.

The standards skill is the fix for stale training data. XRPL amendments ship on a schedule, and models are frozen: AMM, Credentials, DID and MPT are Final, but a model may still report them as in voting or as draft proposals. The skill ships the raw XLS spec text with current status, so the agent reads the spec rather than recalling a hallucinated one.

The EVM skill matters for builders who want smart contracts inside the XRP Ledger ecosystem. Most agents were trained before the XRPL EVM sidechain landed and default to Hooks or try to deploy Solidity to the L1 ledger. The skill gives chain IDs, RPC endpoints and the Axelar bridge so the agent targets the right chain.

## Usage

| You say | What happens |
|---|---|
| "Build an XRPL payment integration in JavaScript" | Loads xrpl and applies xrpl.js rules for amounts, transactions, wallets and signing. |
| "Review my Go code that talks to rippled" | Loads xrpl-go and checks clients, transaction autofill, reconnects and key handling. |
| "What does XLS-30 say about AMM?" | Loads xrpl-standards and reads the actual XLS-30 spec text with its current status. |
| "Deploy a Solidity contract on the XRP Ledger" | Loads xrplevm and gives chain IDs, RPC endpoints and the Axelar bridge steps. |
| "Audit this XRPL integration for footguns" | Loads the matching skill and checks partial payments, LastLedgerSequence, DestinationTag and key safety. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/peersyst/xrplskills/main/skills/xrpl/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/peersyst/xrplskills/main/skills/xrpl-go/SKILL.md | head -8
```

The xrpl-standards and xrplevm skills sit at the same `skills/<name>/SKILL.md` path on the `main` branch.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| xrpl | Pass | Pass | Warn |
| xrpl-standards | Fail | Pass | Pass |
| xrpl-go | Pass | Pass | Warn |
| xrplevm | Fail | Pass | Fail |

The sample covers 4 of 4 indexed listings, with 7 Pass, 2 Warn and 3 Fail across the three scanners. The Fail cells land in xrpl-standards (Gen Agent Trust Hub) and xrplevm (Gen Agent Trust Hub and Snyk); the Warn cells are Snyk on xrpl and xrpl-go. Review the xrpl-standards and xrplevm pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-31: 1,696 combined installs across 4 indexed listings; 3 GitHub stars; MIT; last pushed 2026-05-22. Counts drift over time.
- Two of the four skills carry a Fail verdict (xrpl-standards and xrplevm on Gen Agent Trust Hub), and xrpl and xrpl-go carry a Warn on Snyk, so re-check those before production use.
- The README install command uses the slug `peersyst/xrpl-skills`, while the skills.sh source and GitHub repository are `peersyst/xrplskills` (no hyphen).
- The suite is small (3 stars, last pushed 2026-05-22); it is a focused reference set rather than a large, frequently updated catalog.

## Related

- [Solana Dev Skill - Official Blockchain Development](/hermes/skills/catalog/solana-dev-skill-setup)
- [EthSkills - Ethereum Knowledge Base for Agents Setup](/hermes/skills/catalog/ethskills-setup)
- [Base Skills - Building on Base Agent Suite Setup](/hermes/skills/catalog/base-skills-setup)
- [Uniswap AI - DeFi Integration Skills Setup](/hermes/skills/catalog/uniswap-ai-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; only the client and sidechain a job actually touches need to be loaded.
- For any XLS question, ask the standards skill to read the spec text rather than trusting the model's recall.
- Treat a transaction as successful only when `meta.TransactionResult` is `tesSUCCESS`; the skills encode this and the other footguns.
- Load xrplevm for anything with Solidity inside an XRPL project so the agent targets the sidechain, not L1.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
