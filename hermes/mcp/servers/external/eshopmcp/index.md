---
title: "eshopMCP - 1,262 Czech Store Items an Agent Can Search"
description: "A keyless Czech commerce hive: 17 tools search live CZK prices, store policies and services across 1,262 member store items."
category: "Commerce & E-Commerce"
stars: "n/a (hosted; free, no account, no key)"
added: 2026-12-02
source: "The chatmcp/mcpso queue filing #8654 (2026-12-02T11:56Z); keyless initialize and tools/list on https://eshopmcp.com/mcp; four full tools/call responses (ul_firmy, ul_najdi, ul_zeptej_se, ul_pravidla_obchodu); the official MCP registry records com.eshopmcp/eshopmcp 1.3.0 to 1.5.0; and the vendor pages https://eshopmcp.com and https://eshopmcp.com/ai"
relevance: "★★"
tags: [mcp, discovery, sweep, midday, commerce, czechia, product-search, store-policies, keyless, smb]
last_updated: "2026-12-02"
---

# eshopMCP

**Most commerce servers in this catalog connect you to one store you already own, or aggregate prices from merchant feeds you cannot inspect. eshopMCP is a membership hive: 1,262 items across Czech shops and service firms, searched in one call, with the store's own policy page and contact details attached.**

That is a different job from [Edwin](/hermes/mcp/servers/external/edwin-mcp/), which reads merchant feeds for price comparison, and from [Laplace](/hermes/mcp/servers/external/laplace-mcp/), which analyses one Korean marketplace from the outside. Here the unit is the member business: what it sells, what it charges today, what it charges for shipping, and how to reach it.

```
Server type:   remote Streamable HTTP, 17 tools, keyless
Endpoint:      https://eshopmcp.com/mcp
Auth:          none
Server:        eshopmcp 1.5.0 on protocol 2025-06-18
Registry:      com.eshopmcp/eshopmcp 1.3.0, 1.4.0, 1.5.0 (1.5.0 latest, remote https://eshopmcp.com/mcp)
Language:      Czech (tool names, arguments and answers)
Items in hive: 1,262, per the server's own count
Refresh:       product feeds hourly, per the answer footer (2.12. 17:14 stamp on every source)
```

## What answered without a credential

A keyless `initialize` returned **200** naming the server `eshopmcp`, title `eshopmcp - úl českých obchodů`, version **1.5.0** on protocol **2025-06-18**. The version matches the registry's `isLatest` record exactly, which is unusual enough in this catalog to state plainly.

A keyless `tools/list` returned **17 tools**, and they divide into four groups rather than one flat shelf:

| Group | Tools | What they do |
|---|---|---|
| Hive search | `ul_najdi`, `ul_hledej`, `ul_detail`, `ul_sluzby`, `ul_firmy` | Free-text search across products, services, guides and contacts; catalogue-only search with price and stock filters; item detail by id; the member list with field, type and data freshness |
| Advice and policy | `ul_zeptej_se`, `ul_pravidla_obchodu` | "Who in the hive can help with X" in plain words, and one company's shipping, payment, returns, e-mail, phone and address |
| Basket | `ul_nakupni_seznam` | Groups chosen item ids by store with quantities and a per-store subtotal, and places no order |
| Seller and protocol | `ul_jak_se_pridat`, `ul_pripojit_obchod`, `eshop_co_dostanu`, `eshop_stahnout`, `eshop_navod_pro_clauda`, `eshop_verze`, `search_catalog`, `lookup_catalog`, `get_product` | How a store joins, connecting a store by feed or IČO, the free store template package, and three Universal Commerce Protocol catalogue tools |

## The calls, driven

Four read tools answered, and every number below is the server's own output.

