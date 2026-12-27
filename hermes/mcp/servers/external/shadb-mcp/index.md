---
title: "ShaDB MCP - Japan Company Public-Record Signals"
description: "Japan company lookup over the NTA register, gBizINFO, the Official Gazette and EDINET, with seventeen change signals behind a free API key."
category: "Finance"
stars: "n/a (hosted remote; free API key, 30 calls a month; MIT repo)"
added: 2026-12-27
source: "chatmcp/mcpso issue #10848 (2026-12-27T16:28:07Z); keyless initialize and tools/list on https://shadb.com/mcp read 2026-12-27 between 17:05Z and 17:12Z; https://shadb.com/connect, https://shadb.com/pricing and https://shadb.com read the same hour; official registry record com.shadb/shadb-mcp 0.1.0 against serverInfo 1.0.0"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, japan, corporate-registry, gbizinfo, edinet, signals, kyb, api-key]
last_updated: "2026-12-27"
---

# ShaDB MCP

**5.83 million Japanese corporations, looked up by name, securities code or 13-digit corporate number, with a second surface that answers what changed: a new procurement award, a head-office move, a subsidy, a patent, a merger. ShaDB reads the National Tax Agency register, gBizINFO, the Official Gazette and EDINET, and puts the change feed behind a small monthly API allowance.**

```
Server type:   Remote (Streamable HTTP, hosted) plus an MIT stdio package on GitHub
Endpoint:      https://shadb.com/mcp
serverInfo:    shadb 1.0.0, protocol 2025-06-18
Auth:          Bearer API key for tools/call; initialize and tools/list answer keylessly
Tools:         4 (all read-only)
Registry:      com.shadb/shadb-mcp 0.1.0 (below serverInfo 1.0.0)
Vendor docs:   https://shadb.com/connect
Pricing:       Free 30 calls a month; Standard ¥980/mo; Pro ¥4,980/mo
Filed:         chatmcp/mcpso #10848, 2026-12-27T16:28:07Z
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-06-18** as **shadb** **1.0.0** declaring a `tools` capability. A keyless `POST tools/list` answered **200** with **four** tools, each with a strict JSON Schema input and all four annotated `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: true`.

A keyless `tools/call` (`search_companies` on a company name) returned **401** with `{"code":-32001,"message":"API key required. Register for free at https://shadb.com/account/billing and send Authorization: Bearer <key>"}`. **Discovery open, execution keyed**: `initialize` and `tools/list` answer without a credential, execution needs the key from a free account. No `tools/call` was driven this pass.

## The four tools

| Tool | Input | What it answers |
|---|---|---|
| `search_companies` | `query` (required), `limit` 1-50 default 20 | Search by company name, securities code or corporate number |
| `get_company` | `corporateNumber` (13 characters; a number or a ShaDB company-page URL) | One company's record |
| `find_companies` | `q`, `signal`, `sector`, `pref`, `listed`, `min_employees`, `max_employees`, `min_growth_pct`, `has_website`, `has_contact_url`, `since`, `limit`, `offset`, `sort` | Cross-search companies by disclosure and public-record signals, industry, region and size |
| `list_signals` | Same filters minus `sort` | Newest-first signals matching the filters |

- `sector` takes a 4-digit industry code or an industry name; `pref` takes a prefecture code or name; `listed` is `all`, `listed` or `unlisted`; `since` is a date.
- `find_companies` can sort by `signal_date`, `employees`, `growth`, `sales` or `code`.

## The signal vocabulary

The `signal` field carries a strict schema pattern. Three group names - `issues`, `public_events`, `registry` - and **seventeen** named signals:

`issue_ai_dx`, `issue_investment`, `issue_hiring_org`, `issue_alliance_ma`, `issue_management`, `subsidy`, `procurement`, `certification`, `patent`, `design`, `trademark`, `press_release`, `headcount_growth`, `move`, `rename`, `merger`, `gazette_financial`.

## The data behind it

The vendor homepage states **5.83 million** Japanese corporations (日本の法人 583万社) and names the sources 国税庁 (National Tax Agency), gBizINFO and 官報 (Official Gazette), with the filing adding EDINET securities filings. It shows the newest public-record changes from those publishers covering the most recent two years for listed and unlisted companies alike, plus a newest-press-release feed. The docs page also gives a local stdio path through `npx -y github:n-asuy/shadb-mcp`, with the MIT repository at `github.com/n-asuy/shadb-mcp`.

## Pricing

From the vendor pricing page, read 2026-12-27 (prices tax included):

| Plan | Price | Requests a month | Per minute |
|---|---|---|---|
| Free | ¥0, no card | 30 | 20 |
| Standard | ¥980 (¥650 billed yearly) | 1,000 | 60 |
| Pro | ¥4,980 (¥3,317 billed yearly) | 10,000 | 120 |

REST (`/api/v1/`) calls and MCP tool calls count together against the monthly allowance. The allowance resets on the 1st at 0:00 Japan time, unused calls do not roll over, and a cap returns HTTP 429 with no overage charge. Free viewing is limited to the top 3 major shareholders, the latest 1 fiscal year and the latest 25 publications per kind; paid plans open all of them; CSV export (up to 1,000 rows a call) is Pro only; watch notifications are listed as coming.

## Recorded defects and limits

- **Version drift.** The official registry record is `com.shadb/shadb-mcp` **0.1.0** while the endpoint's `serverInfo` is **shadb** **1.0.0**.
- **No call was driven.** `tools/call` needs a free API key; this pass recorded the discovery handshake, the schema and the vendor pages only.
- **Tool descriptions are in Japanese** on the wire; the JSON Schema itself is in English.
- **Vendor figures are not reproduced.** The 5.83 million count and the source mix are statements on the vendor site read on 2026-12-27.
- **One page carries a Japan-standard date ahead of this pass** (最終更新日 2026-12-28 on the connect page; it is already December 28 in Japan).

## FAQ

### Do I need an account or an API key?

For the tool list, no: keyless `initialize` and `tools/list` answered **200**. For any `tools/call`, yes: the keyless call returned HTTP **401** `-32001` "API key required. Register for free at https://shadb.com/account/billing and send Authorization: Bearer <key>".

### How is this different from the Japan Corporate Number guide?

[Japan Corporate Number and Invoice Check - KYB Against the NTA Register](/hermes/mcp/servers/external/japan-corporate-number-mcp/) reads the NTA corporate-number register and the qualified invoice issuer register keylessly and answers identity and invoice status. ShaDB reads the NTA register plus gBizINFO, the Official Gazette and EDINET, and its distinct surface is the signal feed: `find_companies` and `list_signals` over seventeen change types (procurement, subsidy, patent, merger, move, rename and more) with industry, region and size filters.

### What does the free plan return?

30 requests a month at 20 a minute, and company pages limited to the top 3 major shareholders, the latest fiscal year and the latest 25 publications per kind. Paid plans open the full records.

### What does the official registry say?

`com.shadb/shadb-mcp` 0.1.0, remote `https://shadb.com/mcp`, described as "Search and verify 5.83M Japanese corporations from NTA, gBizINFO, and EDINET on shadb.com." The endpoint reports serverInfo shadb 1.0.0.

## Related guides

- [Japan Corporate Number and Invoice Check - KYB Against the NTA Register](/hermes/mcp/servers/external/japan-corporate-number-mcp/)
- [corpdex MCP - Supplier Checks Across 14 Registers](/hermes/mcp/servers/external/corpdex-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
