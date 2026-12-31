---
title: "BlockInt Skills - Blockchain Intelligence Skills Setup"
description: "agentic-reserve/blockint-skills: 0.8K combined installs across 45 listings; blockchain intelligence and on-chain investigation Agent Skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/agentic-reserve-blockint-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "blockchain", "on-chain", "defi", "mev"]
---

# BlockInt Skills - Setup Guide

**Source:** [agentic-reserve/blockint-skills](https://www.skills.sh/agentic-reserve/blockint-skills) via skills.sh - 0.8K combined installs across 45 indexed listings; first seen Dec 31, 2026 (morning sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-04-16, skills under `.cursor/skills/<name>/SKILL.md` (45 directories: 1 index plus 44 topical), 47 files.
**Category:** Blockchain intelligence and on-chain investigation (clustering, compliance, DeFi and MEV forensics, Solana security)
**Quality Tier:** 🟡 Yellow. 20 of 45 sampled skills, 3 scanners each: 51 Pass, 9 Warn, 0 Fail.

blockint-skills is a public set of Cursor Agent Skills from agentic-reserve for blockchain intelligence and on-chain investigation. The 45 indexed listings cover on-chain research, compliance and screening concepts, DeFi and MEV investigation patterns, Solana resources, Dune Sim and Dune Analytics doc routing, OSINT pointers, Katana web crawling, and selected security-research references. The blockchain-intelligence-playbook skill is the index that routes to the other 44 topical skills.

The skills are educational and evidence-first: they work from public chain data and OSINT, avoid claiming ground-truth identity from heuristics alone, and route to named external tools such as Chainalysis, Neodyme and Bellingcat rather than reimplementing them.

## Installation

```bash
npx skills add agentic-reserve/blockint-skills
```

List skill names without installing with `npx skills add agentic-reserve/blockint-skills --list`. Install specific skills by name, for example `npx skills add agentic-reserve/blockint-skills --skill blockchain-intelligence-playbook --skill crypto-investigation-compliance`. The skills live under `.cursor/skills/`, so you can also copy that directory into a project or symlink it for global use: `ln -sf /path/to/blockint-skills/.cursor/skills ~/.cursor/skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| crypto-investigation-compliance | 35 | Maps crypto crime categories and an ethical OSINT plus on-chain investigation workflow, with a victim-reporting posture. |
| on-chain-investigator-agent | 25 | On-chain forensics persona: traces flows, clusters addresses, reviews contracts and writes evidence-backed reports from public data. |
| katana-web-crawling | 21 | Guides ProjectDiscovery Katana for web crawling and spidering in recon and security testing. |
| sealevel-attacks-solana | 20 | Points to coral-xyz sealevel-attacks, Anchor examples of common Solana exploit patterns and mitigations. |
| address-clustering-attribution | 20 | Explains address-clustering heuristics, entity and label layers, attribution confidence and taint-style tracing. |
| mev-bot-infrastructure-analysis-agent | 19 | Maps observable MEV searcher behavior and infrastructure from public bundles, blocks and traces. |
| evm-solidity-defi-triage-agent | 19 | EVM Solidity DeFi triage from verified source or bytecode: access control, proxies, oracles, reentrancy. |
| crypto-market-structures | 19 | Descriptive concepts for max pain, crypto ETFs, arbitrage families and chart patterns. |
| chainalysis-sanctions-screening | 19 | Routes to the Chainalysis public Sanctions API and EVM oracle for address checks against OFAC listings. |
| solana-tracing-specialist | 18 | Solana-specific on-chain forensics: ATA resolution, SPL parsing, fund-flow graphs and clustering. |
| honeypot-detection-techniques | 18 | Assesses honeypot-style token risk from verified source, bytecode clues and on-chain history. |
| blockchain-intelligence-playbook | 18 | Index skill with a choosing-a-skill routing map across the whole blockint-skills bundle. |
| solana-defi-vulnerability-analyst-agent | 18 | Discovers and documents Solana DeFi protocol risks from public code and chain state. |
| flash-loan-exploit-investigator-agent | 18 | Investigates completed flash-loan and atomic DeFi incidents across EVM and Solana from public transactions. |
| solana-clustering-advanced | 17 | Advanced Solana address clustering with transaction graphs, temporal heuristics and optional ML validation. |
| risk-exposure-screening-concepts | 17 | Educational map of risk exposure screening taxonomies and screening template families. |
| on-chain-research-tokenomics | 17 | On-chain analysis for trading and research plus tokenomics basics and caveats. |
| neodyme-solana-security-workshop | 17 | Points to Neodyme's Solana Security Workshop and its mdBook source for hands-on attack and defense. |
| cross-chain-clustering-techniques-agent | 17 | Multi-chain wallet and entity clustering via bridge traces, wrapped-asset flows and heuristics. |
| sandwich-attack-investigator-agent | 17 | Investigates completed DEX sandwich MEV from public blocks and bundles, with slippage and profit estimates. |
| cmichel-smart-contract-auditor-guide | 17 | Points to cmichel.io on becoming an EVM smart contract auditor (learning path and FAQ, dated 2021). |

The remaining 24 indexed listings range from 14 to 16 installs.

## Why This Matters for Hermes Agents

On-chain investigation is exactly the kind of task where agents hallucinate: they cite wallet clusters, sanction statuses and exploit details from memory. This suite routes every claim to public chain data and named external tools, with ethics guardrails that keep the agent from asserting ground-truth identity from heuristics alone.

The index skill gives agents a routing map, so a broad request like "investigate this wallet" lands on the right focused skill instead of a generic answer. That matters because the 45 skills span EVM, Solana, MEV, DeFi, compliance, tokenomics and OSINT, and picking the wrong one wastes the whole trace.

Many skills are deliberately educational: they teach clustering heuristics, screening taxonomies and honeypot mechanics without pretending to be live vendor tooling, which keeps the agent's output scoped and honest. For a Hermes agent, the value is breadth in one installable repository rather than a single point capability.

## Usage

| You say | What happens |
|---|---|
| "Trace this wallet across chains" | Loads on-chain-investigator-agent and cross-chain clustering to follow bridge and wrapped-asset flows. |
| "Review this Solidity contract for risks" | Loads evm-solidity-defi-triage-agent and checks access control, proxies, oracles and reentrancy. |
| "Check if this address is sanctions-listed" | Loads chainalysis-sanctions-screening and routes to the public Sanctions API or EVM oracle. |
| "Was this a flash loan attack?" | Loads flash-loan-exploit-investigator-agent and reconstructs the borrow-execute-repay flow. |
| "Is this token a honeypot?" | Loads honeypot-detection-techniques and checks transfer gates, fees and blacklists. |
| "Which skill should I use for this" | Loads blockchain-intelligence-playbook and returns a routing recommendation. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/agentic-reserve/blockint-skills/main/.cursor/skills/blockchain-intelligence-playbook/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/agentic-reserve/blockint-skills/main/.cursor/skills/crypto-investigation-compliance/SKILL.md | head -8
```

After installing, check the skills are present under `.cursor/skills/` and read the playbook SKILL.md for the routing map.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| crypto-investigation-compliance | Pass | Pass | Warn |
| on-chain-investigator-agent | Pass | Pass | Pass |
| katana-web-crawling | Pass | Pass | Warn |
| sealevel-attacks-solana | Pass | Pass | Pass |
| address-clustering-attribution | Pass | Pass | Pass |
| mev-bot-infrastructure-analysis-agent | Pass | Pass | Pass |
| evm-solidity-defi-triage-agent | Pass | Pass | Warn |
| crypto-market-structures | Pass | Pass | Pass |
| chainalysis-sanctions-screening | Pass | Pass | Pass |
| solana-tracing-specialist | Pass | Pass | Warn |
| honeypot-detection-techniques | Pass | Pass | Pass |
| blockchain-intelligence-playbook | Pass | Pass | Warn |
| solana-defi-vulnerability-analyst-agent | Pass | Warn | Pass |
| flash-loan-exploit-investigator-agent | Pass | Pass | Pass |
| solana-clustering-advanced | Pass | Pass | Pass |
| risk-exposure-screening-concepts | Pass | Pass | Pass |
| on-chain-research-tokenomics | Pass | Pass | Warn |
| neodyme-solana-security-workshop | Pass | Pass | Pass |
| cross-chain-clustering-techniques-agent | Pass | Pass | Warn |
| sandwich-attack-investigator-agent | Pass | Pass | Warn |

The sample covers 20 of 45 indexed listings, with 51 Pass, 9 Warn and 0 Fail across the three scanners. Eight of the nine Warn cells are Snyk warnings on investigation and clustering skills, and one is a Socket warning on solana-defi-vulnerability-analyst-agent. The other 25 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-31: 773 combined installs across 45 indexed listings; 0 GitHub stars; MIT; last pushed 2026-04-16. Counts drift over time.
- The repository has 0 GitHub stars and a 2026-04-16 last-push date, so treat it as a low-adoption, possibly stale collection.
- Most skills are pointers to external tools and articles; the value is routing and framing, not bundled functionality.
- Install counts are low across the board (14 to 35), so this is a niche suite rather than a widely used one.
- Educational skills must not be read as legal sanctions determinations or as a substitute for live vendor tooling.

## Related

- [Kukapay Crypto Skills - Blockchain Operations Setup](/hermes/skills/catalog/crypto-skills-setup)
- [Nansen CLI - Onchain Data and Trading Skills Setup](/hermes/skills/catalog/nansen-ai-nansen-cli-setup)
- [Dune Skills - Onchain Data and Dashboard Setup](/hermes/skills/catalog/duneanalytics-skills-setup)
- [Secure Agent Playbook - OWASP AI Agent Security Setup](/hermes/skills/catalog/secure-agent-playbook-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start from the index skill (blockchain-intelligence-playbook) and let it route rather than guessing which of 45 skills to load.
- These skills are educational and read-only: never pass private keys or point them at a live exploit.
- Install only the skills you need with `--skill <name>` to keep the skill list short.
- Pair chainalysis-sanctions-screening with official government sanctions lists for any legal determination.
- Treat the 2026-04-16 last-push date as a staleness signal and re-verify any external tool URL before relying on it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
