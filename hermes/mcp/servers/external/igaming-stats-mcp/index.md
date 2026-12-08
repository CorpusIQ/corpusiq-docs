---
title: "iGaming Stats - Sourced Casino Market Statistics"
description: "Keyless MCP over casino and gambling market statistics where every figure carries the regulator or industry body as its source."
category: Data & Analytics
stars: "n/a (hosted vendor endpoint, keyless)"
added: 2026-12-07
source: "chatmcp/mcpso issue #9156 (December 7, 2026 evening window); POST initialize, tools/list and tools/call on https://casino.rip/mcp read 2026-12-08 at 04:04Z to 04:06Z; fixture: get_key_stats, search_statistics and get_statistic plus the methodology document"
relevance: "★★★"
tags: [mcp, discovery, sweep, evening, igaming, gambling, market-research, statistics, regulation, tax, keyless, remote-mcp]
last_updated: "2026-12-07"
---

# iGaming Stats

**A market-sizing answer is only as good as the line that says where each number came from, and this server refuses to carry a figure it cannot trace.** Six keyless tools over casino and gambling industry statistics: global and online revenue, revenue by country, regulation and tax rates, fines, the largest companies, house edge and records - each row joined by its source and publication date, with ranges shown when two sources disagree.

```text
Server type:   Remote, Streamable HTTP (stateless)
Endpoint:      https://casino.rip/mcp
Auth:          none (free, read-only)
Tools:         6 (get_key_stats, search_statistics, list_statistics, get_statistic, get_recent_updates, get_methodology)
Scope:         global market, country statistics, regulation and tax, companies, games, the Casino RIP Index
Licence:       CC BY 4.0 with a citation line on every figure
Publisher:     Casino RIP (casino.rip)
```

## The handshake, and one edge that will bite a client

`initialize` with a **Chrome user agent** answered **HTTP/2 200** as `igaming-stats` version **1.0.0** on protocol **2025-06-18**, with `websiteUrl` set to `https://casino.rip/docs/mcp`. The same request from a default Python `urllib` user agent was refused at the edge before it reached JSON-RPC: **403**, Cloudflare error **1010**, `browser_signature_banned`, "The site owner has blocked access based on your browser's signature." Recorded as a client-side requirement rather than a defect: send a real browser user agent or the server is unreachable.

`tools/list` answered **200** with **six** tools, all read-only:

| Tool | What it returns |
|---|---|
| `get_key_stats` | The headline figures of the year, each with value, period, change and source |
| `search_statistics` | Keyword search across every figure, with the id needed for the detail call |
| `list_statistics` | The table of contents: every section and figure with its id and takeaway |
| `get_statistic` | One figure in full: chart, table, timeline or fact list, with note, source and citation line |
| `get_recent_updates` | The update log, the last refresh, the next due date and each source's own update cadence |
| `get_methodology` | How figures are collected, term definitions, the licence and the citation form |

## Headline figures, each with its source

`get_key_stats` returned the 2026 headline table, updated **5 December 2026**. Eight rows, quoted as returned:

| Figure | Value | Period | Change | Source |
|---|---|---|---|---|
| Global gambling gross gaming revenue (estimate) | $758B | Worldwide, 2025 | +6.5% on 2024 | H2 Gambling Capital, 30 April 2026 |
| Online share of global gambling revenue | 41% | Worldwide, 2024 | up from 20% in 2015 | H2 Gambling Capital, 30 April 2026 |
| Global online gambling revenue (estimate) | $327B | Worldwide, 2025 | +11.6% on 2024 | H2 Gambling Capital, 30 April 2026 |
| US commercial gaming revenue | $78.6B | United States, 2025 | +9.1% on 2024 | American Gaming Association, 12 May 2026 |
| Macau casino gross gaming revenue | MOP 247.4B (about US$30.8B) | Macau, 2025 | +9.1% on 2024 | Macau DICJ, 1 December 2026 |
| European gambling revenue | €123.4B | EU27 and UK, 2024 | +5% on 2023 | EGBA and H2 Gambling Capital, 24 March 2025 |
| Great Britain gross gambling yield | £17.5B | April 2025 to March 2026 | +4.4% | UK Gambling Commission, 17 September 2026 |
| Australian gambling losses | A$33.0B (A$1,528 per adult) | Australia, 2024-25 | +2.7% | Queensland Government Statistician, 41st edition |

