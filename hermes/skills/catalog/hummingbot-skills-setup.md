---
title: "Hummingbot Skills - Market-Making and Arbitrage Setup"
description: "hummingbot/skills: 3.8K combined installs across 15 listings; market-making, arbitrage, and XEMM bot skills for the Hummingbot trading stack."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/hummingbot-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "hummingbot", "crypto", "market making", "arbitrage", "trading bots"]
---

# Hummingbot Skills - Setup Guide

**Source:** [hummingbot/skills](https://www.skills.sh/hummingbot/skills) via skills.sh - 3.8K combined installs across 15 indexed listings; surfaced in the December 11, 2026 morning sweep

**GitHub:** [hummingbot/skills](https://github.com/hummingbot/skills), 37 stars, no LICENSE file, branch main, last pushed 2026-08-26, not archived. Skills live one folder per skill under skills/<name>/SKILL.md with scripts and references, plus a Next.js webapp under app/ and evaluation harnesses under evals/.

**Category:** Crypto market-making, arbitrage, and cross-exchange market making (XEMM) bot skills that drive the Hummingbot trading infrastructure.

**Quality Tier:** 🟠 Community. Ten of fifteen listings sampled; connectors-available and slides-generator carry a Gen Agent Trust Hub Fail, the rest are Pass or Warn, and the repository ships no LICENSE file.

Hummingbot Skills is a collection of agent skills for interacting with Hummingbot's algorithmic trading infrastructure. Built on the Agent Skills open standard, it lets an agent deploy the trading stack, run liquidity provision and arbitrage strategies, and reproduce the CLI surface through the Hummingbot API. The skills install through skills.sh and talk to a Hummingbot API server rather than shelling out to a local binary.

The breadth is what makes the set useful for a builder: hummingbot-deploy stands up the API server, MCP server, and Condor Telegram bot; hummingbot reproduces the connect, balance, create, start, and stop commands; lp-agent runs CLMM liquidity strategies; and find-arbitrage-opps and find-xemm-opps scan for trading opportunities. Together they let an agent go from nothing to a running, queryable trading stack without hand-rolling Hummingbot API calls.

## Installation

The skills install through skills.sh, all of them at once or one at a time:

```bash
npx skills add hummingbot/skills
npx skills add hummingbot/skills --skill hummingbot-deploy
npx skills list
```

The skills act on the Hummingbot API server, which the hummingbot-deploy skill sets up. Configure the API connection in a .env file before running trades:

```bash
API_URL=http://localhost:8000
API_USER=admin
API_PASS=admin
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| find-arbitrage-opps | 511 | Finding arbitrage opportunities across exchanges by comparing prices for fungible token pairs like BTC/WBTC and USDT/USDC. |
| hummingbot-deploy | 493 | Deploying Hummingbot trading infrastructure: API server, MCP server, and Condor Telegram bot. |
| lp-agent | 424 | Running automated liquidity provision strategies on concentrated liquidity (CLMM) DEXs via the Hummingbot API. |
| connectors-available | 420 | Checking which exchanges work from your location and searching tokens for trading rules. |
| hummingbot | 413 | Reproducing Hummingbot CLI commands (connect, balance, create, start, stop, status, history) via the API. |

The remaining 10 listings (slides-generator, hummingbot-developer, hummingbot-heartbeat, find-xemm-opps, create-routine, portfolio, executor-creator, keys-manager, candles-feed, and hummingbot-api-setup) hold between 3 and 385 installs and are not tabled here.

## Why This Matters for Hermes Agents

Market-making and arbitrage are places where an agent can do real damage by improvising: wrong order sizes, unfunded wallets, or a bot left running against a stale market. These skills replace improvisation with the workflow Hummingbot already documents, so the agent deploys, configures, and queries through the same API a human trader uses. For a builder assembling a trading agent, the useful pattern is the split between operations (deploy, heartbeat, connectors) and strategy discovery (arbitrage, XEMM, liquidity provision). Keeping read-only opportunity scans separate from the state-changing commands that move capital is exactly the boundary you want enforced before an agent touches a live wallet.

## Usage

| You say | What happens |
|---|---|
| Deploy Hummingbot API | The hummingbot-deploy skill sets up the API server, MCP server, and Condor Telegram bot. |
| Find arbitrage opportunities | find-arbitrage-opps compares prices for fungible pairs like BTC/WBTC across exchanges. |
| Open a liquidity position on Meteora | lp-agent runs a CLMM liquidity provision strategy through the Hummingbot API. |
| Which exchanges work from my location | connectors-available checks exchange availability and token trading rules. |
| Show my balances and bots | hummingbot reproduces the connect, balance, status, and history CLI commands. |
| Find cross-exchange market making opportunities | find-xemm-opps compares order book depth to spot thin and deep liquidity pairs. |

## Verification

```bash
npx skills add hummingbot/skills
curl -sL https://raw.githubusercontent.com/hummingbot/skills/main/skills/find-arbitrage-opps/SKILL.md | head -12
```

The raw SKILL.md path returns 200 (probed 2026-12-11). After install, npx skills list shows the installed skills; the trading skills stay inert until the Hummingbot API server is running and the .env credentials are set.

## Security

skills.sh verdicts for sampled skills (verified December 11, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| find-arbitrage-opps | Pass | Pass | Pass |
| hummingbot-deploy | Pass | Warn | Pass |
| lp-agent | Pass | Warn | Warn |
| connectors-available | Fail | Warn | Pass |
| hummingbot | Pass | Pass | Warn |
| slides-generator | Fail | Pass | Pass |
| hummingbot-developer | Pass | Warn | Pass |
| hummingbot-heartbeat | Pass | Pass | Pass |
| find-xemm-opps | Pass | Pass | Pass |
| create-routine | Pass | Pass | Warn |

Ten of fifteen listings were sampled; five carry no verdict. The two Gen Agent Trust Hub Fail cells belong to connectors-available and slides-generator; review both before enabling an agent to trade.

## Limitations

- Snapshot data, verified December 11, 2026: 3,839 combined installs across 15 indexed listings; 37 GitHub stars; no LICENSE file; last pushed 2026-08-26. Counts drift over time.
- These skills drive live trading infrastructure. Funding a bot, opening a position, or leaving a strategy running moves real capital; treat every trading action as a confirmation-gated operation and test on a paper or small position first.
- The trading skills do nothing until a Hummingbot API server is deployed and the API_URL, API_USER, and API_PASS values are set in a .env file; most failures here are configuration, not skill bugs.
- The repository ships no LICENSE file, so there is no explicit grant for reuse beyond what the source implies; review before forking into a commercial product.
- Five of fifteen listings are unverified beyond their install counts, and the two Gen Agent Trust Hub Fail skills (connectors-available, slides-generator) deserve a closer look before production use.

## Related

- [Crypto.com Agent Trading - Exchange API Setup](/hermes/skills/catalog/crypto-com-agent-trading-setup/)
- [Kukapay Crypto Skills - Blockchain Operations Setup](/hermes/skills/catalog/crypto-skills-setup/)
- [OpenAlgo Indicator Skills - Trading Analysis Setup](/hermes/skills/catalog/marketcalls-openalgo-indicator-skills-setup/)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the API server deploy (hummingbot-deploy) separate from strategy discovery (find-arbitrage-opps, find-xemm-opps) so read-only scans never need write credentials.
- Deploy and verify the Hummingbot API server first, then layer on lp-agent or hummingbot; a strategy skill without a reachable API is inert.
- Run arbitrage and XEMM scans read-only before wiring any order placement, and confirm the exchange pair exists in connectors-available before trusting a result.
- Set API_URL, API_USER, and API_PASS in the .env and never commit them; the trading scripts read credentials from there.
- Treat live trading as a confirmation-gated operation; the skills remove the busywork but not the market risk.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
