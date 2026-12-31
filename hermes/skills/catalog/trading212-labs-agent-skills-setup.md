---
title: "Trading 212 API Agent Skills - Broker API Setup"
description: "trading212-labs/agent-skills: 0.5K combined installs across 1 listing; tool-friendly wrapper for the Trading 212 API: orders, positions, portfolio."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/trading212-labs-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "trading api", "brokerage", "portfolio"]
---

# Trading 212 API Agent Skills - Setup Guide

**Source:** [trading212-labs/agent-skills](https://www.skills.sh/trading212-labs/agent-skills) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 159 stars, MIT license, `master` branch, last pushed 2026-12-01, one skill under `plugins/trading212-api/skills/trading212-api/SKILL.md`, 11 files.
**Category:** Brokerage API integration (Trading 212 portfolio, orders, positions and instruments)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

trading212-labs/agent-skills is a single-skill AgentSkills plugin that wraps the Trading 212 API and exposes it in a tool-friendly format for AI assistants such as Claude Code and OpenClaw. It teaches agents how to retrieve portfolio and transaction history, place and manage orders, query instruments and handle related operations with consistent, schema-based inputs and outputs, authentication and error mapping, and rate-limit handling.

The skill supports both Demo (paper trading) and Live environments for Invest and Stocks ISA accounts. The Trading 212 API is in beta and under active development, so endpoints and behavior may change, and MiFID II prohibits using the tool for algorithmic trading.

## Installation

```bash
npx skills add trading212-labs/agent-skills
```

Claude Code:

```text
/plugin marketplace add https://github.com/trading212-labs/agent-skills.git
/plugin install trading212-api
```

OpenClaw, Moltbot and Clawdbot:

```bash
clawdbot plugins install github:trading212-labs/agent-skills
```

Codex:

```text
$skill-installer https://github.com/trading212-labs/agent-skills/tree/master/plugins/trading212-api/skills/trading212-api
```

Generate API credentials in the Trading 212 app under Settings > API, then export them. For a single account (Invest or Stocks ISA), set `T212_API_KEY` and `T212_API_SECRET`, plus `T212_ENV` (default `live`; use `demo` for paper trading). For both accounts, set a key/secret pair per account with the `_INVEST` and `_STOCKS_ISA` suffixes. Keys are environment-specific (LIVE vs DEMO).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| trading212-api | 470 | Authenticate to Trading 212 and place or manage orders (market, limit, stop), monitor positions and P&L, view balances, search instruments and retrieve history and CSV reports. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Brokerage APIs are powerful and unforgiving: a hallucinated order type or a wrong account scope can cost real money. This skill wraps the Trading 212 API with schema-based inputs and outputs, authentication and error mapping, and rate-limit handling, so an agent gets a bounded, typed surface instead of improvising REST calls. The repository's security guidance is blunt: API keys grant access to a live account, must never be pasted into untrusted chat or shared machines, and must be revoked immediately if leaked. For builders wiring an agent to a brokerage, that discipline is the actual deliverable, not just the API wrapper. Demo and Live environments plus per-account keys for Invest and Stocks ISA make it safe to prototype in paper trading first.

## Usage

| You say | What happens |
|---|---|
| "Check my Trading 212 balance" | Loads trading212-api and returns the account summary and cash balance. |
| "Place a limit order for 10 shares" | Authenticates and places a pending limit order with schema-validated inputs. |
| "Show my open positions and P&L" | Retrieves open positions with profit and loss calculations. |
| "Find the ticker for this company" | Searches tradable instruments and returns the matching symbol. |
| "Export my transaction history as CSV" | Retrieves order history and transactions and generates a CSV report. |
| "Check trading hours before I trade" | Returns the exchange schedule and trading hours metadata. |

## Verification

Confirm the skill file exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/trading212-labs/agent-skills/master/plugins/trading212-api/skills/trading212-api/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's plugin directory and read its SKILL.md for the authentication and order-placement trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| trading212-api | Pass | Pass | Warn |

The single sampled skill clears Gen Agent Trust Hub and Socket and carries one Snyk Warn. More important than the scanner verdicts is the repository's own guidance: keys grant live account access, so set them only in a trusted environment, revoke them immediately on any leak, and treat every order as real. The skill does not provide financial advice, and MiFID II bars algorithmic trading.

## Limitations

- Snapshot data, verified 2026-12-30: 470 combined installs across 1 indexed listing; 159 GitHub stars; MIT; last pushed 2026-12-01. Counts drift over time.
- The Trading 212 API is in beta and under active development; endpoints and behavior may change.
- API keys are environment-specific (LIVE vs DEMO) and grant live account access; handle them with care.
- The plugin is an experimental integration tool; AI can misinterpret instructions and place incorrect orders, and the maintainers take no responsibility for loss or misuse.
- The repository uses a `master` branch rather than `main`.

## Related

- [Alpaca Skills - Trading and Broker API Setup Guide](/hermes/skills/catalog/alpacahq-alpaca-skills-setup)
- [Futu Agent Hub Skills - Trading, Quotes and News Setup](/hermes/skills/catalog/futunnopen-futu-agent-hub-setup)
- [Moomoo Agent Hub Skills - Trading and Market Data Setup](/hermes/skills/catalog/moomooopen-moomoo-agent-hub-setup)
- [Longbridge Skills - Brokerage Data and Trading Suite](/hermes/skills/catalog/longbridge-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start in Demo (T212_ENV=demo) and switch to live only after the order flow is verified.
- Keep Invest and Stocks ISA credentials in separate per-account variables when you use both.
- Revoke and regenerate a key the moment you suspect a leak, before doing anything else.
- The skill is a single listing; install the whole plugin rather than a subset.
- Read the SKILL.md rate-limit and error-mapping notes before scripting batch orders.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
