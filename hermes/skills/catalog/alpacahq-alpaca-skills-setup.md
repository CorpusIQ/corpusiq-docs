---
title: "Alpaca Skills - Trading and Broker API Setup Guide"
description: "alpacahq/alpaca-skills: 2.7K combined installs across 15 listings; drop-in agent skills for Alpaca's Trading API and Broker API."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/alpacahq-alpaca-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "trading api", "broker api", "fintech"]
---

# Alpaca Skills - Setup Guide

**Source:** [alpacahq/alpaca-skills](https://www.skills.sh/alpacahq/alpaca-skills) via skills.sh - 2.7K combined installs across 15 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 181 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-15, skills at `skills/trading-api/<name>/SKILL.md` and `skills/broker-api/<name>/SKILL.md` (43 files).
**Category:** Trading / brokerage API skills
**Quality Tier:** 🟡 Yellow. 15 of 15 sampled skills, 3 scanners each: 33 Pass, 12 Warn, 0 Fail.

Alpaca Skills is a set of open agent skills for Alpaca's Trading API and Broker API. Each skill is a single SKILL.md with step-by-step instructions an agent follows to run historical backtests, onboard Broker API accounts, move money, place orders, or consume real-time events. The skills provide shared instructions, guardrails and reporting standards so agents produce more consistent results across runs.

Product namespacing comes from the folder path and the skill name field: `alpaca-<product-scope>-<skill-name>` (for example `alpaca-trading-backtest`, `alpaca-broker-integration`). Fourteen skills split across the Trading API and Broker API; the README's available-skills table lists those 14, while skills.sh also indexes a fifteenth listing (alpaca-trading-example) with no counterpart in the current tree.

## Installation

The README recommends the Skills CLI:

```bash
# Interactive install
npx skills add alpacahq/alpaca-skills

# Preview available skills
npx skills add alpacahq/alpaca-skills --list

# Install one specific skill
npx skills add alpacahq/alpaca-skills --skill alpaca-trading-backtest
```

Prerequisites: the Alpaca CLI (via `brew install alpacahq/tap/cli` or `go install github.com/alpacahq/cli/cmd/alpaca@latest`) and API credentials. Run `alpaca profile login` for CLI-backed workflows, or set `ALPACA_API_KEY` and `ALPACA_SECRET_KEY` for API examples. For agents without the Skills CLI, copy or symlink a skill directory into the agent's skills folder (`.cursor/skills/`, `~/.claude/skills/`, or reference the SKILL.md path directly).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| alpaca-trading-backtest | 401 | Run historical backtests against the Trading API. |
| alpaca-trading-paper-trading | 279 | Paper-trade strategies with the Trading API without real money. |
| alpaca-broker-market-data | 207 | Pull Broker API market data. |
| alpaca-broker-rate-limits-resilience | 202 | Handle Broker API rate limits and build resilience into calls. |
| alpaca-broker-money-precision | 199 | Handle money and numeric precision correctly in Broker API flows. |
| alpaca-broker-trading-orders | 188 | Trade on behalf of accounts through the Broker API. |
| alpaca-broker-reconciliation-idempotency | 174 | Reconcile and make Broker API calls idempotent. |
| alpaca-trading-paper-trading-mcp | 161 | Paper-trade through an MCP server. |
| alpaca-broker-sse-events | 157 | Consume Broker API SSE events. |
| alpaca-broker-integration | 157 | Integrate with the Broker API. |
| alpaca-trading-paper-trading-cli | 154 | Paper-trade through the CLI. |
| alpaca-broker-journals | 145 | Work with Broker API journals. |
| alpaca-broker-account-onboarding | 145 | Onboard Broker API accounts and run KYC. |
| alpaca-broker-funding-transfers | 142 | Move money with Broker API funding and transfers. |
| alpaca-trading-example | 3 | Listed example skill; no matching directory in the current tree (the repo ships 14 SKILL.md files plus a templates/skill/SKILL.md). |

No indexed listings fall below the threshold; all 15 appear above.

## Why This Matters for Hermes Agents

Brokerage and trading code is unforgiving: a numeric precision bug or a non-idempotent retry costs real money. Alpaca packages those lessons as skills, so an agent gets the guardrails before it writes a request. The money-precision and reconciliation-idempotency skills in particular encode mistakes that are hard to discover by reading the API docs alone.

The split between the Trading API and the Broker API matters for scope. The Trading API skills cover backtesting and paper trading for your own strategies; the Broker API skills cover operating accounts on behalf of end customers, where the obligations are heavier. Picking the right namespace up front keeps an agent from mixing the two.

The shared reporting standards are the quiet win: consistent results across runs is what makes an agent-driven trading workflow auditable rather than a one-off script.

## Usage

| You say | What happens |
|---|---|
| "Run a backtest of this strategy" | alpaca-trading-backtest walks the historical backtest against the Trading API. |
| "Let me paper-trade this without real money" | alpaca-trading-paper-trading sets up a paper account and runs the strategy. |
| "Onboard a new Broker API account" | alpaca-broker-account-onboarding steps through account creation and KYC. |
| "Place an order on a customer's behalf" | alpaca-broker-trading-orders handles the order flow for that account. |
| "Make these API calls idempotent" | alpaca-broker-reconciliation-idempotency applies reconciliation and idempotency patterns. |
| "Stream live events" | alpaca-broker-sse-events wires up SSE event consumption. |
| "Avoid money precision bugs" | alpaca-broker-money-precision applies the precision rules to the flow. |

## Verification

Confirm skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/alpacahq/alpaca-skills/main/skills/trading-api/backtest/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/alpacahq/alpaca-skills/main/skills/broker-api/trading-orders/SKILL.md | head -12
```

After installing, run `alpaca profile login` (or confirm `ALPACA_API_KEY` and `ALPACA_SECRET_KEY` are set), then ask the agent to list the installed skill's steps before placing any order.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| alpaca-trading-backtest | Warn | Pass | Warn |
| alpaca-trading-paper-trading | Pass | Pass | Warn |
| alpaca-broker-market-data | Pass | Pass | Warn |
| alpaca-broker-rate-limits-resilience | Pass | Pass | Pass |
| alpaca-broker-money-precision | Pass | Pass | Pass |
| alpaca-broker-trading-orders | Pass | Pass | Warn |
| alpaca-broker-reconciliation-idempotency | Pass | Pass | Pass |
| alpaca-trading-paper-trading-mcp | Pass | Pass | Warn |
| alpaca-broker-sse-events | Pass | Pass | Warn |
| alpaca-broker-integration | Pass | Pass | Warn |
| alpaca-trading-paper-trading-cli | Pass | Pass | Warn |
| alpaca-broker-journals | Pass | Pass | Warn |
| alpaca-broker-account-onboarding | Pass | Pass | Pass |
| alpaca-broker-funding-transfers | Pass | Pass | Warn |
| alpaca-trading-example | Pass | Pass | Warn |

The sample covers all 15 indexed listings. alpaca-trading-backtest carries a Gen Agent Trust Hub Warn plus a Snyk Warn, ten other skills carry a Snyk Warn, and none carries a Fail; all 15 pass Socket. The skills direct real money and brokerage flows, so review each before wiring live keys.

## Limitations

- Snapshot data, verified 2026-12-19: 2,714 combined installs across 15 indexed listings; 181 GitHub stars; Apache-2.0 license; last pushed 2026-12-15. Counts drift over time.
- The index outruns the tree: alpaca-trading-example carries an install count but has no matching directory in the current tree (14 SKILL.md files are present).
- The skills need Alpaca CLI and valid API credentials; without credentials the agent can only read the steps, not execute trades.
- The README's disclosure states the output is educational and not investment advice; the skills do not recommend specific securities or strategies.
- The `allowed-tools` frontmatter field is a Claude Code convention; other agents may ignore it.

## Related

- [BingX API Skills - Crypto Exchange Trading Setup](/hermes/skills/catalog/bingx-api-skills-setup)
- [CCXT Skills - Unified Crypto Exchange API Setup](/hermes/skills/catalog/ccxt-setup)
- [Market Data Skills - Trading and Fundamentals Setup](/hermes/skills/catalog/gauss314-market-data-skills-setup)
- [Agent Skills for Vibe Coding CLI - Setup Guide](/hermes/skills/catalog/agent-skills-4-vibe-coding-cli-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use `trading` or `broker` as the product scope when naming or finding a skill, never `api`.
- Start in paper trading before wiring live keys; paper accounts cost nothing and exercise the same flows.
- Read the backtest skill's steps before running a historical backtest, so the results are reproducible rather than one-off.
- For Broker API work, keep money-precision and reconciliation-idempotency loaded together; they cover the two most expensive failure classes.
- Confirm credentials are read-only or sandboxed when an agent is only backtesting or paper trading.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
