---
title: "Pulsix Intelligence - US Property Answers for Insurance"
description: "Ten core tools and 97 across seven toolsets that answer property questions for insurers, lenders and CRE teams, with a free preview before any paid call."
category: "Data & Analytics"
stars: "n/a (hosted, free tools keyless, priced tools preview first)"
added: 2026-12-05
source: "https://mcp.pulsixai.io/mcp probed on 2026-12-05 at 11:30 MST with a keyless initialize, tools/list, and calls to coverage_check, resolve_place, property_snapshot, property_dossier, quote, find_workflow, source_provenance and account_status; https://mcp.pulsixai.io/.well-known/mcp/server-card.json read the same hour; https://mcp.pulsixai.io/llms-full.txt (62,673 bytes) for the toolset counts and prices; official registry io.pulsixai/intelligence 0.1.0; mcpservers.org listing pulsix-intelligence-mcp"
relevance: "★★★"
tags: [mcp, discovery, sweep, midday, property, insurance, underwriting, commercial-real-estate, cre, cmbs, flood, hail, contractor, remote-mcp, metered]
last_updated: "2026-12-05"
---

# Pulsix Intelligence

**An insurer, a lender and a roofing contractor ask three different questions about the same building, and this server answers all three from public records with the publisher behind every number: FEMA flood zones over the lot, radar hail since October 2020, a roof age band, construction and occupancy facts, the debt on the property and when it matures, and the banks concentrated in commercial real estate nearby.**

The catalog already held property-record servers. [Hercules](/hermes/mcp/servers/external/hercules-property-mcp/) returns a parcel record, [West Kite](/hermes/mcp/servers/external/west-kite-mcp/) and [Korzy](/hermes/mcp/servers/external/korzy-mcp/) cover owner and parcel lookups, and [Realtypad](/hermes/mcp/servers/external/realtypad-mcp/) covers listing work. None of them answer the question that decides whether a property is insurable or financeable, and none of them meter per answer. Pulsix does both: free discovery and property snapshots without a credential, then priced workflows that return a free preview and charge only when the answer exists.

```
Server type:   Remote, Streamable HTTP, protocol 2025-06-18
Endpoint:      https://mcp.pulsixai.io/mcp
Auth:          none for the core tools (10 calls a minute, 100 a day);
               Authorization: Bearer <Pulsix API key> for the priced tools
Server card:   /.well-known/mcp/server-card.json answers 200
Registry:      io.pulsixai/intelligence 0.1.0
Operator:      Zebrix Group Inc.
Toolsets:      core 10, insurance 22, CRE 25, contractor 19, capital 12,
               site selection 5, monitoring 4
Pricing:       1 credit = $0.01; every price published per tool
```

## The handshake, measured

A keyless `initialize` answered **200** in plain JSON as `{"name": "pulsix-intel", "title": "Pulsix Intelligence", "version": "0.1.0"}` on protocol **2025-06-18**, and no session header was issued. A keyless `tools/list` answered **200** with **10** tools in a **95,329-byte** body, each with a full input schema. The server card answered **200** as `io.pulsixai/intelligence` **0.1.0**, declaring `streamable-http` as the remote type and three authentication modes: anonymous for the free tools, `Bearer <key>` for the priced ones, and an OAuth resource-metadata pointer. The official registry carries the same name at the same version, so the declared surface and the served surface agree.

The endpoint loads the ten core tools by default. The full catalog is larger: the publisher's `llms-full.txt` declares **22** insurance tools, **25** commercial-real-estate tools, **19** contractor tools, **12** capital-markets tools, **5** site-selection tools and **4** monitoring tools beside the core set, selectable with `?toolsets=` on the endpoint. Only the core set was measured this pass.

## The ten core tools

| Tool | Arguments | What comes back |
|---|---|---|
| `find_workflow` | `query` | the workflows that match a plain-language question, each with the question it answers, its price and whether it is available |
| `run_workflow` | `name`, plus the workflow's own arguments | runs any workflow; the dispatcher itself is free and the workflow's price applies |
| `resolve_place` | `place` object: `address`, or `property_id`, or `apn` with `county`, or `lat` with `lng` | the matched address with a confidence, and the property id and parcel number |
| `quote` | `tool`, and the arguments you would send | credits and dollars for a full call, without running it |
| `coverage_check` | `state`, or `county` | counties served with a property count each, and whether building permits are held |
| `source_provenance` | `source_id`, `dataset` or `q` | the publisher, the URL, the licence and the delivery method behind a dataset |
| `account_status` | none | plan, caps, credits used this month, the ten most recent calls |
| `property_snapshot` | `place` | type, size, year built, owner of record, flood zone, and hail and permit headlines |
| `property_photo` | `place`, optional `year` | an aerial photo link with the lot outlined, valid one hour; 5 credits |
| `property_dossier` | `place` | sales, assessments, permits, zoning, loans, historic status, affordable-housing programs; preview free, full 40 credits |

## What was driven

**Texas, counted rather than claimed.** `coverage_check` on `TX` returned **253** counties and **13,349,440** properties, with building permits held in **17** of the 253. The same tool on `DC` returned **1** county and **221,667** properties with permits held. Both calls were free and took the anonymous allowance.

