---
title: "Binance.US Skills - Crypto Trading Suite Setup"
description: "cmeiliu/binance-us-skills: 0.6K combined installs across 5 listings; a Binance.US skill family for briefs, research, funding, trading and account status."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cmeiliu-binance-us-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "binance", "crypto trading", "exchange"]
---

# Binance.US Skills - Setup Guide

**Source:** [cmeiliu/binance-us-skills](https://www.skills.sh/cmeiliu/binance-us-skills) via skills.sh - 0.6K combined installs across 5 indexed listings; first seen Dec 31, 2026 (morning sweep)
**GitHub:** 0 stars, MIT license, main branch, last pushed 2026-04-08, one SKILL.md per skill at binance-us-<name>/SKILL.md with a .claude/skills mirror and a shared scripts/binance_us_brief.py engine, 20 files.
**Category:** Binance.US crypto trading and account skills (briefing, research, funding, spot trading, account status)
**Quality Tier:** 🟡 Yellow. 5 of 5 sampled skills, 3 scanners each: 13 Pass, 2 Warn, 0 Fail.

cmeiliu/binance-us-skills is a Binance.US skill family for OpenClaw, Codex and Claude Code, built around one loop: move a user from market awareness to account action, from a daily brief through single-asset research, funding and a deliberate spot-trade review. Five installable skills share one bundled Python engine, so behavior stays aligned across agents.

The suite is read-only by design: it places no orders, converts no assets, moves no funds and modifies no account settings. It reads only user-provided Binance.US credentials and reaches only api.binance.us and news.google.com.

## Installation

The GitHub README documents installs for OpenClaw, Codex and Claude Code. From GitHub for OpenClaw:

```bash
npx skills add cmeiliu/binance-us-skills -g --agent openclaw --yes --copy --full-depth
```

From a local checkout, prefer the default install so the skill stays linked to the repo and updates on pull:

```bash
npx skills add . -g --agent openclaw --yes --full-depth
```

To install one nested skill by name, or to discover the family:

```bash
npx skills add cmeiliu/binance-us-skills -g --agent openclaw --yes --full-depth --skill binance-us-asset-research
npx skills add cmeiliu/binance-us-skills --list --full-depth
```

Refresh an installed skill with `npx skills update`. Codex uses the shared engine directly via `python3 scripts/binance_us_brief.py --mode daily_brief --format text`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| binance-us-briefing-engine | 122 | Personalized daily brief, watchlist recap, opportunity alert, portfolio summary and weekly reset from the bundled Python engine. |
| binance-us-spot-trade | 118 | Guide a user through reviewing and placing a Binance.US spot trade in a deliberate, safe workflow. |
| binance-us-fund-account | 118 | Step-by-step account funding and deposit workflow with explicit checks. |
| binance-us-asset-research | 118 | Deeper single-asset research for Binance.US-listed assets with market context, catalyst watch and risk factors. |
| binance-us-account-status | 118 | Review balances, deposits, pending states, readiness and blockers for a Binance.US account. |

No indexed listings fall below the table cutoff; all 5 appear above.

## Why This Matters for Hermes Agents

This suite turns a Binance.US account into something an agent can operate safely and deliberately. Instead of an agent guessing at balances, deposits and trade steps, the five skills give it one explicit loop: understand the market, understand the account, research a setup, get capital ready, then review the next action.

The read-only contract is the standout. The skills place no orders and move no funds, so a Hermes agent can run the full awareness-to-readiness loop without any risk of an accidental trade, which makes the suite suitable for automated workflows around a financial account.

The shared Python engine keeps OpenClaw, Codex and Claude Code aligned, so a brief rendered in one harness matches the others, and credential handling is explicit: user-provided keys, no embedded secrets.

## Usage

| You say | What happens |
|---|---|
| "Give me a Binance.US market brief" | Loads binance-us-briefing-engine and renders a personalized brief from balances, trades and watchlist. |
| "Should I buy BTC on Binance.US?" | Loads binance-us-asset-research and returns a structured overview with catalyst watch and risk factors. |
| "How do I fund my account?" | Loads binance-us-fund-account and walks the deposit workflow step by step. |
| "Review a spot trade before I place it" | Loads binance-us-spot-trade and checks the order deliberately before any action. |
| "Why is my deposit pending?" | Loads binance-us-account-status and reports balances, deposits and blockers. |

## Verification

Confirm the root skill and one companion skill exist on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/cmeiliu/binance-us-skills/main/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/cmeiliu/binance-us-skills/main/binance-us-asset-research/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read the SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| binance-us-briefing-engine | Pass | Pass | Warn |
| binance-us-spot-trade | Pass | Pass | Pass |
| binance-us-fund-account | Pass | Pass | Pass |
| binance-us-asset-research | Warn | Pass | Pass |
| binance-us-account-status | Pass | Pass | Pass |

The sample covers all 5 indexed listings, with 13 Pass and 2 Warn across the three scanners. The Warn cells are binance-us-briefing-engine (Snyk) and binance-us-asset-research (Gen Agent Trust Hub); there are no Fail cells.

## Limitations

- Snapshot data, verified 2026-12-31: 594 combined installs across 5 indexed listings; 0 GitHub stars; MIT; last pushed 2026-04-08. Counts drift over time.
- Each user must provide their own Binance.US credentials through BINANCE_US_API_KEY and BINANCE_US_SECRET_KEY; nothing is hard-coded into the skill.
- The suite is read-only: it cannot place orders, convert assets, move funds or modify account settings.
- The repo is a skill family, not one root skill; nested skills require --full-depth to discover or install.
- The four companion skills ship a top-level directory and a .claude/skills mirror, while the briefing-engine skill ships under .claude/skills and a root SKILL.md ties the family together.

## Related

- [Binance Skills Hub - Crypto Trading Skills Setup](/hermes/skills/catalog/binance-skills-hub-setup)
- [Crypto.com Agent Trading - Exchange API Setup](/hermes/skills/catalog/crypto-com-agent-trading-setup)
- [Alpaca Skills - Trading and Broker API Setup Guide](/hermes/skills/catalog/alpacahq-alpaca-skills-setup)
- [Trading 212 API Agent Skills - Broker API Setup](/hermes/skills/catalog/trading212-labs-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with --full-depth so the companion skills are discovered alongside the root skill.
- Keep credentials in ~/.openclaw/secrets.env with the exact variable names BINANCE_US_API_KEY and BINANCE_US_SECRET_KEY.
- Run the engine directly for quick briefs with python3 scripts/binance_us_brief.py --mode daily_brief --format text.
- Treat the suite as read-only: it reviews and guides trades but never places them.
- Run npx skills update after pulling new commits to refresh an installed skill.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