**`ul_firmy`** listed the hive at **1,262 items total**. Painto, a painter's and builder's tool shop in Znojmo, carries **1,148** of them, **739** available at the time of the call, with its source named as the shop's own product feed in ChatGPT format. Diochi, a herbal products brand, carries **55** and states that its feed's stock data is not fresh, so availability is deliberately withheld for that member. The distinction matters: the server reports data freshness per member rather than assuming all feeds are equal.

**`ul_najdi` with `dotaz: "váleček"`** returned **284 results**, of which three were shown:

```
1. ROTADUL malířský váleček 18 cm, Painto, 77 Kč s DPH, skladem   (id painto-1)
2. ROTADUL malířský váleček 25 cm, Painto, 101 Kč s DPH, skladem  (id painto-2)
3. PAINTEX malířský váleček 18 cm, Painto, 58 Kč s DPH, skladem   (id painto-3)
```

Each result carries the store's product URL, an id, the price in CZK including VAT and the stock state, with the footer naming each member's own data stamp (all four read `2. 12. 17:14`, with hourly refresh stated).

**`ul_zeptej_se` with `text: "chci zhubnout"`** resolved a need rather than a product: it returned a nutritional therapist in České Budějovice with her website, her in-hive page, a first consultation at **1,600 Kč** for 90 minutes and a follow-up at **900 Kč** for 45 minutes, plus a disclaimer that this is not treatment or medical advice. That is the service half of the hive working, and it is the half no price aggregator carries.

**`ul_pravidla_obchodu` with `obchod: "painto"`** returned the full trading terms: DPD and PPL at **150 Kč**, free above **5,000 Kč**, free pickup at the Znojmo shop, dispatch within two business days, card, Apple Pay, Google Pay, bank transfer, QR payment and cash in store, invoices only for approved business customers, no cash on delivery, a 14-day withdrawal with return costs on the buyer, and a quoted clause from the shop's own terms: goods are delivered exclusively within the Czech Republic unless agreed otherwise. The answer also states its source rather than asserting the policy itself.

## What it will not do

Three limits were measured, not inferred.

A search for `kolo` (bike) returned **zero results** and an instruction not to invent another company or product, naming the coverage tool instead. A hive of 1,262 items covers its members, not the Czech market, and a missing term is answered honestly rather than filled with a competitor.

The basket tool builds a shopping list and states that it places no order. Ordering, payment and delivery stay with the member store, so an agent can research and assemble, but cannot transact.

The three Universal Commerce Protocol tools (`search_catalog`, `lookup_catalog`, `get_product`) answered **200** to a protocol-shaped request with **no content block** on the argument form tried here, so they were not driven to a result and this entry does not claim their behaviour. The seller tools (`ul_pripojit_obchod`, `eshop_stahnout`) open registration and consent flows, so they were not exercised either.

## FAQ

### What does eshopMCP cover?

Czech online shops and service firms that have joined the hive: 1,262 items at the time of this pass, spanning goods with live prices and stock, services with their own price lists, and each member's public policy page and contacts. It is not a crawler of the Czech web; coverage is membership.

### Does an agent need a credential?

No. `initialize`, `tools/list` and all four read tools answered without a key or an account. The seller and registration tools are the only write-intent surfaces, and they are the seller's flow, not the buyer's.

### How fresh are the prices?

The server stamps each member's data in the answer footer and reports hourly feed refresh for the members read here. It also withholds stock for a member whose feed is not fresh, which is a better behaviour than a stale number presented as current.

### Can it be used for cross-border sourcing?

Not from this server. The member terms read here ship within the Czech Republic only, and the catalogue prices are in CZK including VAT. Treat it as a domestic Czech commerce surface.

## See also

- [Edwin MCP](/hermes/mcp/servers/external/edwin-mcp/), shopping prices assembled from merchant feeds
- [Laplace MCP](/hermes/mcp/servers/external/laplace-mcp/), Korean ecommerce analytics in chat
- [Bizabee MCP](/hermes/mcp/servers/external/bizabee-mcp/), a landing page generated from one sentence
