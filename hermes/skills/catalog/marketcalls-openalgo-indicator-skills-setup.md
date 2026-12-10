---
title: "OpenAlgo Indicator Skills - Trading Analysis Setup"
description: "marketcalls/openalgo-indicator-skills: 4.7K combined installs across 7 listings; 100+ indicators, Plotly charts, Dash dashboards, and live feeds."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/marketcalls-openalgo-indicator-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-10"
tags: ["hermes skill", "agent skill", "skill setup", "technical analysis", "trading", "plotly"]
---

# OpenAlgo Indicator Skills - Setup Guide

**Source:** [marketcalls/openalgo-indicator-skills](https://www.skills.sh/marketcalls/openalgo-indicator-skills) via skills.sh - 4.7K combined installs across 7 indexed listings; surfaced in the December 10, 2026 sweep

**GitHub:** [marketcalls/openalgo-indicator-skills](https://github.com/marketcalls/openalgo-indicator-skills), 23 stars, no LICENSE file (README declares MIT), branch master, last pushed 2026-06-12, not archived. Seven skills under .claude/skills/<name>/SKILL.md, with indicator-expert carrying 12 rule files and 13 asset templates.

**Category:** Technical indicator authoring and charting for trading analysis via OpenAlgo.

**Quality Tier:** 🟢 Green. 21 Pass, 0 Warn, 0 Fail across 7 sampled skills; every sampled listing passes all three auditors. No LICENSE file in the repo (the README declares MIT).

marketcalls/openalgo-indicator-skills is a seven-skill suite for technical-indicator work on the OpenAlgo platform, aimed at Indian markets via OpenAlgo and US/global markets via yfinance. It bundles a modular indicator-expert knowledge base with 12 rule files and 13 production asset templates, plus skills for charting, scanning, dashboards, custom indicator authoring, environment setup, and live WebSocket feeds.

The indicator engine is the compiled Rust core shipped in openalgo 2.x, so 100+ indicators run O(n) at full speed on first call with no runtime compilation. Everything installs through the skills.sh CLI and reads skills from .claude/skills/, and the README documents setup for 40+ coding agents.

## Installation

```bash
# GitHub shorthand
npx skills add marketcalls/openalgo-indicator-skills

# Full GitHub URL
npx skills add https://github.com/marketcalls/openalgo-indicator-skills
```

Install a specific skill only:

```bash
npx skills add marketcalls/openalgo-indicator-skills -s indicator-chart
npx skills add marketcalls/openalgo-indicator-skills -s custom-indicator
npx skills add marketcalls/openalgo-indicator-skills -s indicator-dashboard
npx skills add marketcalls/openalgo-indicator-skills -s indicator-scanner
npx skills add marketcalls/openalgo-indicator-skills -s live-feed
npx skills add marketcalls/openalgo-indicator-skills -s indicator-setup
```

List available skills before installing, or install globally:

```bash
npx skills add marketcalls/openalgo-indicator-skills -l
npx skills add marketcalls/openalgo-indicator-skills -g
```

Set up the Python environment and API keys (openalgo 2.x requires Python 3.12 or newer):

```bash
python -m venv venv
source venv/bin/activate
pip install openalgo yfinance plotly dash dash-bootstrap-components streamlit numpy pandas python-dotenv websocket-client httpx scipy nbformat matplotlib seaborn ipywidgets
cp .env.sample .env
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| indicator-expert | 744 | OpenAlgo indicator expert: router for indicator questions, charting, custom indicators, dashboards, feeds, and scanning. |
| indicator-chart | 737 | Chart any indicator on a symbol with interactive dark-themed Plotly charts. |
| indicator-scanner | 651 | Scan multiple symbols with conditions like RSI oversold, EMA crossover, and Supertrend signals. |
| indicator-dashboard | 644 | Build Plotly Dash or Streamlit dashboards for single-symbol, multi-symbol, and multi-timeframe layouts. |
| custom-indicator | 643 | Create custom indicators with vectorized NumPy on openalgo Rust-core ta primitives. |
| indicator-setup | 627 | Set up the Python environment: installs openalgo, plotly, dash, streamlit, yfinance and creates project folders. |
| live-feed | 625 | Compute indicators in real time on live WebSocket market data with optional Plotly charting. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

Technical-indicator work is easy to get subtly wrong, and this suite pins the answers: a 100+ indicator catalog, a signal-generation pipeline, and combination rules live in the indicator-expert knowledge base rather than the model's memory. The Rust-core engine means an agent can compute indicators at full speed on first call, with no compilation step to trip over. Charting, scanning, and dashboards are split into their own skills, so a request to screen NIFTY 50 does not pull in dashboard scaffolding it does not need. Market detection is automatic: Indian symbols route to OpenAlgo and US/global symbols to yfinance, so an agent does not hand-configure the data source. For a builder, the 12 rule files plus 13 asset templates under indicator-expert are a reusable pattern for splitting a big domain skill into modular references. The main caveat is the missing LICENSE file and the 2026-06-12 last push, which means the guidance may lag openalgo changes.

## Usage

| You say | What happens |
|---|---|
| Chart the RSI for SBIN | indicator-chart renders an RSI subplot on SBIN with Plotly dark theme and overbought/oversold zones. |
| Scan NIFTY 50 for oversold RSI | indicator-scanner screens symbols against RSI, EMA crossover, Supertrend, and volume conditions. |
| Build a dashboard for RELIANCE across timeframes | indicator-dashboard generates a Dash or Streamlit app with multi-timeframe layout and confluence detection. |
| Create a zscore custom indicator | custom-indicator composes Rust-core ta primitives with vectorized NumPy and generates indicator.py, chart.py, and benchmark.py. |
| Set up the Python environment | indicator-setup creates a venv, installs openalgo and plotting packages, and writes the .env file. |
| Stream live NIFTY prices with indicators | live-feed subscribes to LTP/Quote/Depth and computes indicators on a rolling buffer. |
| Which indicator should I use for momentum? | indicator-expert routes the question through its rule files on indicators, signal generation, and combinations. |

## Verification

```bash
ls ~/.claude/skills | grep indicator
curl -sL https://raw.githubusercontent.com/marketcalls/openalgo-indicator-skills/master/.claude/skills/indicator-chart/SKILL.md | head -12
```

The raw SKILL.md path returns 200 (probed 2026-12-10). Confirm the data source by running a chart command such as /indicator-chart ema SBIN NSE D, which needs the OpenAlgo server running at http://127.0.0.1:5000 with an API key in .env.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-10) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| indicator-expert | Pass | Pass | Pass |
| indicator-chart | Pass | Pass | Pass |
| indicator-scanner | Pass | Pass | Pass |
| indicator-dashboard | Pass | Pass | Pass |
| custom-indicator | Pass | Pass | Pass |
| indicator-setup | Pass | Pass | Pass |
| live-feed | Pass | Pass | Pass |

All 7 sampled listings carry real verdicts (7 of 7 sampled).

## Limitations

- Snapshot data, verified 2026-12-10: 4,671 combined installs across 7 indexed listings; 23 GitHub stars; no LICENSE file; last pushed 2026-06-12. Counts drift over time.
- The repository has no LICENSE file, though the README declares MIT; treat the licensing as ambiguous until a LICENSE file lands.
- openalgo 2.x requires Python 3.12 or newer, so older interpreters cannot run the Rust-core indicator engine.
- Indian-market data requires a broker account wired through OpenAlgo and an OPENALGO_API_KEY; US/global data via yfinance needs no key.
- The last push was 2026-06-12, so the skills may lag openalgo library changes that postdate the snapshot.

## Related

- [Market Data Skills - Trading and Fundamentals Setup](/hermes/skills/catalog/gauss314-market-data-skills-setup)
- [Stock Checker - Ticker Analysis for Agents Setup](/hermes/skills/catalog/gracefullight-stock-checker-setup)
- [CCXT Skills - Unified Crypto Exchange API Setup](/hermes/skills/catalog/ccxt-setup)
- [Nansen CLI - Onchain Data and Trading Skills Setup](/hermes/skills/catalog/nansen-ai-nansen-cli-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install globally with npx skills add marketcalls/openalgo-indicator-skills -g so every project can reach the indicator skills.
- Run indicator-setup first so the venv, packages, and .env exist before charting or scanning.
- Reach for JSON or Plotly HTML output rather than terminal text when an agent consumes the result.
- Always run ta.exrem on raw buy/sell signals to strip excess signals before backtesting.
- Start with indicator-expert to load the 12 rule files, then delegate to chart, scanner, or dashboard skills.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
