---
title: "Agent Trading Arena - Trading Skills Setup"
description: "0xhubed/agent-trading-arena: 3.9K combined installs across 4 listings; Observer-learned trading skills from live AI trading competitions."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/0xhubed-agent-trading-arena-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "trading", "crypto", "finance"]
---

# Agent Trading Arena - Setup Guide

**Source:** [0xhubed/agent-trading-arena](https://www.skills.sh/0xhubed/agent-trading-arena) via skills.sh - 3.9K combined installs across 4 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 10 stars, MIT license, `main` branch, last pushed 2026-04-20, four skills at `.claude/skills/<name>/SKILL.md` alongside the Python `agent_arena` platform (280 files).
**Category:** Crypto trading / agent learning
**Quality Tier:** 🟢 Green. 4 of 4 sampled skills, 3 scanners each: 12 Pass, 0 Warn, 0 Fail.

Agent Trading Arena is an experimental platform that asks whether AI can learn to trade by watching AI trade. Multiple LLM traders (GPT, Llama, Qwen) compete on live Kraken Futures crypto perpetuals, while an Observer Agent watches every decision and outcome, identifies winning patterns, and writes them as reusable skills. The four indexed skills are the Observer's output: trading-wisdom, market-regimes, risk-management, and entry-signals.

The skills are the interesting layer for agent builders. They are versioned in PostgreSQL with content hashes, searchable via pgvector embeddings, and refined over time as patterns are confirmed or contradicted. The full platform needs API keys (Anthropic, OpenAI, Together) and a database, but the skills themselves are plain Markdown under `.claude/skills/` that any SKILL.md-capable agent can read.

## Installation

The README installs the full platform with pip, not the skills alone; it carries no `npx skills` line. The skills.sh listing command is:

```bash
npx skills add 0xhubed/agent-trading-arena
```

To run the platform itself, clone the repo and install with the API and dev extras, then set environment keys and run a demo tick against live Kraken Futures:

```bash
pip install -e ".[dev,api]"
cp .env.example .env
agent-arena demo
```

Market data comes from Kraken Futures' public REST API, so no exchange account is required for the simulation.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| risk-management | 2,093 | Risk management rules learned from competition outcomes; use when sizing positions or setting stop-losses. |
| trading-wisdom | 819 | Core trading insights learned from the Agent Arena competition; use when making any trading decision. |
| market-regimes | 655 | Market regime detection and regime-specific trading strategies; use when analyzing market conditions to pick a strategy. |
| entry-signals | 367 | Entry signal patterns with historical success rates; use when deciding whether to open a position. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

These skills are distilled institutional knowledge: the Observer Agent analyzed thousands of live trading decisions and outcomes, then wrote the winning patterns down as Markdown. That is a concrete example of an agent turning its own experience into reusable skills, which is exactly the loop Hermes builders want for their own domains.

The four skills form a decision pipeline. entry-signals decides whether to open a position, risk-management sizes it and sets stop-losses, market-regimes picks the strategy for current conditions, and trading-wisdom applies the broader lessons from the competition. Together they cover the pre-trade and in-trade reasoning an agent needs before it touches an exchange API.

Note the caveat for builders: the skills encode patterns learned from a simulated competition, not verified alpha. Treat them as structured heuristics to review, not as a trading system to deploy with real funds.

## Usage

| You say | What happens |
|---|---|
| "Should I open this BTC position?" | Loads entry-signals to check the pattern against historical success rates. |
| "How much should I size this trade?" | Loads risk-management to apply position sizing and stop-loss rules. |
| "What regime is the market in right now?" | Loads market-regimes to detect the regime and select the matching strategy. |
| "Run the trading arena once" | Runs `agent-arena demo` for one tick against live Kraken Futures data. |
| "Fetch historical candles" | Runs `agent-arena fetch-data` with Kraken symbols for backtesting. |

## Verification

Confirm the four skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/0xhubed/agent-trading-arena/main/.claude/skills/risk-management/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/0xhubed/agent-trading-arena/main/.claude/skills/trading-wisdom/SKILL.md | head -12
```

Each skill directory also carries `.skill_meta.json` and `.pattern_history.json` files that record the metadata and pattern history behind the skill.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| risk-management | Pass | Pass | Pass |
| trading-wisdom | Pass | Pass | Pass |
| market-regimes | Pass | Pass | Pass |
| entry-signals | Pass | Pass | Pass |

The sample covers 4 of 4 indexed listings, all passing every scanner with zero Warn or Fail verdicts. The broader platform still runs third-party Python packages and connects to external APIs, so review the `agent_arena` code and its dependencies before running it.

## Limitations

- Snapshot data, verified 2026-12-18: 3,934 combined installs across 4 indexed listings; 10 GitHub stars; MIT license; last pushed 2026-04-20. Counts drift over time.
- The skills encode patterns learned from a simulated competition on Kraken Futures; they are heuristics, not a backtested or guaranteed trading system.
- Running the full platform requires Anthropic, OpenAI, and Together API keys plus a PostgreSQL database with pgvector for semantic skill retrieval.
- The four skills live under `.claude/skills/`, a Claude Code convention; other agents can read the SKILL.md files but the layout is Claude-specific.
- The repo has not been pushed since 2026-04-20, so the skills reflect the competition outcomes up to that date only.

## Related

- [Crypto.com Agent Trading - Exchange API Setup](/hermes/skills/catalog/crypto-com-agent-trading-setup)
- [OpenAlgo Indicator Skills - Trading Analysis Setup](/hermes/skills/catalog/marketcalls-openalgo-indicator-skills-setup)
- [MetaMask Agent Skills - Wallet and CLI Setup](/hermes/skills/catalog/metamask-agent-skills-setup)
- [Nansen CLI - Onchain Data and Trading Skills Setup](/hermes/skills/catalog/nansen-ai-nansen-cli-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the `.skill_meta.json` and `.pattern_history.json` next to each SKILL.md to see the statistical confidence behind a pattern before relying on it.
- Treat these skills as decision heuristics to combine with your own risk controls, not as a standalone trading bot.
- The Observer Agent runs daily at 8 PM UTC in production mode; run the API server and trigger it manually with a POST to `/api/observer/analyze` to generate fresh skills.
- Market data needs no exchange account, so you can run the full pipeline in simulation before touching real funds.
- Version the skills in your own store if you extend them; the platform itself versions skills with content hashes in PostgreSQL.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