Four different currencies, three different statistical agencies and a market model, each on its own line. That is the shape a market-sizing answer needs before anyone repeats it in a deck.

## One figure in full: tax on online casino revenue

`search_statistics` on `online casino tax` returned two hits, the second being a regulation timeline. `get_statistic` on `online-casino-tax` returned the full table, rates in force in **December 2026**:

| Jurisdiction | Tax rate (% of GGR) | Note |
|---|---|---|
| Pennsylvania (online slots) | 54% | 16% on online table games |
| United Kingdom | 40% | from 1 April 2026, was 21% |
| Netherlands | 37.8% | from 1 January 2026, was 34.2% |
| Denmark | 28% | |
| Michigan (top band) | 28% | graduated from 20% |
| Italy | 25.5% | online casino, poker and bingo |
| Sweden | 22% | was 18% until 2024 |
| Spain | 20% | |
| New Jersey | 19.75% | from 1 July 2025 |
| Brazil | 13% | 2026, rising to 15% by 2028 |
| New Zealand | 12% | online gambling duty |

The note under the table is the part most rate lists omit: Germany taxes stakes rather than revenue (5.3% of every stake on virtual slots and poker) and France does not permit online casino, so neither is comparable, and licence fees and levies are excluded. The response closes with the source, the section, the data-set date and a citation line naming CC BY 4.0 - a figure a reader can check and an agent can print with its provenance intact.

## Why this matters for operators

Most "how big is this market" answers arrive as a single unsourced number. This surface is built the other way around, and the methodology tool states the rules plainly: figures come from regulators, industry bodies and company filings, and from trade press only where it reports those sources; estimates and forecasts are marked; numbers this publisher derives itself are marked as its own; currencies are not converted; when sources disagree the range is shown with an explanation instead of a pick; and a figure that cannot be traced is left out. The page is re-checked weekly and every change is logged.

For an operator the tax table is the useful half, because it is the shape of a real decision - where a licence is worth holding - and it carries the dates the rates changed, so a model built last year can be corrected rather than abandoned.

## Limits recorded

- **The publisher is an affiliate-funded review site.** The core figures are compiled from third parties and named as such, but the "Casino RIP Index" (bonus terms, licences, payment methods, slot counts) is counted from its own reviews - a self-derived data set, on one shelf of the catalogue.
- **Compiled, not primary.** Every row cites the regulator or body, and the citation must travel with the figure; the guide quotes the source rather than restating the number as fact.
- **No currency conversion.** Amounts stay in the currency the source reported, with a dollar figure only where the source gave one.
- **A user-agent gate at the edge** blocks scripted clients; a browser user agent is required before any JSON-RPC exchange.
- **Free and read-only, six tools.** No account, no key, no writes; the update log is the only "change" surface.
- **One vertical.** Gambling only - useful for market context, taxation and licensing comparisons, and not a substitute for a primary filing or a regulator's own publication.

## FAQ

### Is the data free to reuse?

Yes, under **CC BY 4.0**. The server returns a citation line with each figure and asks that both the compiled page and the original source above it are named. Commercial reuse is permitted with attribution; the licence text is in `get_methodology`.

### How current is it?

The headline table was updated **5 December 2026** and the tax table carries the same data-set date. `get_recent_updates` returns the change log, the last refresh and the next due date per source, so the age of a figure is a tool call rather than an assumption.

### Why do some numbers come as a range or an estimate?

Because the underlying sources disagree or are modelled. The methodology marks third-party models as estimates, shows the range with an explanation when sources conflict, and leaves out anything it cannot trace - which is the behaviour you want from a figure before it enters a financial model.