**One office building, read from the record.** `resolve_place` on *1201 Fannin St, Houston, TX* returned a match at confidence **0.98**. `property_snapshot` then returned the full line: **1201 FANNIN ST, HOUSTON, TX 77002**, an office building of **651,717 sq ft** built **2006**, owner of record **BIII GSTREET LLC**, flood zone **X** (minimal), radar-estimated hail of an inch or more on **2** days since October 2020 with the largest at **1.15 in** on **2024-05-28**, parcel **0012610000009** in Harris County, and coordinates `[-95.364241, 29.753786]`. Free, no key.

**The dossier is a preview with the counts in it.** `property_dossier` on the same address returned **1** sale, **6** assessments, **100** permits and **2** loans in public CMBS and HUD records, then stated that **12** items were unavailable and listed them in a `missing` field rather than returning blanks. The full record costs **40** credits, and the response carries a payment link that the server states a person has to open in a browser because the card form cannot be filled by an agent.

**The price of an underwriting packet, before buying it.** `quote` on `flood_underwriting_packet` returned **200 credits ($2.00)**, with the condition attached: charged only when the run returns an answer, and no answer, a refusal, an error or an uncovered place costs nothing. The same tool prices `insurance_market_context` at **100**, `hail_exposure_history` at **75**, `wildfire_exposure` at **150**, `area_loss_statistics` at **50** and `portfolio_hazard_accumulation` at **15 per location**.

**Discovery by question.** `find_workflow` on *insurance exposure for a property in Harris County, flood risk* returned **8** matching workflows, all available, each with its price: the flood packet, market context, portfolio accumulation, wildfire, hail history, area loss statistics, the free property snapshot and an environmental liability screen.

**Who publishes the flood data.** `source_provenance` on `flood zone` returned **FEMA's National Flood Hazard Layer**, with the publisher's URL, an open licence whose own text says most FEMA material is free of copyright and may be redistributed, `bulk-file` as the delivery method and all states as the coverage.

**What an anonymous caller gets.** `account_status` returned plan `anonymous` with the boundary stated in the response: free tools at **10 calls a minute and 100 a day**, priced tools return previews only, and a key is available at the connect page.

## Three behaviours worth recording

**The meter is honest about failure.** The server charges for priced workflows only when an answer returns, and the `quote` response says so in the same field that carries the price. A budget guard can be built on `quote` plus `max_credits` without estimating.

**`find_workflow` is the intended entry point.** The tool descriptions instruct a client to call it first with the user's own words, which keeps the 97-tool surface behind one router rather than 97 choices in a tool list.

**The place argument is an object, not a string.** `property_snapshot` called with a plain address string returned a validation error naming the expected `Place` object. The schema is correct and documented, but a client that serialises an address as text will fail on the first call.

## Measured misses and defects

**One address resolved and one did not.** `resolve_place` on *1 Hacker Way, Menlo Park, CA* returned `no_answer` with the server's own wording that the supplier holds no property at that address in its published coverage, while the Texas address resolved in the same pass. Coverage is per county and per dataset, so the response to a miss is a stated absence rather than an empty record.

**`source_provenance` rejects an unknown argument.** Called with `state: "TX"` it returned status `error` and the instruction *Give a source_id, dataset or q*. The tool expects one of its own three inputs, and a client that passes a place-shaped argument gets an error rather than a guess.

**Area figures are deliberately not address figures.** The flood packet's insurance statistics describe the county, tract or ZIP, the crime tool describes the agency's whole jurisdiction and publishes no incident-level data for Texas, and the roof and risk tools describe derived bands and a labelled model output. The tool descriptions say this in every case, and a client should carry the caveat with the number.

## Limits recorded

- **The full priced results were not run.** Doing so needs a payment a person has to complete, which sits outside a sweep. What was measured is the free tier, the quote path, the preview path and the server's own declaration of each paid workflow.
- **Coverage is county by county.** Texas reads 253 counties of 254 and permits in 17 of them; DC reads as one county. `coverage_check` is the tool that answers this per state or county before a paid call.
- **Radar hail is an estimate from October 2020 on**, and the publisher says a ground report within two miles can make hail possible when radar shows none. It is a screen, not a damage finding.
- **Not an appraisal, not a zoning determination, not an underwriting decision.** The risk score is a labelled model output with documented weights, and the flood packet is described by the server as a screen.
- **The free allowance is per address.** 10 calls a minute and 100 a day for anonymous callers, enforced by the server, not by the catalog.

## Connect it

```
claude mcp add --transport http pulsix https://mcp.pulsixai.io/mcp
```

Or in a JSON client:

```json
{
  "mcpServers": {
    "pulsix": {
      "type": "http",
      "url": "https://mcp.pulsixai.io/mcp"
    }
  }
}
```

The block above works without a key for the ten core tools. Add `"headers": {"Authorization": "Bearer <key>"}` to run the priced workflows after a `quote` and a payment.

**See also:** [Hercules Property MCP](/hermes/mcp/servers/external/hercules-property-mcp/), [West Kite MCP](/hermes/mcp/servers/external/west-kite-mcp/), [Korzy MCP](/hermes/mcp/servers/external/korzy-mcp/), [Realtypad MCP](/hermes/mcp/servers/external/realtypad-mcp/)
