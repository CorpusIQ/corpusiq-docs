---
title: "Pionex Skills - Trading and Analysis Setup"
description: "pionex-official/pionex-skills: 1.5K combined installs across 12 listings; Pionex trading, bot and earn skills plus SEC EDGAR stock analysis."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pionex-official-pionex-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "pionex", "trading", "crypto"]
---

# Pionex Skills - Setup Guide

**Source:** [pionex-official/pionex-skills](https://www.skills.sh/pionex-official/pionex-skills) via skills.sh - 1.5K combined installs across 12 indexed listings; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 5 stars, MIT license, `main` branch, last pushed 2026-07-24, one skill per folder under `skills/` (`<skill>/SKILL.md` with a run script and Python helpers), 62 files.
**Category:** Cryptocurrency trading and US equity analysis (Pionex spot, bot, earn and wallet operations plus SEC EDGAR stock screening, comps, DCF and earnings)
**Quality Tier:** 🟡 Yellow. 12 of 12 sampled skills, 3 scanners each: 27 Pass, 9 Warn, 0 Fail.

pionex-official/pionex-skills is the official Pionex exchange skill suite for AI agents. It layers high-level behavioral playbooks over a single CLI (`pionex-trade-cli`, from the `pionex-ai-kit` npm package) and MCP servers that expose selected CLI capabilities. The README frames the design as a "Skill + MCP + CLI" stack: the CLI is the single source of truth for trading, market data, portfolio and bot operations, and each skill encodes risk controls and behavioral constraints for financial workflows.

Half the suite is Pionex operations (market data, spot orders, bots, earn products, wallet balances); the other half is US equity analysis driven by SEC EDGAR data (screening, comps, DCF, earnings and earnings previews). Market data skills are read-only and need no credentials, while account and order operations require API credentials and bot permissions.

## Installation

Install the CLI, then onboard credentials, then add the skills:

```bash
npm install -g @pionex/pionex-ai-kit
pionex-ai-kit onboard
npx skills add pionex-official/pionex-skills
```

The onboard step writes credentials to `~/.pionex/config.toml`. Re-running `npx skills add pionex-official/pionex-skills` updates the skills to the latest release. The README advises IP whitelisting on the Pionex API and never sharing the API key or secret.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| financial-analysis-stock-screening | 152 | Screen and rank US stocks by sector, theme, valuation, growth or quality using SEC EDGAR data. |
| pionex-bot | 144 | Create, query, adjust, reduce or cancel Pionex Futures Grid, Spot Grid and Smart Copy bots, plus user-defined signals. |
| pionex-portfolio | 143 | Read the Pionex account spot balance and available funds; read-only with API credentials. |
| pionex-market | 142 | Read Pionex market data (price, ticker, depth, trades, symbol info, klines) with no credentials. |
| pionex-trade | 135 | Place and cancel spot orders and check open orders and fills via the pionex-trade-cli CLI. |
| financial-analysis-earnings | 130 | Analyze a company's quarterly results, beat or miss, and revenue, margin and EPS trends. |
| pionex-earn-dual | 124 | List, invest in, revoke and collect Pionex Dual Investment products and settled earnings. |
| financial-analysis-comps | 124 | Run comparable company analysis, peer valuation multiples and margin or growth benchmarks. |
| financial-analysis-dcf | 121 | Estimate intrinsic value with a discounted cash flow model and upside or downside from the current price. |
| financial-analysis-earnings-preview | 115 | Build bull, base and bear scenarios ahead of an earnings release and set next-quarter expectations. |
| pionex-wallet | 95 | Read the full Pionex portfolio value across spot, bots, dual investment and the trader account. |
| pionex-earn-arbitrage | 48 | Fetch Pionex Earn Arbitrage (InstFund) products, query balances, and stake or unstake. |

No indexed listings fall below the table cutoff; all 12 appear above.

## Why This Matters for Hermes Agents

Trading tasks are where an agent can do real financial damage, and this suite is built around that: every order, balance and bot operation routes through a single CLI and is gated by explicit risk controls rather than left to the model's judgment. A Hermes agent gets a per-task playbook that says when a skill applies and, just as importantly, when it does not (the descriptions cross-reference the sibling skills so market data never turns into an order).

The split matters for routing. Public market data and SEC EDGAR analysis need no credentials and are safe to hand to any agent, while balance and order skills require a configured account, so a builder can expose the read-only half broadly and keep the credentialed half behind review. The stock analysis skills give the suite a second use case beyond the exchange itself, which makes it useful even for agents that never touch a Pionex account.

## Usage

| You say | What happens |
|---|---|
| "What is the Pionex order book for BTCUSDT?" | Loads pionex-market and returns depth, ticker and klines without any credentials. |
| "Place a limit order to sell 0.1 BTC" | Loads pionex-trade and places the spot order through the CLI. |
| "How much USDT do I have?" | Loads pionex-portfolio and reads the spot balance; pionex-wallet covers the full cross-account total. |
| "Is NVDA overvalued?" | Loads financial-analysis-dcf and runs a discounted cash flow against SEC EDGAR data. |
| "Compare AAPL, MSFT and GOOGL margins" | Loads financial-analysis-comps and benchmarks the peer group's multiples and growth. |
| "Create a spot grid bot on BTC" | Loads pionex-bot and creates the grid bot with the requested parameters. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/pionex-official/pionex-skills/main/skills/pionex-market/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/pionex-official/pionex-skills/main/skills/financial-analysis-dcf/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| financial-analysis-stock-screening | Pass | Pass | Warn |
| pionex-bot | Pass | Pass | Warn |
| pionex-portfolio | Pass | Pass | Pass |
| pionex-market | Pass | Pass | Pass |
| pionex-trade | Pass | Pass | Warn |
| financial-analysis-earnings | Pass | Pass | Warn |
| pionex-earn-dual | Pass | Pass | Warn |
| financial-analysis-comps | Pass | Pass | Pass |
| financial-analysis-dcf | Pass | Pass | Warn |
| financial-analysis-earnings-preview | Pass | Pass | Warn |
| pionex-wallet | Pass | Pass | Pass |
| pionex-earn-arbitrage | Pass | Warn | Warn |

The sample covers all 12 indexed listings, with 27 Pass, 9 Warn and 0 Fail across the three scanners. No Fail cells appear; the Warn cells sit in Snyk for most skills, and in both Socket and Snyk for pionex-earn-arbitrage.

## Limitations

- Snapshot data, verified 2026-12-30: 1,473 combined installs across 12 indexed listings; 5 GitHub stars; MIT; last pushed 2026-07-24. Counts drift over time.
- Account and order operations require Pionex API credentials and bot permissions; only the market data and SEC EDGAR skills run without them.
- The README references DESIGN-MCP-vs-SKILL.md and CHANGELOG.md, which do not appear in the current repository tree.
- All 12 indexed listings are sampled, so there is no unreviewed tail, but the verdicts above still need re-checking before production use.
- The repository is small and low-activity (5 stars, last push July 2026), so treat it as a young official suite.

## Related

- [Binance Skills Hub - Crypto Trading Skills Setup](/hermes/skills/catalog/binance-skills-hub-setup)
- [BingX API Skills - Crypto Exchange Trading Setup](/hermes/skills/catalog/bingx-api-skills-setup)
- [Gate Skills - Crypto Exchange & DEX Agent Suite Setup](/hermes/skills/catalog/gate-skills-setup)
- [Hummingbot Skills - Market-Making and Arbitrage Setup](/hermes/skills/catalog/hummingbot-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the CLI and run the onboard step before asking the agent for any account or order operation.
- Route market questions to pionex-market, which stays read-only and needs no credentials.
- Let the credential config the onboard step writes stay on disk; never paste an API key into chat.
- Reach for the SEC EDGAR skills for stock questions, since they need no Pionex account at all.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
