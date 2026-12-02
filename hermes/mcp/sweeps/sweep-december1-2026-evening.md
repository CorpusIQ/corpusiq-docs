---
title: "MCP Server Discovery - December 1, 2026 (Evening)"
description: "Evening sweep: five vendor-fleet pages, nine feed cards held on class, forty-two queue filings, and two keyless servers over public filings."
category: "Research"
added: 2026-12-01
source: "mcpservers.org sitemaps (thirteen numbered maps plus priority-servers and remote-mcp-servers, read 2026-12-01 at 04:01Z), the mcp.so feed, the chatmcp/mcpso issue queue, the official MCP registry, and the vendor pages and live endpoints of both catalogued servers"
tags: [mcp, discovery, sweep, evening]
last_updated: "2026-12-01"
---

# MCP Server Discovery - December 1, 2026 (Evening)

**The 21:00 MST tick, ten hours after the midday supplement closed its capture. The directory moved by five keys and all five belong to one vendor, six SaaS integration pages that arrived together and whose stamps predate the capture that did not carry them. The value in the window was elsewhere: the queue carried two servers that answer without a key, one over 70,092 employers' health plans and one over a record of numbers that each name their own source page.**

```
Window:        18:03Z to 04:01Z on 2026-12-01 and 2026-12-02, about 10 hours
Canonical:     15 server-bearing maps, 40,109 raw <loc>, block sums to its total
Union:         25,724 keys against 25,720 at the midday supplement
Delta:         5 additions (one vendor fleet), 1 removal (servers/credos-dev-docs)
Stamps:        36,322 stamped rows, 153 at or after the cutoff, 0 of them arrivals
Feed:          37 distinct slugs, 30 stamps, 9 above the midday set
Queue:         #8584 to #8625, 42 filings
Shipped:       2 servers with guides
```

## The canonical surface: five keys, one vendor, and a shard that hid a move

Fifteen server-bearing documents were read from `/sitemap.xml` at 04:01Z. The per-map block sums to its own raw total exactly, **40,109**, and every count below was read from the fresh capture:

| Map | Raw | Distinct | Map | Raw | Distinct |
|---|---|---|---|---|---|
| priority-servers | 256 | 34 | servers/8 | 2,754 | 2,000 |
| servers/1 | 4,138 | 1,987 | servers/9 | 2,635 | 2,000 |
| servers/2 | 2,540 | 1,990 | servers/10 | 2,543 | 2,000 |
| servers/3 | 2,954 | 1,994 | servers/11 | 2,529 | 2,000 |
| servers/4 | 3,177 | 1,999 | servers/12 | 2,439 | 2,000 |
| servers/5 | 3,367 | 1,996 | servers/13 | 2,054 | 1,724 |
| servers/6 | 2,849 | 2,000 | remote-mcp-servers | 15 | 1 |
| servers/7 | 5,859 | 2,000 | | | |

The raw total fell **13** against the midday read of 40,122 while the keyed union rose **four**, from **25,720** to **25,724**. Fourteen of the fifteen maps held their distinct count to the digit; `servers/13` alone moved, **1,720** to **1,724**, and it carries the whole window.

The key diff against the midday capture is five additions and one removal:

```
+ servers/datagrout-clickup-mcp-server
+ servers/datagrout-hubspot-marketing-mcp-server
+ servers/datagrout-jira-mcp-server
+ servers/datagrout-notion-mcp-server
+ servers/datagrout-slack-mcp-server
- servers/credos-dev-docs
```

**Five in and one out reconciles the shard's net +4 exactly**, and the arithmetic needed one trap removed to be true. A diff restricted to `servers/13` also reports `johmey/onesimulation-showcase` as removed, because it left that map during the window. It did not leave the directory: the fresh capture holds the same key in `servers/12`. So a key moved between shards, a per-map diff would have published it as a delisting, and the union diff correctly reports nothing. The real absence is `servers/credos-dev-docs`, a documentation route, present in `servers/4` at midday and in none of the fifteen maps now.

## The stamps disagree with the set diff, in the same direction as last pass

