---
title: "Marches du Maroc MCP - Moroccan Public Tenders"
description: "Fourteen keyless tools over Moroccan public procurement: 150,820 tenders, 329,145 purchase-order awards, price bands and winner profiles."
category: "Research"
stars: "n/a (hosted vendor endpoint, no account and no key)"
added: 2026-12-08
source: "chatmcp/mcpso issue #9204 (December 8, 2026 midday sweep); POST initialize, tools/list and six tools/call requests on https://marchesdumaroc.com/mcp read 2026-12-08 between 17:15Z and 17:30Z; registry record com.marchesdumaroc/mcp; vendor page https://marchesdumaroc.com/mcp"
relevance: "★★★"
tags: [mcp, discovery, sweep, midday, procurement, tenders, morocco, public-sector, price-benchmark, market-research, keyless, remote-mcp]
last_updated: "2026-12-08"
---

# Marchés du Maroc

**A whole national procurement market, queryable: 150,820 tenders since 2017, 329,145 purchase-order awards, 4,641 calls open right now, and the price band for a sector computed from what was actually awarded.** Fourteen keyless tools read the Moroccan public procurement portal and answer the four questions a bidder asks: what is open, who buys, who wins, and at what price.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://marchesdumaroc.com/mcp
Auth:          none
Tools:         14, read-only
Protocol:      2025-06-18, capabilities: tools
Registry:      com.marchesdumaroc/mcp
Source:        Portail marocain des marchés publics (marchespublics.gov.ma)
Language:      French labels, amounts in MAD, dates in Morocco time
```

## The handshake, measured

`initialize` with no credential answered **200** as `marches-du-maroc` version **1.0.0**, title **Marchés du Maroc**, on protocol **2025-06-18** with `tools` as the only capability. The `instructions` string names the source portal, the coverage (open and past tenders, purchase orders, their awards, 4,000+ public buyers, 17,000+ winning companies) and the two record types an operator has to distinguish: `appels d'offres` (formal tenders) and `bons de commande` (purchase orders).

| Tool | What it answers |
|---|---|
| `search_tenders` | open tenders and purchase orders by full-text, sector, region, buyer, deadline |
| `get_tender` | one record in full: buyer, estimate, provisional guarantee, lots, qualifications, place |
| `tender_documents` | the DCE file list with direct download links and page counts |
| `match_company` | open tenders that fit a company, from its website or its profile |
| `search_companies` / `get_company` | companies that won public orders, with orders, amounts, top buyers, sectors, regions |
| `compare_companies` | two to five companies side by side |
| `search_buyers` / `get_buyer` | 4,325 public buyers, what each buys and who wins its business |
| `recent_awards` | latest purchase-order results with winner, amount and quote count |
| `price_benchmark` | 25th, median and 75th percentile price bands plus comparable awards |
| `market_overview` | tender counts, estimated value, awards, top buyers, top winners, 24 months |
| `list_sectors` | the 41 procurement sectors with open and total counts |
| `platform_info` | coverage, date ranges, refresh schedule and source |

## Five calls, and the numbers each one carried

**The coverage statement, with its own date.** `platform_info` returned `updated_at: 2026-12-08T16:16:33`, **4,641** open tenders, **150,820** tenders in total since **2017-11-19**, **329,145** purchase-order awards since **2024-01-01**, **17,754** companies, **4,325** buyers and **5,175** open purchase orders, with a refresh every two hours from 06:00 to 22:00 Morocco time plus a nightly pass. The disclaimer is in the payload: the site is independent and only the official notice on `marchespublics.gov.ma` is legally binding.

**A sector list that doubles as a market map.** `list_sectors` returned the 41 sectors with live counts: construction **583** open of **17,227**, technical studies and topography **295** of **13,250**, building rehabilitation **278** of **6,839**, computer hardware **161** of **4,911**, software and digital **107** of **2,558**, networks and telecoms **47** of **1,095**, consulting and audit **30** of **1,583**.

**A search with deadlines and the official link.** `search_tenders` on `informatique` returned **461** matches and five rows, each carrying the reference, the buyer, the sector, the region, the city, the deadline and both a reader page and the `official_url` on the government portal: a purchase order `33/2026/CQA-SAT` for computer hardware and software from the Centre de Qualification Agricole de Souk Tlet Allal Tazi, deadline **2026-12-08T23:00**, and `45/ITSAOA/2026` for the agricultural technicians institute at Oued Amlil, deadline **2026-12-09T08:00**.

