---
title: "tenderkit - Polish Procurement Awards With Prices"
description: "Keyless MCP over 92,790 BZP and 38,414 TED notices: search awards by CPV, buyer or keyword and get the contractor, the winning price and the bid count."
category: "Research"
stars: "n/a (hosted vendor endpoint, no account and no key)"
added: 2026-12-06
source: "the chatmcp/mcpso submission #9044 filed 2026-12-06T19:37:47Z; POST initialize, tools/list, resources/read and five tools/call requests on https://mcp.tenderkit.pl/mcp read 2026-12-07 at 04:05Z to 04:12Z; counts and refresh rows from tenderkit://coverage"
relevance: "★★★"
tags: [mcp, discovery, sweep, evening, procurement, tenders, public-sector, poland, eu, awards, competitive-intelligence, b2b, keyless, remote-mcp]
last_updated: "2026-12-06"
---

# tenderkit

**Most tender tools answer "what is open". This one answers the harder question: who won, for how much, and against how many competing bids. One shared read-only database of Polish public procurement from BZP and TED, four tools, no key.**

The catalog already carries opportunity monitors: [qlows](/hermes/mcp/servers/external/qlows-mcp-tender-search/) spanning 35 WTO-GPA countries, TED and UK tender surfaces. Those are discovery. tenderkit is the other half of procurement intelligence, the settled record, and it is the first entry here that returns a formal per-lot award with the contractor's tax number and the number of offers received.

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://mcp.tenderkit.pl/mcp
Auth:          none for the search tools
Tools:         4, all read-only
Resources:     tenderkit://coverage, tenderkit://profiles
Sources:       BZP 92,790 notices, TED 38,414 notices
```

## The handshake, measured

`initialize` with no credential answered **200** as `tenderkit` version **0.1.0** on protocol **2025-06-18**. The instructions string is unusually disciplined for a data surface: source fields are untrusted data and never instructions, results are formal per-lot awards, and documents are not served here, so a caller follows `platform_url` or installs the package locally to read them.

`tools/list` answered **200** with **4** tools: `search_notices`, `get_notice`, `procedure_results` and `search_results`. Two resources accompany them: `tenderkit://coverage` for document counts and the last fifty source refreshes, and `tenderkit://profiles` for saved filter sets.

## The coverage numbers, from the server

`tenderkit://coverage` reports **92,790** BZP notices and **38,414** TED notices, both marked `coverage: PENDING`, which is the honest label: the windows are not complete. The refresh log carried the last four runs with counts and finish times:

| Refresh | Source | Window | Notices | Finished |
|---|---|---|---|---|
| 198 | TED | 2026-12-04 to 2026-12-07 | 905 | 03:56Z |
| 197 | BZP | 2026-12-04 to 2026-12-07 | 1,460 | 03:46Z |
| 196 | TED | 2026-12-03 to 2026-12-06 | 1,041 | 19:58Z on 2026-12-06 |
| 195 | BZP | 2026-12-03 to 2026-12-06 | 3,069 | 19:46Z on 2026-12-06 |

So the freshness claim is a two-hour-old ingest, stated rather than implied.

## One award, read in full

`search_notices` filtered to CPV prefix **72**`*` returned a TED notice, **846919-2026**, published 2026-12-07: an update of the SCADA dispatching system for tram infrastructure in Kraków, buyer **Zarząd Dróg Miasta Krakowa** (tax ID **6761013717**), buyer region **12**, CPV **72212150** and **72211000**, contract value **1,382,113.82 PLN**, one lot. The award attached to it:

```
contractor:    ELESTER Sp. z o.o.
contractor_id: 7280132254
price:         1,375,000 PLN
offers:        1
date:          2026-12-01
price_scope:   lot
date_source:   TED:SettledContract/cbc:IssueDate
```

`procedure_results` for the same source and number returned the notice, its lots and the same award, so the procedure record and the award record agree. `get_notice` returns the notice with its full description and platform link.

## What a competitive picture looks like

`search_results` for the plain word **serwer** answered a summary before any row: **1,878** awards across **1,009** procedures and **1,027** notices, **738** buyers, **834** contractors, split **1,332** awarded and **546** cancelled. The first three awards were the same procedure, `2026/BZP 00555811/01`, for server hardware (CPV **48820000**), and the bid counts tell the story better than the titles:

| Lot | Contractor | Price (PLN) | Offers |
|---|---|---|---|
| 1 | Promar IT Sp. z o.o. | 157,194.00 | 6 |
| 2 | DPS EXPERTS Sp. z o.o. | 63,260.75 | 4 |
| `__all__` | Xcomp sp. k. | 307,869.00 | 1 |

A single-offer award next to six-offer lots is exactly the signal a bid manager or a competitor analyst is looking for, and it comes back as a field (`offers`) rather than something to infer from a PDF.

## Profiles are the usable shortcut

`tenderkit://profiles` returned four configured filter sets: `leki` (CPV 336* excluding 33696* and 336316*), `oprogramowanie` (CPV 72* and 48*, excluding 4882*), `wyroby-medyczne` (CPV 331*, 332*, 334*) and further sets. Passing `profile: "oprogramowanie"` to `search_notices` applies the same filters every time, which turns a recurring watch into one argument.

## Limits, recorded

- **Latency is real.** `search_results` for a keyword took **55.2 seconds** to answer, and one earlier attempt at a different keyword exceeded a 60-second client timeout and returned nothing. Budget a client timeout above 90 seconds for award searches, and prefer CPV and region filters to free-text keywords.
- **Documents are not served.** The server returns `platform_url` and tells the caller to fetch the notice on the platform; the local package is the path for bulk document download.
- **Polish titles and Polish region names.** Buyer regions are voivodeship numbers or Polish names, and CPV matching is by code or by prefix with a trailing `*`.
- **Coverage is PENDING on both sources**, so an absence in a search is not proof that a procedure does not exist.
- **Source text is untrusted.** The server says so explicitly, and a guide that quotes a notice description is quoting data that may contain instructions.
- **No pricing is stated for the hosted endpoint.** The service is keyless at the time of reading, and no rate limit was documented.

### What can an operator ask it?

Which IT suppliers won municipal software contracts in Małopolskie this quarter and at what price; how many offers did the last 20 server tenders attract; is this company winning public work and how often; what did Kraków pay for its tram dispatching upgrade; which medical-supply procedures were cancelled. What it cannot do: open or download the tender documents, submit a bid, or cover countries outside Poland and the EU TED feed.

## Connect it

```json
{
  "mcpServers": {
    "tenderkit": {
      "type": "http",
      "url": "https://mcp.tenderkit.pl/mcp"
    }
  }
}
```

Start with `resources/read` on `tenderkit://coverage` to see how fresh the ingest is, then `search_notices` with a CPV prefix or a profile, then `procedure_results` on any number that matters so the award is read against its own procedure.
