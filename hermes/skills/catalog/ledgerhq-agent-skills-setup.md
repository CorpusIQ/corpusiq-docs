---
title: "Ledger Agent Skills - DMK and wallet-cli Setup"
description: "LedgerHQ/agent-skills: 0.4K combined installs across 4 listings; AI coding skills for Ledger developer tools, the DMK TypeScript SDK and wallet-cli."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ledgerhq-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "ledger", "crypto", "sdk"]
---

# Ledger Agent Skills - Setup Guide

**Source:** [ledgerhq/agent-skills](https://www.skills.sh/ledgerhq/agent-skills) via skills.sh - 0.4K combined installs across 4 indexed listings; first seen Dec 26, 2026 (morning sweep)
**GitHub:** 9 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-17, skills under `skills/dmk/` and `skills/wallet-cli-usage/` with a duplicate `skills/wallet-cli/` copy, 39 files.
**Category:** Ledger developer tooling (DMK SDK and wallet-cli skills for crypto and device management)
**Quality Tier:** 🟠 Orange. 4 of 4 sampled skills, 3 scanners each: 8 Pass, 3 Warn, 1 Fail.

LedgerHQ/agent-skills is the companion skills repository to the Ledger Developer Portal, teaching AI coding assistants how to use Ledger developer tools correctly. The four indexed skills split into two sets: three Device Management Kit (DMK) TypeScript SDK skills and one wallet-cli skill for Ledger hardware wallet operations.

The DMK skills cover implementation patterns (ledger-dmk-implementation), intent-to-API mapping (dmk-intent-vocabulary) and domain concepts such as Clear Signing, Secure Channel and BOLOS (dmk-business-logic). wallet-cli-usage covers sending, paying and transferring crypto from a Ledger with Agent Intent approval. The skills install into Cursor, Claude Code, Copilot, Windsurf and Cline.

## Installation

Install the DMK skill set and the wallet-cli skill with the skills CLI:

```bash
npx skills add ledgerhq/agent-skills -s ledger-dmk-implementation dmk-intent-vocabulary dmk-business-logic
npx skills add -g LedgerHQ/developer-ai-skills -s wallet-cli-usage
```

The README spells the wallet-cli source as `LedgerHQ/developer-ai-skills`, a different repo name than this repo's `ledgerhq/agent-skills`. As a Claude Code plugin (2.1.292 or later):

```bash
claude plugin install ledger --marketplace LedgerHQ/agent-skills
```

On older Claude Code versions, add the marketplace first with `claude plugin marketplace add LedgerHQ/agent-skills` then `claude plugin install ledger@ledger`. Codex:

```bash
codex plugin marketplace add LedgerHQ/agent-skills
codex plugin add ledger@ledger
```

Install the wallet-cli plugin this way or with `npx skills add`, not both, or the agent loads two copies.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| wallet-cli-usage | 116 | Run the official Ledger wallet-cli: send, pay or transfer crypto (ETH, ERC-20, BTC, SOL), plus balances, history, swap, staking and genuine check. |
| ledger-dmk-implementation | 104 | Implement against the DMK TypeScript SDK with code, platform and SDK reference patterns. |
| dmk-intent-vocabulary | 103 | Map natural language and developer intent to DMK components, operations and API methods. |
| dmk-business-logic | 103 | Explain DMK design rationale and domain concepts: Clear Signing, Secure Channel, BOLOS, sessions, transports and Genuine Check. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Ledger integrations are unforgiving: the wrong API, the wrong signing flow or a mistaken derivation path can move funds or brick a signing flow. These skills encode the knowledge that normally lives in code review comments and senior developer experience, so a Hermes agent calls the right APIs with the right constraints and error handling instead of improvising against a hardware wallet.

The intent-vocabulary skill is the bridge for agents: it maps informal requests ("send 0.01 ETH to this address") onto concrete DMK operations, which is exactly the gap where an LLM-driven agent drifts into a plausible-but-wrong API. The business-logic skill then explains why a concept works a certain way, grounding the agent's reasoning in the SDK's actual design.

wallet-cli-usage is the operational half: balances, transfers, swaps and genuine check all run through the official CLI, with Agent Intent proposing payments for approval on the device. The repository's legal notice is explicit that the skills are not a security audit and the developer owns the correctness of anything built with them, which is the right framing for builder teams.

## Usage

| You say | What happens |
|---|---|
| "Send 0.01 ETH to this address" | Loads wallet-cli-usage and runs the transfer through Ledger's wallet-cli. |
| "Pay 20 USDC to this address" | Loads wallet-cli-usage and pays with an ERC-20 token via wallet-cli. |
| "How do I sign a transaction with DMK" | Loads ledger-dmk-implementation and walks the SDK implementation patterns. |
| "What does Clear Signing mean" | Loads dmk-business-logic and explains the DMK domain concept. |
| "Map this request to the right DMK API" | Loads dmk-intent-vocabulary and resolves the intent to a DMK operation. |

## Verification

Confirm the two skill entry points exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/LedgerHQ/agent-skills/main/skills/wallet-cli-usage/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/LedgerHQ/agent-skills/main/skills/dmk/ledger-dmk-implementation/SKILL.md | head -8
```

After installing, check the skills are present in the agent's skills directory and read each `SKILL.md` frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| wallet-cli-usage | Pass | Pass | Fail |
| ledger-dmk-implementation | Pass | Pass | Warn |
| dmk-intent-vocabulary | Pass | Pass | Warn |
| dmk-business-logic | Pass | Pass | Warn |

The sample covers 4 of 4 indexed listings, with 8 Pass, 3 Warn and 1 Fail across the three scanners. The single Fail is wallet-cli-usage under Snyk, and the three DMK skills each carry a Snyk Warn. The README's legal notice stresses that these skills are not a security audit and that the developer is responsible for the security and correctness of any code built with them.

## Limitations

- Snapshot data, verified 2026-12-26: 426 combined installs across 4 indexed listings; 9 GitHub stars; Apache-2.0; last pushed 2026-12-17. Counts drift over time.
- The README's wallet-cli install command points at `LedgerHQ/developer-ai-skills`, a different repo name than this repo's `ledgerhq/agent-skills`.
- `wallet-cli-usage` appears twice in the tree (`skills/wallet-cli-usage/` and `skills/wallet-cli/wallet-cli-usage/`), so installing via both the plugin and `npx skills add` loads two copies.
- The README licenses the skills under Apache-2.0 but notes Ledger Wallet itself is MIT, and it disclaims any security audit, certification or warranty.
- The skills are only as current as Ledger's documentation; outputs are non-deterministic and may contain outdated information.

## Related

- [MetaMask Agent Skills - Wallet and CLI Setup](/hermes/skills/catalog/metamask-agent-skills-setup)
- [Zerion AI - Agent Wallet and Trading CLI Setup](/hermes/skills/catalog/zeriontech-zerion-ai-setup)
- [Etherscan Skills - Blockchain Data Setup](/hermes/skills/catalog/etherscan-skills-setup)
- [Solidity Agent Kit - Solidity and DeFi Dev Skills Setup](/hermes/skills/catalog/0xlayerghost-solidity-agent-kit-setup)
[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the wallet-cli plugin once, via the plugin or `npx skills add`, not both.
- Treat wallet operations as approval-gated: Agent Intent proposes, the device approves.
- Pair dmk-intent-vocabulary with ledger-dmk-implementation so informal requests land on the right API.
- Read the DMK reference files (code, platform and SDK patterns) before implementing.
- Re-check the Ledger Agent Intent terms of use before shipping anything that moves funds.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