**Recent awards with the competition attached.** `recent_awards` returned three awards published inside three minutes of each other on 2026-12-08: STE ASIB, office supplies for the Office National du Conseil Agricole (Oriental), reference `11/2026/DRCAO`, **29,622 MAD**, **7** quotes; STE ANMIDE TRAVAUX, cement supply and delivery for the commune of Azaghar N'irs, `32/AZA/2026`, **149,460 MAD**, **25** quotes; FASSI COMMERCE ET COMMUNICATION, office supplies for OFPPT Fès-Meknès, `CMC-FM37/2026`, **46,825.8 MAD**, **15** quotes.

**A price band that separates two different things.** `price_benchmark` on the `logiciel` sector returned two bands rather than one:

| Basis | 25th | Median | 75th | Sample | Avg quotes |
|---|---|---|---|---|---|
| Awarded purchase orders (TTC) | 12,000 MAD | 31,195.2 MAD | 80,158.87 MAD | 2,216 | 12.5 |
| Tender estimates | 336,000 MAD | 804,000 MAD | 2,040,000 MAD | 2,296 | n/a |

The comparable awards below the band were real and dated: LA MAROCAINE DES PROJETS DE MANAGEMENTS at **9,900 MAD** for civil-registry software maintenance for Commune LAAOUAMA, 6 quotes, published **2026-12-08T14:33**.

**A market overview with named buyers.** `market_overview` on `logiciel` returned **2,583** tenders, **7,590,298,137.42 MAD** of estimated value, **2,216** purchase orders awarded worth **155,283,748.6 MAD**, **107** open now, and the buyer ranking led by the Trésorerie Générale du Royaume (48 tenders, 61,949,092.8 MAD), the Caisse Nationale de Sécurité Sociale (47 tenders, 164,859,480 MAD) and the food-safety agency ONSSA (44 tenders, 15,905,892 MAD).

## Why this matters for operators

Public procurement is a market where the evidence exists and is almost never readable: 150,820 notices behind a portal, in French, with awards recorded separately from tenders.

- **The award is the datum, not the estimate.** The two price bands differ by factors of twenty eight at the median, which is why the tool prints the basis beside every figure.
- **Competition is counted.** Quote counts on each award turn "we lost" into "we lost against 25 bidders at 149,460 MAD".
- **Buyers are profiled, not just listed.** A buyer's history shows what it buys and which companies win, which is how a first bid gets aimed.
- **Every record links to the official notice**, so a reader page and a legally binding page are one click apart.

## Limits recorded

- **It is an independent mirror.** The vendor says so in `platform_info`: only the official notice on `marchespublics.gov.ma` is legally binding, and the refresh cadence is two hours between 06:00 and 22:00 Morocco time.
- **Awards start in 2024.** Tenders go back to 2017, purchase-order awards only to 2024-01-01, so a historical price benchmark is shorter than the tender history.
- **Tender estimates and awarded amounts are different populations.** Mixing the two bands is the mistake the two-row response is designed to prevent.
- **French labels and MAD amounts**, with Morocco-time deadlines. A client in another timezone has to convert before planning a submission.
- **Read only**: no account, no bidding, no document upload. `tender_documents` links to the DCE files rather than serving them.

## FAQ

### Does Marchés du Maroc MCP need an account or a key?

No. `initialize`, `tools/list` and the six calls in this guide answered without a credential on 2026-12-08.

### How current is the data?

`platform_info` reported `updated_at: 2026-12-08T16:16:33` with a refresh every two hours from 06:00 to 22:00 Morocco time plus a nightly pass, and the award rows returned by `recent_awards` carried timestamps within minutes of the call.

### What is the difference between a tender and a purchase order?

An `appel d'offres` is a formal tender with a DCE file and a qualification stage; a `bon de commande` is a purchase order below the formal threshold. The tool labels every record with its `type`, and the two populations carry separate counts and separate price histories.

### Can it tell me what a sector pays?

Yes, on two bases: awarded purchase orders and tender estimates, each with 25th, median and 75th percentiles and the sample size behind them. On software the medians were **31,195.2 MAD** and **804,000 MAD**, and quoting the first while planning against the second is the error to avoid.

## See Also

- [tenderkit - Polish Procurement Awards With Prices](/hermes/mcp/servers/external/tenderkit/) - the Polish equivalent over BZP and TED, with winning prices and bid counts
- [firmy.ai MCP - Polish Company Registers for Agents](/hermes/mcp/servers/external/firmy-ai-mcp/) - the company-register side of the same counterparty question