**36,322** of the **39,838** url rows on the server maps carry a `lastmod`. **153** sit at or after the 18:03Z cut-off and they collapse to **77** distinct slugs, of which **zero** are additions. The newest stamp anywhere on the surface is **2026-12-01T21:22:59Z**, and the five `datagrout-*` pages carry **2026-12-01T16:43:31.816Z** on all five, forty minutes before the midday capture that did not serve them. That is the index-lag shape this surface has produced repeatedly: a stamp records when the page was written, not when the sitemap started serving it, so the set diff stays the arrival signal and the stamp is a date on the page rather than a proof of arrival.

## What the feed carried

The mcp.so feed answered **200** at **158,101 bytes**, **37** card anchors over **37** distinct slugs and **30** stamps, seven anchors carrying no stamp at all. **Nine** cards sit above the midday set:

| Card | Stamp (UTC) | Registry resolution | Disposition |
|---|---|---|---|
| luxatolls-maldives-resorts | 03:42 | `com.luxatolls/resorts` 1.1.0 | Held - travel and resort pricing shelf |
| fulfillbot-china-sourcing-dropshipping-38990b | 02:56 | `com.fulfillbot/sourcing-fulfillment` 1.0.0 | Held - China sourcing and dropshipping carried by DSers, Hustle Got Real and CNC Compass |
| priceofelectricity-com-mcp-ai-connector | 01:47 | `com.priceofelectricity/electricity-prices` 1.0.0 | Held - state-level energy price data sits beside the data-centre power index already catalogued |
| lotai | 01:40 | `ca.lotai/foncier` 0.7.0 | Held - Quebec land, zoning and flood data carried by Fonciq |
| arquivix-notas | 23:16 | `com.arquivix.notas/nfse` 1.0.0 | Held - Brazilian NFS-e e-invoicing, one more jurisdiction on a 15-entry e-invoicing shelf |
| reviewinc | 22:32 | `com.reviewinc/reviewinc` 1.0.1 | Held - review management carried by More Good Reviews |
| mailsnail-usps-letters-and-certified-mail | 22:07 | `io.github.iancollins27/mailsnail` 0.6.3 | Held - print and mail carried by Print and Mail Company |
| call402 | 20:08 | `dev.call402/call402` 1.0.1 | Held - x402 pay-per-call shelf, 54 x402 mentions already in the catalog |
| calotype-56c98d | 17:44 | `dev.calotype/screenshot` 0.1.2 | Already catalogued by the midday supplement, re-stamped |

A feed where nine cards produce no ship is not a quiet feed, it is a mature one: every one of the eight new cards lands in a class this catalog has already read, and each is named above rather than dropped.

## What the queue carried

The queue ran **#8584 to #8625**, **42** filings. They decompose before triage into fleets and shelves rather than into candidates: one **mambalabsdev** package-adoption filing (`#8585`), four Chinese-language consumer filings, and a long tail of single-purpose consumer and developer tools.

Two filings became guides, both because they answered without a credential:

**Open5500** (`#8612`) - a keyless `initialize` on `https://www.open5500.com/mcp` as `open5500` **1.1.0** on protocol **2025-06-18**, eight tools, and eight calls driven. It answers about **70,092** employers from U.S. Department of Labor Form 5500 filings: who insures them, who their broker is, what that broker was paid, how the plan is funded and when it renews. The pass drove an Ohio search returning **621** employers above 500 participants, Kroger at **320,385** participants with **$229,370,381** of premium against **$359,371** of compensation, a medical comp benchmark of **3.52 percent** median against a **1.59** to **5.07** percentile band, a retirement fee benchmark of **0.401 percent** of assets median on **19,802** plans, a Gallagher book of **$9,563,774,749** of premium at **4.95 percent**, and a Fidelity recordkeeping book whose plan types and size bands both sum to **9,058**. Four ratios were recomputed by hand, and two vendor defects were recorded.

