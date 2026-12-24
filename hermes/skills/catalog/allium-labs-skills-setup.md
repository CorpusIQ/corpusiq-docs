---
title: "Allium Skills - Onchain Data Analysis Setup"
description: "allium-labs/skills: 5.2K combined installs across 13 listings; onchain analytics skills that teach agents to query Allium's 150-plus chains correctly."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/allium-labs-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "onchain data", "blockchain analytics", "sql"]
---

# Allium Skills - Setup Guide

**Source:** [allium-labs/skills](https://www.skills.sh/allium-labs/skills) via skills.sh - 5.2K combined installs across 13 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-10-30, skills live at `skills/<name>/` at the repo root with two Claude Code plugins under `plugins/allium-agent/` and `plugins/allium-analyst/`, 113 files.
**Category:** Onchain data analysis and blockchain analytics for agents
**Quality Tier:** 🟠 Orange. 13 of 13 sampled skills, 3 scanners each: 23 Pass, 11 Warn, 5 Fail.

Allium Skills (allium-labs/skills) teaches an agent to answer onchain questions correctly the first time: pick the right Allium table, use the right aggregation, and carry the right caveats instead of debugging bad SQL after the fact. The skills sit on top of the Allium MCP, which gives an agent live access to blockchain data across 150-plus chains.

The 13 indexed listings split into two independently installable Claude Code plugins. `allium-agent` bundles direct data access (the `allium` CLI plus partner skills from Alchemy), while `allium-analyst` bundles the analytical workflow: matching a question to a source, running a defensible investigation, and sector-specific pitfalls for RWA, stablecoins, bridges, DEX and lending. Every skill's real content lives in the flat `skills/` directory, and the plugins symlink back to it rather than copying.

## Installation

Install every skill from the skills.sh listing:

```bash
npx skills add allium-labs/skills --yes
```

Add `--skill <name>` to install a single skill instead. For Claude Code as a plugin, install one or both bundles:

```
/plugin marketplace add allium-labs/skills
/plugin install allium-agent@allium-labs
/plugin install allium-analyst@allium-labs
```

You need an Allium API key (register at app.allium.so) for the `allium-data` skill and the Allium MCP; the `allium-analyst` skills work through the Allium MCP if that is already configured.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| allium-data | 525 | Query blockchain data with the allium CLI: Explorer SQL analytics and Realtime lookups. |
| alchemy-agentic-gateway | 525 | Wire Alchemy into app code without an API key via x402 or MPP wallet auth. |
| alchemy-api | 525 | Wire Alchemy into app code with a standard API key: RPC, webhooks, wallets. |
| data-matching | 514 | Match a question to the right Allium table, metric or endpoint before writing SQL. |
| rwa-analysis | 512 | Analyze tokenized real-world assets: supply, AUM, holders, mint and burn. |
| lending-analysis | 510 | Analyze DeFi lending deposits, borrows, liquidations and utilization. |
| dex-analysis | 509 | Analyze DEX and AMM trades, liquidity, pricing and fee routing. |
| stablecoin-analysis | 508 | Analyze stablecoin volume, supply, holders and geographic usage. |
| allium-investigation | 506 | Run a defensible onchain investigation and save reproducible Explorer queries. |
| bridge-analysis | 506 | Analyze cross-chain bridge and messaging-protocol transfer volume and net flows. |
| allium-onchain-data | 48 | No counterpart in the current tree; an earlier onchain-data listing that predates the current layout. |
| allium-x402 | 36 | No counterpart in the current tree; an x402 micropayment listing that predates the current layout. |
| dune-to-allium | 8 | No counterpart in the current tree; a Dune-to-Allium migration listing that predates the current layout. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

Onchain analysis is exactly the kind of task where an agent produces a confident but wrong answer: the wrong table, a `sum` where a `last` was needed, or a stale schema. These skills encode the workflow an experienced analyst follows, so a Hermes agent can reproduce correct, citable results instead of guessing at SQL.

The split between `allium-agent` and `allium-analyst` is useful for builders: the agent plugin owns transport and data access, while the analyst plugin owns judgment, methodology, and the sector-specific double-counting and classification pitfalls that trip up real queries. You can load only the plugin a given workflow needs.

The sector playbooks (RWA, stablecoins, bridges, DEX, lending) are transferable reference material: even without the Allium MCP, the documented pitfalls describe how each market's data actually behaves, which is knowledge a builder can reuse against any onchain data source.

## Usage

| You say | What happens |
|---|---|
| "How has tokenized treasury supply grown this quarter?" | Loads rwa-analysis and runs a defensible query, then saves the Explorer link. |
| "Which table should I use for this metric?" | Loads data-matching and compares schema candidates before writing SQL. |
| "Trace this transfer across chains" | Loads bridge-analysis and handles direction and double-counting mechanics. |
| "Query wallet balances and prices now" | Loads allium-data and uses the CLI Realtime endpoint for fresh lookups. |
| "Investigate this wallet or protocol" | Loads allium-investigation and builds a method from a small test to a saved query. |
| "Compare two lending metrics tables" | Loads lending-analysis and applies the table-per-event-type join rules. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/allium-labs/skills/main/skills/allium-data/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/allium-labs/skills/main/skills/alchemy-api/SKILL.md | head -12
```

After installing, read a skill's frontmatter `description` to confirm the trigger wording, and verify your Allium API key is set before relying on any data skill.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| allium-data | Fail | Warn | Fail |
| alchemy-agentic-gateway | Pass | Warn | Fail |
| alchemy-api | Pass | Pass | Warn |
| data-matching | Pass | Pass | Warn |
| rwa-analysis | Pass | Pass | Warn |
| lending-analysis | Pass | Pass | Pass |
| dex-analysis | Pass | Pass | Warn |
| stablecoin-analysis | Pass | Pass | Warn |
| allium-investigation | Pass | Pass | Warn |
| bridge-analysis | Pass | Pass | Pass |
| allium-onchain-data | Pass | Pass | Pass |
| allium-x402 | Fail | Warn | Fail |
| dune-to-allium | Pass | Warn | Warn |

The sample covers all 13 indexed listings. Five Fail verdicts land on three skills: allium-data and allium-x402 fail both Gen Agent Trust Hub and Snyk, and alchemy-agentic-gateway fails Snyk. The remaining 11 Warns sit mostly in Socket and Snyk; the methodology playbooks all pass Gen Agent Trust Hub.

## Limitations

- Snapshot data, verified 2026-12-23: 5,232 combined installs across 13 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-10-30. Counts drift over time.
- The README states MIT, but the tree carries no LICENSE file, so treat licensing as unresolved.
- Three indexed listings (allium-onchain-data, allium-x402, dune-to-allium) have no counterpart in the current tree and were not fetchable as raw SKILL.md files.
- The data skills need an Allium API key or a configured Allium MCP; the analyst skills still want a live Allium connection for real queries.

## Related

- [Agentic QE Skills - Test Automation and Quality Engineering](/hermes/skills/catalog/agentic-qe-skills-setup)
- [Dune Skills - Onchain Data and Dashboard Setup](/hermes/skills/catalog/duneanalytics-skills-setup)
- [Etherscan Skills - Blockchain Data Setup](/hermes/skills/catalog/etherscan-skills-setup)
- [Nansen CLI - Onchain Data and Trading Skills Setup](/hermes/skills/catalog/nansen-ai-nansen-cli-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run data-matching before any analysis to lock the right source, then let the sector playbook plug into it.
- Install only the plugin you need: allium-agent for data access, allium-analyst for methodology.
- Keep the Alchemy partner skills separate in your mind: alchemy-api is for app code with a key, alchemy-agentic-gateway for keyless x402 or MPP access.
- Save Explorer queries as part of every investigation so results are reproducible and shareable.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
