---
title: "Polymarket Agent Skills - Web3 Prediction Market Setup"
description: "polymarket/agent-skills: 0.6K combined installs across 1 listing; a Polymarket integration skill for orders, market data, and gasless trading."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/polymarket-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "polymarket", "web3", "prediction market", "defi"]
---

# Polymarket Agent Skills - Setup Guide

**Source:** [polymarket/agent-skills](https://www.skills.sh/polymarket/agent-skills) via skills.sh - 0.6K combined installs across 1 indexed listing; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 210 stars, no LICENSE file, `main` branch, last pushed 2026-02-19, a single `SKILL.md` at the repo root plus seven reference files (9 files).
**Category:** Web3 / prediction markets (DeFi)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Polymarket Agent Skills is a single-skill repository from Polymarket that gives agents the knowledge to build on the world's largest prediction market: authenticate, place orders, read markets, stream real-time data, manage positions, bridge assets, and execute gasless transactions.

The skill uses progressive disclosure: SKILL.md loads first with API endpoints, contract addresses, client setup, and core patterns, and seven reference files load on demand for deeper detail. That keeps the initial context around 200 lines while exposing roughly 1,700 lines of reference material.

## Installation

The repo's README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add polymarket/agent-skills
```

The README's quick start is SDK-oriented. TypeScript:

```bash
npm install @polymarket/clob-client ethers@5.8.0
```

Python:

```bash
pip install py-clob-client
```

Then derive API credentials from a funded wallet (the skill's authentication reference covers L1/L2 auth and builder headers). The skill itself is a single SKILL.md plus reference files that load on demand.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| web3-polymarket | 644 | Building on Polymarket: authenticate, place orders, read markets, stream data, bridge assets, run gasless transactions. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Prediction-market trading has a real footgun density: tick sizes that must match or the order is rejected, negative-risk token conversion, EIP-712 signing, and L1 versus L2 authentication. The skill bundles those rules with the exact contract addresses and endpoint base URLs, so an agent posts a well-formed order instead of guessing a tick size.

The progressive-disclosure design is the part worth copying. SKILL.md holds the high-frequency surface (endpoints, client setup, core patterns), and the seven reference files hold the long tail (error codes, bridge chain support, WebSocket schemas) that only load when a task actually needs them. That keeps agent context small on the common path.

For a builder, the practical value is that the skill names the exact failure modes: signature types, funder addresses, and neg-risk flags. It is a compact, focused integration reference rather than a sprawling SDK re-documentation.

## Usage

| You say | What happens |
|---|---|
| "Place a limit order on a Polymarket market" | Uses order-patterns for order types, tick sizes, and the matching tick size. |
| "Fetch current markets and prices" | Uses market-data for the Gamma API, orderbook, and price history. |
| "Stream orderbook updates in real time" | Uses websocket for market, user, and sports channels. |
| "Split USDC into Yes/No outcome tokens" | Uses ctf-operations for split, merge, redeem, and token ID computation. |
| "Bridge USDC from another chain" | Uses bridge for deposits, withdrawals, and supported chains and tokens. |
| "Run a gasless transaction" | Uses gasless for the relayer client and wallet deployment. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/polymarket/agent-skills/main/SKILL.md | head -12
```

The reference files (authentication.md, market-data.md, websocket.md, and others) sit alongside SKILL.md at the repo root.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| web3-polymarket | Pass | Pass | Warn |

The sample covers the single indexed listing. web3-polymarket passes the Gen Agent Trust Hub and Socket and carries a Snyk Warn; there are no Fail verdicts. The skill involves a private key and API credentials, so review the authentication reference before wiring it up.

## Limitations

- Snapshot data, verified 2026-12-20: 644 combined installs across 1 indexed listing; 210 GitHub stars; no LICENSE file; last pushed 2026-02-19. Counts drift over time.
- The repository ships no LICENSE file, so treat the skill as source-available rather than under a stated open-source license.
- The skill presumes a Polymarket API key and a funded wallet; it cannot place orders without credentials.
- Reference material is split across files, so the agent must fetch the right reference on demand rather than reading one document.
- The README is SDK-first; the npx skills route is a listing command, not documented in the repo itself.

## Related

- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [ABAP Skills - Agent Skills for SAP ABAP Developers](/hermes/skills/catalog/abap-skills-setup)
- [Agent Context - Shared Skills for Repository Work](/hermes/skills/catalog/agent-context-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the private key out of prompts and code; use environment variables as the README does.
- Set the correct tickSize for a market or the order is rejected.
- For multi-outcome markets, set negRisk true in the order options.
- Use the websocket channel for live orderbook updates instead of polling.
- Read authentication.md first to understand L1/L2 auth and builder headers.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
