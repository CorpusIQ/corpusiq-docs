---
title: "Etherscan Skills - Blockchain Data Setup"
description: "Setup guide for etherscan/skills: 0.7K combined installs across 4 indexed listings; Etherscan API workflows for contract review and transaction debugging."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/etherscan-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "ethereum", "etherscan", "blockchain"]
---

# Etherscan Skills - Blockchain Data Setup

**Source:** [etherscan/skills](https://www.skills.sh/etherscan/skills) via skills.sh - 0.7K combined installs across 4 indexed listings; first seen December 2026 (Dec 13, 2026 evening sweep)

**GitHub:** 89 stars, MIT, `main` branch, last pushed 2026-11-04. Four skills live under `skills/<name>/SKILL.md`, each bundling its own references and, where needed, schema validators and helper scripts.

**Category:** Blockchain data (Etherscan API, contract review, transaction debugging)

**Quality Tier:** 🟡 Yellow. 4 of 4 sampled skills, 3 scanners each: 7 Pass, 5 Warn, 0 Fail.

etherscan/skills turns raw Etherscan API responses into structured, verifiable output, so an agent never invents an address, amount or transaction hash. Every value comes from a live API call, and each skill ships its own references, schemas and helper scripts.

The four listings cover navigating Etherscan interfaces, tracing on-chain money flow, reviewing verified deployed contracts and debugging individual transactions.

## Installation

Install every skill in the repo:

```bash
npx skills add etherscan/skills
```

Or install a single skill:

```bash
npx skills add etherscan/skills --skill etherscan
npx skills add etherscan/skills --skill etherscan-contract-review
npx skills add etherscan/skills --skill etherscan-flow
npx skills add etherscan/skills --skill etherscan-transaction-debugger
```

A skill is just a folder with a `SKILL.md`, so no package manager is required. Clone the repo and copy any skill folder into your agent's skills directory (for example, `~/.claude/skills/`):

```bash
git clone https://github.com/etherscan/skills.git etherscan-skills
cp -r etherscan-skills/skills/etherscan ~/.claude/skills/
```

Or download the ZIP from GitHub, unzip it, and copy the folders under `skills/` into your skills directory, keeping each `SKILL.md` at its folder root.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| etherscan-flow | 234 | Trace on-chain money flow and write an Etherscan Flow Case JSON file (nodes and edges). |
| etherscan | 169 | Navigate Etherscan website features, API endpoints, CLI commands, and MCP tools. |
| etherscan-contract-review | 162 | Review and explain a verified deployed EVM smart contract from an address and chain. |
| etherscan-transaction-debugger | 135 | Analyze and explain one or two EVM transactions from live Etherscan data. |

All 4 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

On-chain work is high-stakes: a single mistyped address or invented amount turns a report into misinformation. These skills force every address, amount and transaction hash to come from a live Etherscan API response, so a Hermes agent reports verifiable facts instead of plausible guesses.

etherscan-flow is the most-installed skill and encodes the highest-value habit: tracing money movement as a structured JSON case with nodes and edges rather than free-form narration. etherscan-contract-review and etherscan-transaction-debugger map to the two questions developers ask most, while etherscan acts as the navigation layer that picks the right interface for each task.

Each skill states when to trigger, so an agent handed a transaction hash or contract address applies the right workflow automatically.

## Usage

| You say | What happens |
|---|---|
| "Trace this transaction: 0x..." | etherscan-flow traces the money flow and writes a Flow Case JSON file. |
| "Follow the money from this address" | etherscan-flow reconstructs the movement from a live API trace. |
| "What does this contract do?" | etherscan-contract-review explains architecture, roles and asset movement. |
| "Why did this transaction fail?" | etherscan-transaction-debugger reconstructs the execution path and the revert. |
| "Show ENS DAO's income and spending" | etherscan-flow builds a business profile from live data. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/etherscan/skills/main/skills/etherscan-contract-review/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| etherscan-flow | Pass | Pass | Warn |
| etherscan | Pass | Pass | Warn |
| etherscan-contract-review | Pass | Pass | Warn |
| etherscan-transaction-debugger | Pass | Warn | Warn |

The sample covers 4 of the 4 indexed listings.

## Limitations

- Snapshot data, verified Dec 13, 2026: 700 combined installs across 4 indexed listings; 89 GitHub stars; MIT; last pushed 2026-11-04. Counts drift over time.
- The skills need Etherscan credentials (the official CLI, Etherscan MCP, or an API key) to return live data; without one the workflows stall.
- etherscan-transaction-debugger is the only sampled skill with a Warn from Socket; review its bundled Python scripts before trusting automated output.
- etherscan-contract-review is a developer-oriented review, not a security audit or safety certification, so it should not be treated as one.
- etherscan-transaction-debugger is not intended for broad wallet investigations or full contract audits.

## Related

- [Pashov Audit Skills - Solidity Security Auditing](/hermes/skills/catalog/pashov-skills-setup)
- [Stellar Dev Skill - Stellar Blockchain Development Setup](/hermes/skills/catalog/stellar-stellar-dev-skill-setup)
- [Hummingbot Skills - Market-Making and Arbitrage Setup](/hermes/skills/catalog/hummingbot-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer the official Etherscan CLI or Etherscan MCP for credentials, and avoid pasting API keys inline in prompts.
- For a transaction hash or address, let the agent auto-select etherscan-flow or etherscan-transaction-debugger rather than forcing a skill.
- Keep the Flow Case JSON output from etherscan-flow as the evidence artifact, not just a summary, when a case must be auditable.
- Use etherscan-contract-review for onboarding and integration triage, and route anything security-critical to a dedicated audit.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
