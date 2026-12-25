---
title: "Baywick MCP - UK Sold Prices, Budget Search and Estimates"
description: "No-key MCP over England and Wales sold prices: budget ranking across 2,282 postcode districts, resales, and sourced home estimates."
category: "Real Estate"
stars: "n/a (hosted remote Streamable HTTP; no account or API key, free, read-only; documented tier)"
added: 2026-12-25
source: "chatmcp/mcpso issue #10689 (2026-12-25T09:25:40Z); the vendor documentation https://www.baywick.co.uk/developers/mcp/, the postcode sales dataset page https://www.baywick.co.uk/research/postcode-sales/ and the homepage read 2026-12-25 between 10:02Z and 10:04Z; a POST initialize to https://www.baywick.co.uk/mcp/ answered Cloudflare's managed challenge (HTTP 403) both raw and in a real browser after 16 seconds, so the handshake was not measured; official registry uk.co.baywick.www/property-market 1.0.0"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, real-estate, uk, sold-prices, postcode, land-registry, property, keyless]
last_updated: "2026-12-25"
---

# Baywick Property Market MCP

**"What did this house sell for, and what does £600,000 buy in these three postcode districts?" is a question an operator asks about a shop, an office, a rental or a home. Baywick answers it from HM Land Registry sold price records for England and Wales, and this MCP server puts eight read-only tools on it with no account and no key.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://www.baywick.co.uk/mcp/
Auth:          None (no account or API key; read-only, free)
Tools:         8 (documented by the vendor)
Registry:      uk.co.baywick.www/property-market 1.0.0
Documentation: https://www.baywick.co.uk/developers/mcp/
Dataset page:  https://www.baywick.co.uk/research/postcode-sales/
Listed via:    chatmcp/mcpso issue #10689 (2026-12-25T09:25:40Z)
```

## The probe, measured

**Documented tier.** A `POST initialize` to `https://www.baywick.co.uk/mcp/` answered **HTTP 403** with Cloudflare's managed challenge ("Just a moment...", `cf_chl` page) from the sweep host; a real browser stayed on the same challenge after 16 seconds. The handshake therefore was **not measured** from here, and the eight tools below are the vendor's own documentation list, not a `tools/list` response. The endpoint and the no-account contract are stated on the vendor's documentation page, and the registry record `uk.co.baywick.www/property-market` **1.0.0** answered in the official registry the same hour.

## The eight tools

| Tool | What the vendor says it does |
|---|---|
| `get_coverage` | Check where each tool works and which report facts are available |
| `find_districts_by_budget` | Rank postcode districts in England and Wales by sales within a budget |
| `compare_postcode_districts` | Compare sold prices, volumes and the gap between home types |
| `compare_resales` | Check South London resales below their previous price |
| `what_changed` | Repeat a budget search using a newer release |
| `find_home` | Find a home's Baywick page from its address or postcode |
| `explain_home_estimate` | Read the estimate and sourced property and area facts shown on the Baywick report |
| `compare_viewings` | Compare two to four reports and get viewing questions based on their evidence |

The documentation adds a contract worth knowing before use: home tools return a summary by default and detail sections (`epc`, `council_tax`, `comparison`) must be requested; each property or area fact shows its source, date or release, geographic scope and availability.

## The data behind it

The postcode sales dataset page states how the figures are counted, which is the part that makes the answer checkable:

- **Source.** HM Land Registry Price Paid data, Crown copyright and database right 2026, licensed under the Open Government Licence v3.0. The site's answers start in **1995**.
- **Coverage.** The budget comparison covers **2,282 postcode districts in England and Wales**; downloads are published for South London, Brighton and Hove districts.
- **Counting.** Ordinary sales of flats, terraces, semi-detached and detached houses; a repeated address, sale date and price is counted once; the main window is 12 months with a two-month buffer for late registrations; a median needs at least **5** sales and quartiles need **20**.
- **Editions.** The 2026-12 CSV covers **2025-10-01 to 2026-09-30** (source release **2026-11-27**); the 2025-12 edition covers the year before. Each edition includes the previous 12 months for comparison.
- **A correction on record.** On 20 December 2026 the vendor stated the 2025-12 edition had left out sales from October to December 2023, making previous-period counts low and some medians wrong; the current download carries the full 12 months and the 2026-12 edition was not affected.

The homepage states how estimates are made: start from the home's last recorded market sale and use the UK House Price Index to move it by local property-type price change, with nearby comparable homes where available; a price range is given where there is enough evidence. It also warns that a completed sale can take several months to appear in HM Land Registry records, and that a sale price may have no estimate when the sale is old or local evidence is thin.

## Why this earns its place

The catalog's property tools cover the Netherlands, Canada, US rentals and US construction; nothing yet answers **UK sold prices by postcode district** with a budget comparison. Three things separate it:

- **The budget question is a first-class tool.** `find_districts_by_budget` ranks districts by recorded sales inside a budget, which is the investor and relocation question ("where does £600,000 buy the most recorded sales"), not just a single-address lookup.
- **The evidence fields are part of the contract.** The vendor's docs say every fact carries source, date or release, geographic scope and availability, and the dataset page documents a public correction when an edition was wrong.
- **Open data underneath.** HM Land Registry Price Paid under OGL v3.0 means the same records can be checked independently on gov.uk.

## Recorded defects and caveats

- **Not driven: Cloudflare managed challenge.** Both a raw POST and a real browser got the challenge page from this host, so the tool count and schemas are the vendor's list, not a measured `tools/list`. A client on another network may connect normally.
- **South London bias in one tool.** `compare_resales` is documented as South London only, and the downloadable district files cover South London and Brighton and Hove, though `find_districts_by_budget` covers England and Wales.
- **Estimates are not valuations.** The homepage states the estimate is a starting range built from the last recorded sale and the UK House Price Index, and that a new loft conversion or a roof needing replacement changes what a buyer will pay.
- **Registration lag.** The vendor states a completed sale can take months to appear in HM Land Registry records, so the newest sales are always incomplete.
- **One correction already recorded.** The 2025-12 edition was corrected on 20 December 2026; an answer computed before that date from the earlier file would carry low previous-period counts.
- **Filing and registry agree.** The filing's registry ID `uk.co.baywick.www/property-market` resolved to one record, version **1.0.0**.

## FAQ

### Do I need an account or an API key?

No. The vendor documentation states the endpoint takes a Streamable HTTP connection with no account or API key and is free and read-only.

### Which parts of the UK are covered?

England and Wales. The budget comparison covers 2,282 postcode districts, and the downloadable district files are for South London and Brighton and Hove.

### Where do the sold prices come from?

HM Land Registry Price Paid data under the Open Government Licence v3.0, with records starting in 1995 according to the site.

### Why might an estimate be missing?

The homepage states an estimate needs enough local evidence: a sale that is too old or too little local data gives a sale price with no range.

### What does the vendor give as an example question?

"I have £600,000 for a terrace. Compare BR1, SE6 and BR3. Which district gains the most recorded sales if I stretch to £650,000?" from the developer page, which links the same comparison on the site.

## Related guides

- [UK Companies House MCP](/hermes/mcp/servers/external/uk-companies-house-mcp/)
- [Dutch Property Context MCP](/hermes/mcp/servers/external/dutch-property-context/)
- [Fonciq MCP - Quebec Flood Zones and Land Registry](/hermes/mcp/servers/external/fonciq-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
