---
title: "Manic Trading Benchmark Skill - Agent Evaluation Setup"
description: "manic-trade/manic-trading-benchmark-skill: 0.2K combined installs across 1 listing; a 5-task sandbox benchmark scoring an AI trading agent on Solana."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/manic-trade-manic-trading-benchmark-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "trading", "benchmark", "solana"]
---

# Manic Trading Benchmark Skill - Setup Guide

**Source:** [manic-trade/manic-trading-benchmark-skill](https://www.skills.sh/manic-trade/manic-trading-benchmark-skill) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 0 stars, no LICENSE file (README states MIT), `main` branch, last pushed 2026-04-21, a single SKILL.md at the root with scripts/, references/ and bin/ helpers, 10 files.
**Category:** Trading agent evaluation (a 5-task sandbox benchmark that scores an AI trading agent on Solana)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

manic-trade/manic-trading-benchmark-skill evaluates an AI trading agent across five standardized tasks using real market data on a sandbox trading engine, deployed on Solana. The agent is scored across five dimensions (20 points each, 100 total) and assigned a grade from S to D.

Each session runs with a 100 USDC virtual balance and simulated execution that settles at real market prices, so no real funds are at risk. Supported assets span crypto (BTC, ETH, SOL and others), commodities (gold, silver) and the SPY equity index.

## Installation

```bash
npx skills add Manic-Trade/manic-trading-benchmark-skill
```

Claude Code variant:

```bash
npx skills add Manic-Trade/manic-trading-benchmark-skill --agent claude-code -y
```

Then bind the agent:

```bash
npx manic-trading-benchmark@latest init
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| manic-trading-benchmark-skill | 221 | Drive five sequential trading tasks against the Manic sandbox engine and receive a graded score. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Evaluating an agent on real market data is a fast way to see whether its trading reasoning generalizes, and the sandbox keeps that evaluation safe (virtual balance, simulated execution). The five tasks each exercise a different trading capability, and scoring is per-dimension, so the result is more than a single number.

The bundled benchmark_runner.py is explicitly a baseline reference, not an optimal strategy, so the benchmark measures the agent's own reasoning rather than the scaffold's. That distinction matters when you are comparing agents or tuning prompts.

## Usage

| You say | What happens |
|---|---|
| "run the Manic Trading Benchmark" | The agent reads SKILL.md and drives the five tasks autonomously. |
| "set up the benchmark" | init checks Python, installs files and prompts for the pair code. |
| "show me the scoring rubric" | The agent summarizes the five dimensions and S to D grade bands. |
| "what assets can I trade?" | Lists the supported crypto, commodity and equity instruments. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/manic-trade/manic-trading-benchmark-skill/main/SKILL.md | head -20
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| manic-trading-benchmark-skill | Pass | Pass | Fail |

The single indexed listing was sampled: Gen Agent Trust Hub Pass, Socket Pass, Snyk Fail (2 Pass, 0 Warn, 1 Fail). The Snyk Fail is worth reviewing on the skills.sh security page before production use.

## Limitations

- Snapshot data, verified 2026-12-24: 221 combined installs across 1 indexed listing; 0 GitHub stars; no LICENSE file; last pushed 2026-04-21. Counts drift over time.
- The repo has no LICENSE file in the tree, but the README states MIT; treat the README as the intended license and confirm before reuse.
- Binding requires a pair code from benchmark.manic.trade after Twitter OAuth login, so setup is not fully offline.
- The bundled runner is a baseline reference, not an optimal scoring strategy.
- Each run costs roughly 5 minutes and 50K to 100K tokens of agent usage.

## Related

- [Alibaba Skill-Up - Skill Evaluation and Evolution](/hermes/skills/catalog/alibaba-skill-up-setup)
- [Market Data Skills - Trading and Fundamentals Setup](/hermes/skills/catalog/gauss314-market-data-skills-setup)
- [gh-axi - Token-Efficient GitHub CLI for Agents](/hermes/skills/catalog/gh-axi-setup)
- [GMGN Agent Skills - On-Chain Analytics and Trading Setup](/hermes/skills/catalog/gmgn-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read SKILL.md before the first run so the agent understands the task flow and scoring.
- Get the pair code from benchmark.manic.trade before running init.
- Treat the bundled benchmark_runner.py as a protocol reference, not a score target.
- Confirm the estimated duration and token usage before starting each run.
- Use the sandbox's virtual balance to test strategies without risking real funds.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
