---
title: "ClawRouter Skills - LLM Router Setup"
description: "blockrunai/clawrouter: 0.2K combined installs across 8 listings; agent skills for the ClawRouter LLM router, image generation and market data."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/blockrunai-clawrouter-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "llm router", "usdc", "agent payments"]
---

# ClawRouter Skills - Setup Guide

**Source:** [blockrunai/clawrouter](https://www.skills.sh/blockrunai/clawrouter) via skills.sh - 0.2K combined installs across 8 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 6,680 stars, MIT license, `main` branch, last pushed 2026-12-28, one skill per `skills/<name>/SKILL.md`, 452 files.
**Category:** Agent infrastructure (LLM routing, image generation, prediction markets, USDC payments)
**Quality Tier:** 🟡 Yellow. 8 of 8 sampled skills, 3 scanners each: 14 Pass, 10 Warn, 0 Fail.

blockrunai/clawrouter is the skills companion to ClawRouter, an agent-native LLM router that forwards each request to the blockrun.ai gateway, which routes to the cheapest capable model across 89 models from OpenAI, Anthropic, Google, DeepSeek, xAI and others. Eight indexed listings cover the router itself, image generation, release tooling, prediction-market data, phone intelligence and Polymarket trading.

The skills describe a hosted-gateway setup, not local inference: prompts are sent to the blockrun.ai gateway, and payment is either a wallet signature in USDC over the x402 protocol (Base or Solana) or a credit-card-funded API key. Some open-weight models are free, and the gateway also exposes market data, Twitter/X intelligence and wallet clustering as built-in agent tools.

## Installation

The GitHub README documents the ClawRouter proxy itself and carries no `npx skills add` line for the skills, so the skills.sh listing command is:

```bash
npx skills add blockrunai/clawrouter
```

The skills assume the ClawRouter proxy or the blockrun.ai gateway is reachable; the proxy is installed separately:

```bash
npm install -g @blockrun/clawrouter
clawrouter setup
```

Run `npx @blockrun/clawrouter` to start the proxy on port 8402, then point an OpenAI-compatible client at `http://localhost:8402/v1/`. Funding a wallet or minting an API key at user.blockrun.ai is only needed for paid models; several open-weight models are free.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| clawrouter | 106 | The ClawRouter proxy: routes each request to the cheapest capable model. |
| imagegen | 25 | Generate and edit images via the BlockRun image API. |
| release | 24 | The full ClawRouter release checklist: version sync, build, publish. |
| x-api | 19 | No SKILL.md in the current tree; the gateway lists Twitter/X intelligence among its built-in tools. |
| predexon | 9 | Structured prediction-market data: Polymarket, Kalshi and other venues. |
| phone | 4 | Phone-number verification and AI outbound voice calls via the gateway. |
| surf | 3 | No SKILL.md in the current tree; the gateway lists web, news and neural search among its data sources. |
| polymarket-trading | 3 | Place, manage and redeem bets on Polymarket with confirm gating. |

No indexed listings fall below the threshold; all 8 appear above.

## Why This Matters for Hermes Agents

Agents cannot sign up for accounts or enter credit cards; they can only sign transactions. ClawRouter is built around that constraint, letting an agent pay per request with a USDC wallet signature instead of a seat or a subscription, and routing each request to the cheapest capable model in under 1ms locally.

For a Hermes agent, the skills add two things beyond the proxy. The clawrouter skill teaches the router's own operation, and the data skills (predexon, phone, imagegen) turn gateway capabilities into structured tools the agent can call, so market data and image generation come back through a typed API instead of a browser scrape.

The payment model matters for builders who run many agent tasks: USDC micropayments over x402 mean cost scales with actual work, and the free open-weight tier gives a zero-cost on-ramp before any wallet is involved.

## Usage

| You say | What happens |
|---|---|
| "Route my request through ClawRouter" | Loads clawrouter and explains the proxy and gateway flow. |
| "Generate an image for this brief" | Loads imagegen and calls the BlockRun image API. |
| "Check Polymarket odds for this market" | Loads predexon and queries the structured prediction-market API. |
| "Place a bet on Polymarket" | Loads polymarket-trading and runs the buy flow with confirm gating. |
| "Verify this phone number" | Loads phone and checks carrier and SIM-swap fraud signals. |
| "Cut a new ClawRouter release" | Loads release and runs the version, build, publish and tag checklist. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/blockrunai/clawrouter/main/skills/clawrouter/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/blockrunai/clawrouter/main/skills/imagegen/SKILL.md | head -8
```

After installing, confirm the skill folder is present under the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| clawrouter | Warn | Warn | Warn |
| imagegen | Pass | Pass | Warn |
| release | Pass | Pass | Pass |
| x-api | Pass | Pass | Pass |
| predexon | Pass | Pass | Warn |
| phone | Pass | Warn | Warn |
| surf | Pass | Pass | Warn |
| polymarket-trading | Pass | Warn | Warn |

All eight indexed listings were sampled, with 14 Pass and 10 Warn across the scanners and no Fail. The clawrouter skill is the only one flagged by all three scanners (Warn across the board), and phone and polymarket-trading each carry two Warn cells. The warnings are consistent with a suite that handles payments, outbound calls and trading, so re-check the skills.sh pages before production use.

## Limitations

- Snapshot data, verified 2026-12-28: 193 combined installs across 8 indexed listings; 6,680 GitHub stars; MIT; last pushed 2026-12-28. Counts drift over time.
- x-api and surf carry install counts but have no SKILL.md in the current tree (their raw files return 404), while musicgen exists in-tree but is not an indexed listing.
- The skills are hosted-gateway prompts, not local inference; every request is sent to the blockrun.ai gateway.
- Payment requires a USDC wallet or a credit-card-funded API key; only a subset of models is free.
- Trading and outbound-call skills involve real money and real calls, so they carry more Warn verdicts than the read-only skills.

## Related

- [9Router Skills - AI Gateway and Model Routing Setup](/hermes/skills/catalog/decolua-9router-setup)
- [OpenRouter Skills - Model Routing and Agent Tooling](/hermes/skills/catalog/openrouter-skills-setup)
- [Lobstercash CLI Skills - Agent Payments Setup](/hermes/skills/catalog/crossmint-lobstercash-cli-skills-setup)
- [Coinbase Agentic Wallet - USDC Payments Skill](/hermes/skills/catalog/coinbase-agentic-wallet-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use predexon for prediction-market data reads, not browser or web_fetch, so you get structured JSON.
- Start on the free open-weight models before funding a wallet, to confirm the routing works.
- Keep the wallet or API key scoped; the phone skill can place outbound calls and bills per call.
- Confirm gateway reachability on port 8402 before assuming a data skill call will succeed.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
