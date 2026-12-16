---
title: "KK Capital MCP - China A-Share Limit-Up Archives"
description: "Seven keyless tools over 1,259 trading days of China A-share limit-up ladders, theme lifecycle stages and promotion rates."
category: "Market Data"
stars: "listing via chatmcp/mcpso issue #9947 (December 15, 2026)"
added: 2026-12-15
source: "chatmcp/mcpso issue #9947 (KK Capital A-share Limit-up Review, December 15, 2026 evening sweep); https://keiicapital.cn/mcp initialized and driven keylessly on 2026-12-15 with tools/list and eight tools/call requests"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, market-data, china, a-share, limit-up, keyless]
last_updated: "2026-12-15"
---

# KK Capital MCP

**China A-share limit-up review is a daily close-time archive: how many stocks hit the limit, how high the consecutive-board ladder ran, and which themes led. KK Capital exposes that archive from October 2021 through seven keyless read-only tools, with every date answering from a settled close rather than an intraday snapshot.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://keiicapital.cn/mcp
Auth:          none (keyless, read-only, browser CORS enabled)
Tools:         7 keyless (list_trade_dates, get_market_overview, get_limit_ladder,
               get_stock_limit_history, list_theme_lifecycle, get_promotion_rate,
               get_theme_clusters)
Protocol:      2025-06-18 at initialize
Server:        kk-stock-mcp 0.2.0
Category:      Market Data
```

## The handshake, measured

`initialize` answered **200** as **kk-stock-mcp 0.2.0** (title *KK Capital A-share Limit-up Review*) on protocol **2025-06-18**, and `tools/list` returned **7** tools. The instructions state that the data starts from **2021-10** and that the tools answer facts only, not investment advice; `list_trade_dates` must be called first to pick a date that has an archive.

## Seven tools, all keyless

| Tool | What it answers |
|---|---|
| `list_trade_dates` | Archived A-share trading dates, newest first |
| `get_market_overview` | Market-level limit-up facts for one day: limit-up count, broken boards, seal rate, consecutive-board count, highest board |
| `get_limit_ladder` | The consecutive-board ladder for one day, stocks by board level with reason and ident score |
| `get_stock_limit_history` | One stock's limit-up record by six-digit code since 2021-10, with streak and reason |
| `list_theme_lifecycle` | Active themes and their lifecycle stage, count, peak and leader |
| `get_promotion_rate` | Historical N-to-N+1 board promotion rate, window and all-time baseline |
| `get_theme_clusters` | One day's limit-up stocks grouped by theme cluster |

## What it returned, driven

**Archive size.** `list_trade_dates` returned the five newest archived dates led by **2026-12-15**, with `archive_days` **1,259** and coverage *from October 2021, 1,259 consecutive trading days*.

**A day's market.** `get_market_overview` with no date (the newest settled day, **2026-12-15**) returned `limit_up` **40**, `broken_limit` **28**, `limit_down` **31**, `lianban` **6**, `max_board` **3**, `seal_rate_pct` **58.8**, `zhaban_rate_pct` **41.2**, `total_attempts` **68**.

**The ladder.** `get_limit_ladder` for the same day returned the **3-board** tier with **1** stock (**600719**, 大连热电) and the **2-board** tier with **5** stocks, each carrying a reason string and an `ident` score built from board, space, `lu20` and `fb20` parts.

**One stock's history.** `get_stock_limit_history` on **600719** for a 60-day window returned **3** limit-up events (2026-12-11, 12-14, 12-15, streak **3**), `total_events_since_2021_10` **32**, `max_streak_since_2021_10` **7**, first archive date **2021-10-12**, latest **2026-12-15**, archive generated **2026-12-15T21:05:21+08:00**.

**Themes.** `list_theme_lifecycle` over a 10-day window returned **40** themes (10 shown), led by 人形机器人 (humanoid robots) at stage **确认** (confirmed) with **8** limit-ups today, peak **12** and leader 华新精科 at board **4**; 华为昇腾 (Huawei Ascend) at stage **退潮** (ebb) with peak **13**.

**Promotion rate.** `get_promotion_rate` on board level **1**, 60-day lookback: **3,113** samples, **603** promoted, **19.4%** against a **16.5%** all-time baseline over **53,829** samples (+2.9 pp), latest day **14.3%** and the 120-day percentile **44**. On board level **3**: **168** samples, **66** promoted, **39.3%** against a **44.2%** baseline (2,875 samples, -4.9 pp), latest day **0.0%**.

**Theme clusters.** `get_theme_clusters` for 2026-12-15 returned **1** cluster, 人形机器人, with **11** members and the first eight listed by streak.

## Limits, measured

- **Requires a valid archived date.** `get_market_overview` and `get_limit_ladder` error on a date with no archive; `list_trade_dates` is the authoritative list. A request with no date answers the newest settled day.
- **Close-time archive, not live.** The server states that data is settled after the close (around 19:00 Asia/Shanghai) and does not mix intraday snapshots; `data_status` on the theme list read `close_archive`.
- **Reasons and names are Chinese.** Stock names, theme names and reason strings are Chinese; codes are six digits.
- **Ranking inputs are exposed, not guessed.** The ladder's `ident` score and the promotion-rate percentiles are returned with their component fields and method notes; `confidence_note` flags samples under 20 days as weak.
- **Facts only.** Every response carries: *Data for research only, not investment advice.*
- **Two tools were not driven.** `get_market_overview` and `get_limit_ladder` were driven without a date, and `list_theme_lifecycle` at 10 themes; `get_market_overview`/`get_limit_ladder` at an explicit historical date and `get_stock_limit_history` beyond 60 days were not exercised.

## Where this earns its place

The catalog carried one China A-share surface before this pass, a filing red-flag screen. KK Capital answers a different question: the limit-up ladder, theme lifecycle and promotion-rate history of the speculative tape, archived from October 2021 with a stated close-time boundary.

## Frequently asked

### Do I need an API key or an account?

No. The endpoint is keyless, read-only and accepts browser CORS.

### What dates are covered?

Archived trading days from **2021-10-12** to the newest settled day, **1,259** days at the 2026-12-15 read. Call `list_trade_dates` before asking for a specific day.

### Does it return live intraday prices?

No. The archive is close-settled; the server says it does not mix unsettled intraday snapshots.

### Is the promotion rate a prediction?

No. The tool states it is a historical correlation - the share of N-board stocks that reached N+1 the next day - over a stated window with an all-time baseline, and it does not assert cause or expectation.

### How do I connect it?

```json
{
  "mcpServers": {
    "kk-capital": {
      "url": "https://keiicapital.cn/mcp"
    }
  }
}
```

No header, key or OAuth step is required.
