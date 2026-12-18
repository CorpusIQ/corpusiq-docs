---
title: "Dune Skills - Onchain Data and Dashboard Setup"
description: "duneanalytics/skills: 1.9K combined installs across 2 listings; query blockchain and onchain data via the Dune CLI."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/duneanalytics-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "blockchain data", "onchain analytics", "dunesql", "dashboards"]
---

# Dune Skills - Setup Guide

**Source:** [duneanalytics/skills](https://www.skills.sh/duneanalytics/skills) via skills.sh - 1.9K combined installs across 2 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 58 stars, MIT license, `main` branch, last pushed 2026-11-30, skill at `skills/dune/SKILL.md` with a `references/` directory and `skills/shared/cli-install.md` (18 files).
**Category:** Blockchain data / onchain analytics
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 1 Warn, 1 Fail.

Dune Skills is Dune Analytics' collection of Agent Skills for its blockchain data platform. The dune skill drives the Dune CLI for querying onchain data via DuneSQL, searching decoded contract tables, and managing saved queries, visualizations, dashboards, folders, schedules, query alerts, materialized views, contract decoding submissions and credit usage.

The skill is contextual and auto-loads from conversation: it fires on requests like "query Dune", "search Dune datasets", "run a Dune query", "create a dashboard" or "alert me". Its knowledge is split across a references directory (contract decoding, dashboard management, query execution, schedules and alerts, and more), so the agent loads only the section it needs.

## Installation

The README documents an `npx skills` install plus Cursor and manual paths:

```bash
npx skills add duneanalytics/skills
```

For Cursor, add via Settings > Rules > Add Rule > Remote Rule (Github) with `duneanalytics/skills`. For a manual install, clone the repo and copy the skill folders into the agent's skill directory (`~/.claude/skills/` for Claude Code, `~/.cursor/skills/` for Cursor, `~/.config/opencode/skills/` for OpenCode, `~/.codex/skills/` for Codex).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| dune | 1,219 | Querying blockchain and onchain data via the Dune CLI: DuneSQL, dataset discovery, queries, charts, dashboards, schedules, alerts, materialized views, contract decoding and credit monitoring. |
| sim | 676 | Indexed listing with no matching skills/<name>/SKILL.md in the current tree; the repo carries only skills/dune/. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Onchain data has a steep access curve: raw RPC calls, contract ABI decoding and event-log queries are slow to build by hand. The dune skill wraps the Dune CLI's surface, so an agent can answer "how many tokens moved through this pool" or "create a dashboard for this wallet" without hand-rolling an indexer.

For Hermes agents the references layout matters: contract decoding, query execution, dashboard management and schedule-and-alert docs live in separate files loaded on demand, which keeps context usage bounded. The install is a standard Agent Skills pattern, and the README also lists Cursor, OpenCode and Codex paths.

The clear caution is the account itself: Dune is a platform whose queries consume credits, and the dune skill carries a Snyk Fail verdict, so review the skill and CLI before wiring it to a live account.

## Usage

| You say | What happens |
|---|---|
| "How many USDC moved through this pool last week?" | Loads the dune skill and runs a DuneSQL query against decoded tables. |
| "Create a dashboard tracking this wallet's balances" | Uses dashboard management to create and populate a Dune dashboard. |
| "Alert me when this token's transfers spike" | Sets up a query schedule and alert. |
| "Decode this contract's events" | Uses the contract decoding references to submit and read a decoded table. |
| "What queries is our team running right now?" | Lists the team's running queries and current credit usage. |
| "Cancel my running query" | Cancels the running query. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/duneanalytics/skills/main/skills/dune/SKILL.md | head -12
```

After installing, check that the Dune CLI is present and authenticated (the skill drives the CLI; setup lives in `skills/shared/cli-install.md`).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| dune | Pass | Pass | Fail |
| sim | Pass | Pass | Warn |

The sample covers 2 of 2 indexed listings. Both carry Pass on the Gen Agent Trust Hub and Socket; dune carries a Snyk Fail and sim carries a Snyk Warn. The dune skill drives a CLI that sends queries to Dune and consumes credits, so review it before production use.

## Limitations

- Snapshot data, verified 2026-12-18: 1,895 combined installs across 2 indexed listings; 58 GitHub stars; MIT license; last pushed 2026-11-30. Counts drift over time.
- The sim listing (676 installs) has no counterpart in the current repo tree, which carries only skills/dune/; its purpose is not documented in the repository README.
- The dune skill requires the Dune CLI and a Dune account, and queries run against Dune and consume credits; the README does not document the full authentication setup.
- The dune skill carries a Snyk Fail and sim a Snyk Warn; re-check the skills.sh security pages before production use.

## Related

- [Nansen CLI - Onchain Data and Trading Skills Setup](/hermes/skills/catalog/nansen-ai-nansen-cli-setup)
- [OKX OnchainOS Skills - Wallet & DEX Setup](/hermes/skills/catalog/okx-onchainos-skills-setup)
- [MetaMask Agent Skills - Wallet and CLI Setup](/hermes/skills/catalog/metamask-agent-skills-setup)
- [Crypto.com Agent Trading - Exchange API Setup](/hermes/skills/catalog/crypto-com-agent-trading-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask narrow, dated questions ("DEX trades on this pair in March") so the skill picks the right decoded table fast.
- Use schedules and alerts for recurring monitoring instead of polling query results.
- Watch credit usage on long-running queries; the skill can report it.
- The sim listing is not in the repo; install only dune unless you verify sim separately.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
