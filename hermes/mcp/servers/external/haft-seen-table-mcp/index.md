---
title: "Haft-Seen Table MCP - Nowruz Equinox Times and Seven Seens"
description: "Five keyless tools give the exact Sal Tahvil equinox for 2027 to 2030, the seven Haft-Seen items and kids' Nowruz activities."
category: "Culture & Calendar"
stars: "chatmcp/mcpso issue #10334, December 20, 2026"
added: 2026-12-20
source: "chatmcp/mcpso issue #10334 (Haft-Seen Table, December 20, 2026 midday sweep); https://mcp.haftseentable.com/mcp answered keyless initialize 200 on 2026-12-20 and five calls were driven; registry io.github.AIdevdoer/haftseentable 1.0.0 published 2026-12-20T13:51:42Z; https://haftseentable.com reached the same day"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, calendar, culture, nowruz, equinox, keyless]
last_updated: "2026-12-20"
---

# Haft-Seen Table MCP

**Five keyless tools that carry the Nowruz calendar: the exact Sal Tahvil equinox instant for 2027 through 2030 in UTC, Tehran time and any IANA zone, the seven Haft-Seen items in Persian and English, children's activities and a shared virtual table.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://mcp.haftseentable.com/mcp
Auth:          None
Tools:         5 (get_sal_tahvil, list_haft_seen_items, get_haft_seen_item, get_kids_haft_seen_activities, share_virtual_haft_seen)
Registry:      io.github.AIdevdoer/haftseentable 1.0.0 (published 2026-12-20T13:51:42Z)
Category:      Culture & Calendar
License:       MIT (github.com/AIdevdoer/haftseentable-mcp)
```

## The handshake, measured

A keyless `initialize` at `https://mcp.haftseentable.com/mcp` answered **HTTP 200** on protocol **2025-06-18** as `haftseentable` version **1.0.0**, titled Haft-Seen Table, with website https://haftseentable.com. `tools/list` returned **5** tools.

## What the tools returned

**Sal Tahvil.** `get_sal_tahvil` with year **2027** returned `persianYear: 1406`, `utc: 2027-03-20T20:24:43Z`, `tehran: Sat 20 Mar 2027 23:54:43 IRST (29 Esfand 1405)`, `firstFarvardin: Sunday, March 21, 2027`, a live countdown and links to the countdown and "when is Nowruz" pages.

**The seven Seens.** `list_haft_seen_items` returned seven numbered items with Persian script, pronunciation and meaning:

| # | Item | Persian | Meaning (as returned) |
|---|---|---|---|
| 1 | Sabzeh | سبزه | Sprouted greens: rebirth, vitality and spring renewal |
| 2 | Samanu | سمنو | Slow-cooked wheat pudding: affluence, patience and communal strength |
| 3 | Senjed | سنجد | Dried silverberry: mature love, shelter and thoughtful wisdom |
| 4 | Seer | سیر | Whole aged garlic: medicine, bodily health and protection from harm |
| 5 | Seeb | سیب | Red or golden apples: wholesome beauty, nourishment and hospitality |
| 6 | Somagh | سماق | Crushed sumac: the ruby hue of sunrise and the triumph of spring light |
| 7 | Serkeh | سرکه | Aged vinegar: graceful maturity, emotional resilience and patient longevity |

**One item.** `get_haft_seen_item` for `Sabzeh` returned the same entry plus a `forKids` line ("Green sprouts: everything grows again in spring.") and a source link to the haft-seen-meaning page.

**Kids' activities.** `get_kids_haft_seen_activities` returned a free 4-page A4 printable pack (English and Persian labels, ages 3+ to 10): colour the table, colour the seven Seens and write each name from a bilingual word bank, cut-out matching cards, and a home hunt checklist with a 10-day Sabzeh growing diary, plus an activities list.

**Shared table.** `share_virtual_haft_seen` returned the page https://haftseentable.com/virtual-haft-seen-table, the four free table styles (Shiraz courtyard, Yazd heritage, Tehran sunlit garden, Golbahar blush and gold) and the flow: one link, each relative places up to two Seens with a blessing, the table fills to seven Seens, and the blessings open together at Sal Tahvil.

## Limits, measured

- The calendar covers **2027 to 2030** only; `get_sal_tahvil` for **2031** returned `isError: true` with "No data for 2031. Available years: 2027, 2028, 2029, 2030."
- All five tools answered without a key, an account or a sign-in.
- `get_sal_tahvil` also takes `timezone` and returns the instant in that IANA zone; the 2027 call without a zone returned UTC and Tehran.
- No server-side count of tables or items is published; the payloads are content, not a database of users.

## Where this earns its place

The catalog had no Persian or Nowruz calendar entry, and the equinox instant is the one date in that tradition that is computed rather than declared. The server also does something the catalog's cultural entries usually do not: it returns a precise UTC timestamp with the Tehran date and the Persian year beside it, so an assistant can answer "when is Sal Tahvil in 2027" with an instant any timezone can convert. It is a small tool with a narrow audience, catalogued for that checkability rather than for breadth.

## Verification

- `initialize` at `https://mcp.haftseentable.com/mcp` answered HTTP 200 on protocol 2025-06-18 as `haftseentable` 1.0.0; `tools/list` returned 5 tools.
- Five calls answered keylessly: `get_sal_tahvil` (2027 and the 2031 refusal), `list_haft_seen_items`, `get_haft_seen_item`, `get_kids_haft_seen_activities`, `share_virtual_haft_seen`.
- Official MCP Registry `io.github.AIdevdoer/haftseentable` 1.0.0, published 2026-12-20T13:51:42Z, isLatest.
- No account was created and no key was set.

## Frequently asked

### What years does the Sal Tahvil tool cover?

2027, 2028, 2029 and 2030. A request for 2031 returns an error naming the four available years.

### Do I need an API key or an account?

No. All five tools answered keylessly in this pass.

### What is Sal Tahvil?

The exact moment of the March equinox that starts the Persian New Year (Nowruz); the tool returns it in UTC, in Tehran time and in a requested timezone, with the Persian year and the first Farvardin date.

### What does the tool return for the Haft-Seen items?

Seven items, each with Persian script, a pronunciation, a meaning and a child-friendly line, with a source link for each.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 20, 2026 (Midday)](/hermes/mcp/sweeps/sweep-december20-2026-midday)
