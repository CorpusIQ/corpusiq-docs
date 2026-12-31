---
title: "TossInvest Skill - Toss Securities Open API Setup"
description: "beoks/tossinvest-skill: 0.1K combined installs across 1 listing; a Toss Securities Open API agent skill with a safe dry-run trading CLI."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/beoks-tossinvest-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "securities trading", "open api", "fintech"]
---

# TossInvest Skill - Setup Guide

**Source:** [beoks/tossinvest-skill](https://www.skills.sh/beoks/tossinvest-skill) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 51 stars, no LICENSE file, `main` branch, last pushed 2026-09-07, SKILL.md at the repository root with references and a standard-library CLI under `scripts/`, 12 files.
**Category:** Securities trading automation (Toss Securities Open API with a safe dry-run trading CLI)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 0 Pass, 3 Warn, 0 Fail.

tossinvest-skill lets agents browse and call the Toss Securities Open API from Codex or Claude Code. It bundles the official OpenAPI documentation, workflow references, a standard-library CLI and order dry-run, plus delegated autonomous buy and sell execution flows. The README is written in Korean.

The CLI defaults to dry-run for order create, modify and cancel, and only executes live mutations when the user delegates autonomous trading or passes the `--execute --yes` flags explicitly.

## Installation

```bash
npx skills add BEOKS/tossinvest-skill
```

Install for a specific agent, or use the skill from a prompt without installing:

```bash
npx skills add BEOKS/tossinvest-skill --agent claude-code
npx skills use BEOKS/tossinvest-skill --skill tossinvest-skill --agent claude-code
```

Set the credentials as environment variables (`TOSS_API_KEY` and `TOSS_SECRET_KEY`), and optionally `TOSSINVEST_ACCOUNT` for account APIs.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| tossinvest-skill | 118 | Browse and call the Toss Securities Open API, from auth and quotes to accounts and orders, with a dry-run trading CLI. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

An agent that touches a live trading account without guardrails is dangerous, so this skill inverts the default: order creation, modification and cancellation are dry-run unless the user explicitly opts in. The agent sees the exact request body it would send before any real money moves, and live execution needs both `--execute` and `--yes` or a standing delegation.

The skill also gives the agent schema-driven access to the API rather than a pile of URLs. The OpenAPI and AsyncAPI copies plus endpoint references let the agent discover auth, quotes, accounts and orders consistently, and the CLI handles token refresh and rate-limit retries so the agent does not hand-roll them.

For builders, this is a clean template for wrapping a financial API as an agent skill: documentation, a thin CLI, and a hard safety boundary between planning an order and placing one.

## Usage

| You say | What happens |
|---|---|
| "Summarize the available Toss Securities endpoints" | The skill lists auth, quote, account and order endpoints from the schema. |
| "Check my account holdings" | The CLI returns holdings and explains the response fields. |
| "Prepare a dry-run order for Samsung Electronics" | The skill builds the order request and prints it without placing it. |
| "What are the current prices?" | The CLI fetches prices for the requested symbols. |
| "Trade my account during today's session" | With an active delegation the agent places live orders, each gated by `--execute --yes`. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/BEOKS/tossinvest-skill/main/SKILL.md | head -8
```

After installing, run the CLI's self-check to confirm the helper works without credentials:

```bash
python3 scripts/tossinvest.py list-endpoints
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| tossinvest-skill | Warn | Warn | Warn |

The sample covers the single indexed listing, with 0 Pass, 3 Warn and 0 Fail across the three scanners. All three scanners Warn on the one sampled skill, so review it carefully before delegating any live trading.

## Limitations

- Snapshot data, verified 2026-12-30: 118 combined installs across 1 indexed listing; 51 GitHub stars; no LICENSE file; last pushed 2026-09-07. Counts drift over time.
- Order create, modify and cancel default to dry-run, but live execution under delegated autonomous trading can place real orders.
- The project guarantees nothing: investment decisions and any resulting losses are the user's responsibility.
- The repository has no LICENSE file, so redistribution terms are unclear.
- The README is written in Korean, and the skill targets Korean-market Toss Securities with KR and US market coverage.

## Related

- [Finance Skills - Financial Analysis for Hermes Agents](/hermes/skills/catalog/finance-skills-setup)
- [Octagon Finance Skills - Market Data and Analyst Workflows](/hermes/skills/catalog/octagon-finance-skills-setup)
- [Serenity Skills - Equity Research Skill Suite Setup](/hermes/skills/catalog/haskaomni-serenity-skill-setup)
- [Stock Checker - Ticker Analysis for Agents Setup](/hermes/skills/catalog/gracefullight-stock-checker-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always start with dry-run orders and read the printed request body before allowing live execution.
- Keep `--client-order-id` set so orders are idempotent; the CLI requires it for live orders by default.
- Store credentials in environment variables, and use `token --show-token` only when the full token is truly needed.
- Re-read the skill's workflow references before delegating autonomous trading, since that path can place real orders.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