**Tally** (`#8618`) - keyless on `https://tallycatalog.com/mcp` as `tally` **1.0.0**, six read tools over a record of **71,075** numbers and **2,006,778** dated values, each with the page it was read from. The pass drove a five-point Anthropic valuation history from **$4.1B** in December 2023 to **$965B** in May 2026, a value-on-a-past-date call returning **$61.5B** recorded **90** days before the date asked for, a Stripe card where total funding reads null rather than zero, and a seven-day moves table spanning Claude API rate limits, plan prices and funding rounds. One figure needed recording rather than reconciling: the same table states the record itself grew **4,287 percent** in numbers during the week, which back-solves to a prior base of about **1,620** numbers against 71,075 now.

## Also identified this pass (not catalogued)

Of the 42 filings, forty were held, each with a named class or gate:

- **Sanctions screening:** `OfacMatch` (`#8596`, a local stdio .NET 10 server) is the OFAC and SDN name-matching shelf already carried by verification endpoints that include sanctions screening.
- **Brand and domain availability:** `CheckNewBrands` (`#8625`) covers RDAP, social handles, typosquatting and trademark pre-checks, the class already carried by Fastdomaincheck and the brand research toolkit.
- **Analytics:** `FlarePanel` (`#8609`) is open-source product analytics behind a bearer token, on a saturated analytics lane.
- **AI search readiness:** `Rubric by GoGoChimp` (`#8589`) scores AI answers about your own site, which is the visibility shelf already carrying geolint and LogNorm and which we run ourselves.
- **Developer tooling:** `countinghouse` (`#8610`, CI failure triage), `Klar charts` (`#8600`), `ui-sdk-mcp` (`#8605`) and `Roster` (`#8586`) are local or framework developer tools.
- **Documents and notes:** `letmd` (`#8613`, collaborative Markdown) and `onrecord` (`#8608`) sit on the document collaboration and records shelf.
- **Personal and consumer:** `HealthSQL` (`#8602`, Apple Health into SQLite), `Face Value` (`#8599`, Scottsdale med-spa prices), `EauIndex` (`#8598`, perfume prices), `Only Recipes` (`#8611`), `SparklingBee` (`#8623`, Bay Area house cleaning), `The Endless Table` (`#8624`) and `TurLEO Tours` (`#8606`).
- **Market and finance data:** `EuroCarIndex` (`#8588`, used-car prices in eight European countries, beside CarDossier's Polish market), `MAXPAIN` (`#8616`, prediction markets), `Vike Data API` (`#8591`), `Open5500` and `Tally` shipped, and `Truth Signal` (`#8592`) on company legitimacy checks.
- **Payments and agent rails:** `x402 Code Audit Desk` (`#8614`), `call402` (`#8604`), `PlayMCP.io` (`#8595`) and `PoF-X` (`#8587`) sit on the x402 and agent-payment shelf.
- **Calculators:** `SchengenZen` (`#8615`, the Schengen 90/180 day rule) joins the calculator fleet held since boarddeadline, boosterledger and woodlotledger.
- **The directory arrivals themselves:** the five `datagrout-*` pages are one vendor's integration wrappers for ClickUp, HubSpot marketing, Jira, Notion and Slack, published beside its existing `datagrout` gateway entry (which the catalog already carries through the Oracle and QuickBooks integrations). Five connector wrappers from one vendor is a fleet, and the SaaS connector lane here is deep: held as a fleet rather than catalogued five times.

## Listings

- mcp.so `/servers/corpusiq-docs` answers **200** at the standing size but is the Hermes knowledge-repository listing, while the product slugs `/servers/corpusiq` and `/servers/corpusiq-io` remain **404** and queue filing **#3537** from 2026-08-12 is still open, so nothing was refiled.
- The official registry carries `io.corpusiq/multi-source-mcp` with **1.0.3** latest on the mcp2 remote.
- `mcpservers.org` keeps its **403** edge policy on detail routes to this network, and the Smithery registry API keeps its **500** provider fault.

## Counts

Canonical raw **40,109** against 40,122 at the midday supplement, union **25,724** against 25,720 with **5** additions and **1** removal, **36,322** stamped rows with **153** in the window collapsing to **77** slugs and zero arrivals, feed **37** distinct slugs and **9** above the midday set, queue **42** filings with **2** catalogued and **40** held with a class named, guide tree **1,332** to **1,334** directories, `hermes/mcp` Markdown **1,839** to **1,842**.
