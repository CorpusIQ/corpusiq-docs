---
title: "Licitaciones MCP - Chile Public Tenders Over MCP"
description: "Keyless Chilean public tender search over Mercado Publico: 1,353 open tenders, closing-soon lists, tender detail and market stats."
category: "Business Operations"
stars: "n/a (hosted remote Streamable HTTP; free 100 calls a day, no signup)"
added: 2026-12-27
source: "mcpservers.org servers/19 refill (licitamcp/licitaciones-mcp, lastmod 2026-12-27T00:30:17Z); POST initialize, tools/list and seven tools/call requests on https://licitamcp.com/mcp read 2026-12-27 between 10:02Z and 10:08Z; official registry record com.licitamcp/licitaciones 0.9.0 against a live server reporting 0.10.2; vendor page https://licitamcp.com read the same hour"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, tenders, procurement, chile, latam, keyless]
last_updated: "2026-12-27"
---

# Licitaciones MCP

**Chile publishes every public tender through Mercado Publico, and the data is CC0. Licitaciones MCP turns that feed into four free read tools and three paid alert tools: search open tenders by region, buyer, category and amount, see what closes in the next N days, read the full tender detail, and study a procurement market by region.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://licitamcp.com/mcp
serverInfo:    licitaciones-mcp 0.10.2, protocol 2025-06-18
Auth:          None for the free tools (100 calls a day); x-api-key for paid plans
Tools:         7 (4 free, 3 paid)
Registry:      com.licitamcp/licitaciones 0.9.0
Vendor page:   https://licitamcp.com
Listed via:    mcpservers.org servers/19 refill (lastmod 2026-12-27T00:30:17Z)
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-06-18** as **licitaciones-mcp** **0.10.2**, `title: "Licitaciones MCP"`. A keyless `POST tools/list` answered **200** with **7** tools. The public registry record is **com.licitamcp/licitaciones 0.9.0**, older than the version the live server reports.

## The seven tools

| Tool | Required | Plan | What it answers |
|---|---|---|---|
| `search_tenders` | none | Free | Open tenders by keyword, region, buyer, UNSPSC category, amount and dates, open first, ordered by closing date |
| `closing_soon` | none | Free | Open tenders closing in the next N days (default 7) with the same filters |
| `get_tender` | `code` | Free | Full detail for one tender code: items, quantities, UNSPSC codes, deadlines, buyer, official link |
| `market_stats` | none | Free | Tender count and amount grouped by region, buyer or tender type |
| `create_alert` | none | Pro / Business | A daily email alert (08:00 Chile time) with new open tenders matching filters |
| `list_alerts` | none | Pro / Business | Your active alerts |
| `delete_alert` | `id` | Pro / Business | Delete an alert |

## What a call returns

- **`closing_soon`** with `days: 7` returned `country: CL`, **1,353** open tenders. The first row: code **2770-186-LE26**, "ARRIENDO NOTEBOOK E IMPRESORAS PERMISOS DE CIRCULACION VEHICULAR 2027", buyer **I MUNICIPALIDAD DE MAIPU**, **20,000,000 CLP**, closing **2026-12-28T18:00:00Z** (15:00 Chile time), `days_to_close: 2`.
- **`search_tenders`** with keywords `software` and `limit: 5` returned **3,351** matches; the first was again 2770-186-LE26.
- **`market_stats`** grouped by region returned **951** open tenders in Region Metropolitana de Santiago for **736,891,911,035.38 CLP**, then Biobio **331** and **79,409,634,964**, Valparaiso **307** and **14,811,642,694**, La Araucania **278** and **25,137,067,630**, Maule **235** and **19,874,058,092**.
- **`get_tender`** on `2770-186-LE26` returned the full record including the description: rental of **85 notebooks and 65 printers** for the 2027 vehicular circulation permit process, and the Mercado Publico official link.
- **`list_alerts`** without a paid key returned an error saying the daily email alerts are on the Pro or Business plans, with the subscribe URL and the `x-api-key` header instructions; it also stated search stays free.

## Where the answers come from

The vendor states the source is Direccion ChileCompra (Mercado Publico) via its OCDS open data API, licensed **CC0**, refreshed every few minutes, and that Licitaciones MCP is an independent service not affiliated with ChileCompra. Tender closing times are returned in both UTC and Chile local time. Plans: Free **US$0** at 100 calls a day, Pro **US$19/month** (2,000 calls, 5 alerts), Business **US$49/month** (10,000 calls, 20 alerts). Coverage today is Chile; more Spanish-speaking Latin American countries are planned.

## Why this earns its place

The catalog carried [BidSkim MCP](/hermes/mcp/servers/external/bidskim-mcp/) for UK tenders, [tenderkit](/hermes/mcp/servers/external/tenderkit/) for Polish awards, [Alsaba Cloud MCP: Saudi Tender Math, Capped by Law](/hermes/mcp/servers/external/alsaba-cloud-mcp/) and [Basho MCP: Canadian Tenders, Permits and Lobbying](/hermes/mcp/servers/external/basho-intel-mcp/), but nothing over Chile's Mercado Publico. For a supplier, exporter or agency selling into Chile, the market is one of the larger public procurement feeds in Latin America and this is the first keyless surface over it.

## Recorded defects and caveats

- **Paid tools refuse keylessly.** `list_alerts` returned an `isError` message about Pro or Business plans rather than an empty list; the four read tools answered free.
- **Registry version lags.** The registry holds 0.9.0 while the live server reports 0.10.2.
- **Coverage is Chile only.** The vendor says more Latin American countries are planned.
- **Titles and descriptions are Spanish.** The server does not translate; an assistant can.
- **Always verify on the official portal.** The vendor says to check the official tender documents before bidding.
- **Free allowance is per address.** The vendor states 100 calls a day on the Free plan.

## FAQ

### Do I need an API key to search tenders?

No. `initialize`, `tools/list`, `search_tenders`, `closing_soon`, `get_tender` and `market_stats` answered keyless on 2026-12-27; a paid key is only needed for email alerts.

### How many tenders are open today?

`closing_soon` with 7 days returned 1,353 open tenders on 2026-12-27; the tool default window is 7 days.

### Can I read the tender documents?

`get_tender` returns the tender record: items, quantities, UNSPSC codes, deadlines, buyer and the official Mercado Publico link, plus the description text.

### Is the data free to reuse?

Yes. The vendor states the data is Direccion ChileCompra (Mercado Publico) OCDS open data, licensed CC0.

## Related guides

- [BidSkim MCP - UK Tenders and Procurement Intelligence](/hermes/mcp/servers/external/bidskim-mcp/)
- [Alsaba Cloud MCP: Saudi Tender Math, Capped by Law](/hermes/mcp/servers/external/alsaba-cloud-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
