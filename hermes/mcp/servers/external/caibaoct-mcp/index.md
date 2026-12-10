---
title: "CaibaoCT MCP - China A-Share Filing Red Flags"
description: "A zero-auth screen of China A-share filings: a health score, hard red-line audit pools and sector-level risk, read from public statutory statements."
category: "Finance and Compliance"
stars: "n/a (hosted endpoint, keyless and read-only)"
added: 2026-12-10
source: "chatmcp/mcpso issue #9434 filed 2026-12-10T13:26:25Z; POST initialize, tools/list and four tools/call requests on https://caibaoct.com/mcp read 2026-12-10 between 17:55Z and 18:12Z"
relevance: "★★☆"
tags: [mcp, discovery, sweep, midday-supplement, finance, china, a-share, filings, audit, risk, keyless, remote-mcp]
last_updated: "2026-12-10"
---

# CaibaoCT MCP

**Most earnings tools tell an investor what to buy. This one only subtracts: it reads the public statutory filing of a Chinese listed company and flags the accounting that tends to come before trouble.** CaibaoCT scores a China A-share company for filing health, screens the whole market for hard red-line accounting signatures, and reports sector-level risk and commodity margin spreads. It answers with no account and no key, and the answers end with the same sentence on every call, that the reading is not investment advice.

```text
Server type:   Remote, Streamable HTTP (an npm bridge exists: npx caibaoct-mcp)
Endpoint:      https://caibaoct.com/mcp
Auth:          none to connect (zero auth); a free X-Plugin-Key unlocks the full breakdown
Tools:         3
Protocol:      2025-06-18
Server:        caibaoct-ashare-mcp 9.0.0
Registry:      com.caibaoct/ashare-ct
Coverage:      5,500+ China A-share stocks
Language:      Chinese
Operator:      caibaoct.com
```

## The handshake, measured

`initialize` with no credential answered **200** as **caibaoct-ashare-mcp** version **9.0.0** on protocol **2025-06-18**. The instructions string sets the frame before any tool is called: the server provides objective *robust, watch and high-risk* signals, financial stocks are not scored yet, a high-risk verdict is triggered only by an objective hard red line, and it never predicts short-term moves and is not investment advice. `tools/list` returned **3** tools, all read-only:

| Tool | What it does |
|---|---|
| `get_stock_ct` | Filing health check for one or more A-share stocks by code (600519) or exact short name (比亚迪, 贵州茅台), returning a robust/watch/high-risk signal and a health score |
| `screen_stocks` | Screen the market for a risk pool: `white_horse_trap` (high expectation divergence), `silent_drop` (idiosyncratic research silence) or `redline` (governance and report hard red lines) |
| `get_sector_commodity_radar` | A SW industry's financial-risk distribution plus the dual-caliber commodity processing-margin radar for the chain it belongs to |

## Three calls driven

**A blue chip, scored.** `get_stock_ct` on **600519** returned **[robust] Kweichow Moutai (600519.SH), health score 91/100**, the one-line verdict reading that the core cash flow, solvency and audit items in the public statutory statements did not trigger a preset red line (the most recent annual report carrying a **standard unqualified opinion**), with a stable statistical buffer. The watch points it volunteered were calendar facts, not opinions: the late-January voluntary results and the April formal annual report for cash-flow continuity.

**A second name, to check the score moves.** `get_stock_ct` on **002594** returned **[robust] BYD (002594.SZ), health score 88/100** with the same shape, which shows the score is computed per company rather than a constant. Two names from different industries landing at 91 and 88 with the same standard-opinion note is the honest picture of a screener whose default is *nothing flagged*, not a hot-stock list.

**The whole market, and one sector.** `screen_stocks` with `pool_type` **redline** answered, in anonymous mode, that **154** companies currently match the governance and report hard red-line pool (major non-standard audit opinion, deposit-loan double-high divergence, rigid short-term debt squeeze, high-pledge red line). Anonymous mode returns the matching total only; the named roster needs the web dashboard or a free key. `get_sector_commodity_radar` on **steel (钢铁)** returned a futures rolling update dated **2026-12-09** against an initial baseline of **2026-12-02** and a V8 caliber calibration of **2026-12-06**, with the black-metallurgy per-ton steel gross-margin spread reading *stable*, a quarter cumulative average up **+2.3%** quarter on quarter, a 20-day spot marginal move of **-0.6%**, and a year-on-year change of **-2.0%** on a 30-45 day inventory turnover. The same answer put the steel sector's **44** companies at a non-high-risk sample mean of **65**, an average stall probability of **12.0%**, and four companies each in the hard-red-line high-risk, high-expectation-divergence and idiosyncratic-silence pools.

## Why this matters for operators

- **It subtracts rather than recommends.** There is no buy list here. The output is a score, a red-line check and a watch calendar, which is the part of equity research a compliance-minded operator can actually use without crossing into advice.
- **The red-line pool is a market-wide census.** A single call reports that **154** of the roughly 5,500 listed companies trip a hard accounting red line right now, which is a screening fact rather than a stock pick.
- **The margin radar dates itself.** Every sector answer carries the futures rolling update, the initial baseline and the calibration date, so a spread quoted from it is a spread with a date rather than a number of unknown vintage.
- **The provenance is the statutory filing.** The verbiage states that every figure is computed from the public periodic reports, public audit opinions and exchange market data under one published formula across the whole market, which is the difference between a screener and a rumour.

## Limits recorded

- **Anonymous mode is the lightweight tier.** `get_stock_ct` returns the headline verdict and score; the full TTM cash-flow calibration, the audit red-line detail and the futures spread breakdown need a free **X-Plugin-Key**.
- **`screen_stocks` returns a count, not the names, without a key.** The redline pool reported **154** matches and pointed to the web dashboard for the roster, so an anonymous agent gets the size of the pool and not the list.
- **The output is Chinese only.** The instructions, the tool results and the disclaimers are in Chinese; an English-language agent has to translate, and the guide quotes the translated reading rather than a machine summary.
- **Financial stocks are not scored yet.** The instructions state that banks and other financial companies are exempt from the score and can be flagged high-risk only by an objective hard red line.
- **It is explicitly not investment advice.** Every answer ends with the same disclaimer that it does not predict short-term moves and is not a recommendation; the guide repeats that frame rather than presenting a score as a rating.
- **Version 9.0.0 is young and self-dated.** The newest data in this pass is a futures rolling update of 2026-12-09, so a caller should read the embedded dates rather than assume the filing data is same-day.

## Frequently asked questions

### Does CaibaoCT need an API key?

No to connect and to run a call. Zero auth answered every tool; a free **X-Plugin-Key** only unlocks the heavier breakdown (full TTM cash flow, audit red-line detail, the named screening roster).

### What companies does it cover?

China A-share listed companies, a universe stated as **5,500+**, screened by SW industry classification, with a sector radar covering the major cyclical and manufacturing chains such as steel, base chemicals and new energy.

### Is a health score a buy or sell signal?

No. The server states plainly that it only subtracts and never predicts short-term moves, and that its output is not investment advice. The score flags accounting risk, not expected return.

### Can an agent get the names behind a red-line pool?

Only with the key or the web dashboard. In anonymous mode `screen_stocks` returns the matching total (154 for the redline pool on this pass) and not the list.
