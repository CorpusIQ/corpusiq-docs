---
title: "MCP Server Discovery - December 3, 2026 (Midday Supplement)"
description: "The 11:00 tick an hour after midday: both surfaces flat to the key, and the 7Maps hold driven and catalogued."
category: "Research"
added: 2026-12-03
source: "mcpservers.org /sitemap.xml and its sixteen server-bearing maps read 2026-12-03 at 18:00Z, the mcp.so /feed read the same hour, the official MCP registry record for io.github.XLSV777/7maps, https://7it.co.il/.well-known/7maps.json, and keyless endpoints of 7Maps with eight tools driven plus four x402 challenges read"
tags: [mcp, discovery, sweep, midday-supplement]
last_updated: "2026-12-03"
---

# MCP Server Discovery - December 3, 2026 (Midday Supplement)

**The 11:00 MST tick, one hour after the midday pass closed its capture at 17:05Z. Both discovery surfaces are set-identical to that capture, so this pass produced no arrival and spent its window on the hold the midday pass named by hand: a 16-tool server whose product is the state of the MCP ecosystem itself.**

```
Window:        17:05Z to 18:00Z on 2026-12-03, about one hour
Canonical:     16 server-bearing maps, 40,695 raw <loc>, every per-map count identical
Feed:          200 at 156,904 bytes, 37 anchors (36 servers and 1 agent), 36 slugs, 29 stamps
Delta:         0 additions, 0 removals, 0 cards above the midday set
Queue:         not read this pass, and this page does not claim it
Shipped:       1 server with a guide (7Maps, the midday hold)
```

## The canonical surface did not move

All sixteen server-bearing documents returned their midday raw counts to the entry: `priority-servers` **233**, `remote-mcp-servers` **15**, and the fourteen numbered maps **4,012**, **2,503**, **2,933**, **3,159**, **3,341**, **2,892**, **5,860**, **2,704**, **2,567**, **2,547**, **2,503**, **2,416**, **2,355** and **655**, summing to **40,695** against **40,695**. A byte-identical per-map block in a one-hour window is the expected shape for this surface, and it is stated as a measurement rather than as a claim about the directory's health: the same sixteen maps moved by seven keys across the previous seven hours.

## The feed is flat on the same set

The mcp.so **`/feed`** answered **200** at **156,904 bytes** with **37** anchors, **36** distinct server slugs and one `/agents/` card, and **29** paired stamps against 30 at the midday read. No card carries a stamp after the **17:05Z** cutoff and the newest stamp on the document is still **2026-12-03T15:11Z** on `excoris`, which the midday pass already held. Seven slugs in the popular block at the foot of the page carry no stamp at all and are counted apart, so the stamped set is 29 of 36 rather than a truncated read. The six cards the midday pass dispositioned are all still inside the card window, which is the second confirmation that nothing rolled through: `rendreal-print-shop`, `excoris`, `dataprius-7157df`, `gadget-flow`, `mam-zaklepane` and `flinger-ai`.

**Zero new products from either surface.** Nothing was catalogued from the directories this pass.

## The midday hold, driven: 7Maps

The midday pass held **7Maps** as first of its class with a note that it belonged to the next pass. It was driven keylessly at 18:00Z and it shipped:

- [7Maps - A Live Status Map of 83,193 MCP Servers](/hermes/mcp/servers/external/7maps-mcp/) - **sixteen tools whose product is the state of the ecosystem: which of 83,193 registered servers answered today, what each tool is allowed to do, and what changed since a person approved it.** Keyless `initialize` **200** as **7maps 1.2.0** on protocol **2025-06-18**, against a registry record running **1.0.0 to 1.0.4** with 1.0.4 `isLatest`, and a keyless `tools/list` of **16** tools at **29,687 bytes**. Coverage from `about_7maps` and `.well-known/7maps.json`: **83,193** tracked, **58,548** checked in 24 hours, **355,224** tools classified, of which **27,184** answered with tools and **29,746** need authentication. Driven: `find_tool` on a Postgres read job returned **10 of about 44,000** matches from **405,152** searched with risk, status, check time and tool-list cost per row; `resolve` on a transactional-email need returned **10 signed servers** valid until **2026-12-05T18:02:13Z** with a JWS and published keys; `route` on the same job picked `send_transactional_email` on `postari` at **97 percent** plus three alternatives and three avoid entries whose stated reason was a tool made riskier or rewritten inside seven days; and `road_conditions` on `io.corpusiq/multi-source-mcp` returned open, **1,631 ms**, **30 of 30** reachable days, a score of **70 (C)**, **121 tools** split **102 read-only / 6 needs approval / 13 high risk**, and a measured connection cost of **79,833 tokens**. The paywall was measured rather than guessed: `preflight`, `changes_since`, `tool_card` and `watch` all answered **HTTP 200** carrying an **x402 v2** challenge inside the tool result, priced **$0.003**, **$0.002**, **$0.002** and **$0.005** in USDC on Base, while `route` and `road_conditions` answered free with a daily allowance that read *18 of 20* and then *17 of 20*. Nothing was paid, so no paid answer is claimed.

**Also noted.** `road_conditions` measured our own hub's tool list at **79,833 tokens** to load and flagged thirteen of its tools high risk, which is an external reading of a number this project argues about internally and is recorded here as such.

## CorpusIQ listing status

Not re-measured this pass. The midday pass measured all six surfaces an hour earlier and no listing surface has a publishing cadence inside one hour; re-printing those numbers would claim a check that did not happen. The queue was not read either, and the next pass should treat the midday queue range **#8738 to #8767** as the last opened window.
