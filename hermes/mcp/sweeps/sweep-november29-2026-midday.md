---
title: "MCP Server Discovery - November 29, 2026 (Midday)"
description: "A 353-slug shard backfill that shipped two guides: a US data center pipeline tracker and a CDL compliance server."
category: "MCP Ecosystem"
last_updated: "2026-11-29"
---

# MCP Server Discovery - November 29, 2026 (Midday)

Fired on the **10:00 MST** tick, roughly **seven hours** after the night capture that shipped calendar0. The directory added **353** keys inside the window and removed **one**, and every one of the additions landed in `servers/13`, the shard that has been filling since November 26. Two of them are worth a guide and both are catalogued below: a tracker that joins six government datasets into one view of the US data center buildout, and a trucking compliance server that ships the federal rules with the citations attached.

## The window, measured

```text
mcpservers.org /sitemap.xml   200, 17 maps named, 15 server-bearing maps read
raw <loc>, all server maps    39,734   (night read 39,270, +464)
  servers/1 ..... 4,112   distinct 1,987      servers/9 ..... 2,593   distinct 2,000
  servers/2 ..... 2,523   distinct 1,990      servers/10 .... 2,595   distinct 2,000
  servers/3 ..... 2,991   distinct 1,994      servers/11 .... 2,525   distinct 2,000
  servers/4 ..... 3,176   distinct 1,999      servers/12 .... 2,426   distinct 2,000
  servers/5 ..... 3,364   distinct 1,996      servers/13 .... 1,592   distinct 1,417
  servers/6 ..... 2,897   distinct 2,000      priority .....   258   distinct 34
  servers/7 ..... 5,923   distinct 2,000      remote .......    15   distinct 1
  servers/8 ..... 2,744   distinct 2,000
keyed union, same basis       25,418   (stored 03:00 baseline 25,066)
set diff                       353 added, 1 removed
lastmod rows, server maps     36,086   newest 2026-11-29T14:36:11Z
stamp window                  92 rows at or after 2026-11-29T11:00:00Z, 83 keys, 0 new
mcp.so feed                   200 at 156,457 bytes, 35 cards, 30 stamps, 2 new
queue                          #8360 - #8384, 25 filings
```

The per-map block sums to the raw total exactly, **39,734**, and twelve of the thirteen numbered maps held at the same distinct count they showed at 03:00 (**1,987 / 1,990 / 1,994 / 1,999 / 1,996 / 2,000** seven times over). The only count that moved is `servers/13`, **1,065 to 1,417**, and that single move is the whole of the window: **353** additions, one removal, net **+352** on the keyed union.

**The stamp window holds none of them.** **92** lastmod rows fall at or after the **11:00Z** cutoff and collapse to **83** distinct keys, and not one of the 83 is new: every slug stamped inside the window is a re-stamp of a page already listed, newest at **2026-11-29T14:36:11Z** on `xbp-europe/sagemath-mcp`. The arrivals carry stamps from earlier in the day, which is the same shape this shard has produced on every pass since November 26: the per-map distinct count is the arrival signal, and a stamp-keyed detector reports zero against a 353-slug wave.

**One removal, and it cannot be proved at the page level.** `servers/sobelendimm/deskhand` is absent from all fifteen fresh maps and from the 03:00 capture, which is what a delisting looks like. It is **not** recorded as a 404 because every mcpservers.org detail route answers **403** with the Cloudflare interstitial to this network, so the page status is unprovable from here. Recorded as absent, not as proved.

## The 353 decompose, and most of them are not products

| Cohort | Count | Disposition |
|---|---|---|
| `usefulapi-io-*` | **35** | held, class: one unified API layer reselling many SaaS products, carried since November 27 |
| `apify-com-*` (all `cliqtomedia` actors) | **16** | held, class: Apify actor per scrape target, the exclusion that has stood since August |
| `modernmustardseed` docs family | **16** | held, class: one publisher's documentation mirror set |
| slugs that are documentation routes (`-docs`, `llms-txt`, `agents-md`, `connector-html`, `skill-md`) | **53** | held, class: documentation page rather than a server |
| `ppftec` (German e-invoicing family) | **5** | held, class: German e-invoicing, covered by the European invoice parsers on the shelf |
| `mambalabsdev` actors | **5** | held, class: eighth wave of single-tool Apify actors |
| `krammer0` Claude skills | **5** | held, class: skill bundles rather than servers |
| singleton vendor pages | remainder | triaged by class, the two ships below came out of this set |

## Two shipped with guides

### Wattlas MCP - US data center pipeline, power and water

`https://app.wattlas.io/mcp` answered a keyless `initialize` with **200** as **Wattlas 2.0.0** and `tools/list` returned **10** tools. Five answer without a credential and five do not, and the split is the product: the pricing page sells the **public MCP** on the **$0** plan and puts the filing depth on **Pro at $299 a month or $2,400 a year**, with a **Team and Data** tier at **$12k a year and up**.

Driven without a credential: Texas reads **165** pipeline campuses with **11,128 MW** disclosed across **21** of them, **45,489 MW** reported and **19,978 MW** estimated, and its stage breakdown (**85** site permit, **54** announced, **15** construction, **5** building permit, **3** zoning approved, **3** zoning filed) sums to the **165** total exactly. The moratorium index holds **357** records, newest five returned with status, enactment date and scheduled end. Northern Virginia answers **267** upcoming campuses, **1,432 MW** disclosed, **10.07 c/kWh** industrial rate up **8.2 percent**, **77** campuses with active Sentinel-2 clearing and **1** active moratorium. A single campus dossier for a **260 MW** Texas site names the owner by filing, the tenant by named source, the utility, the WRI basin score at **3.29 High**, and both parties' **SEC CIKs**.

The five gated tools refuse with **401** and `{"error":"authorization_required"}` while the header carries `WWW-Authenticate: Bearer resource_metadata="...", scope="projects:read filings:read"`, the protected-resource document answers **200** with those two scopes, and the authorization-server document answers **200** with a registration endpoint and code-only responses.

**Two numbers do not reconcile and the guide says so.** The metro record's `total_pipeline_mw_est` of **37,504.3** is **11,214 MW** above its own disclosed plus estimated parts (**1,432 + 24,858 = 26,290**) with no stated basis. The dossier's energy estimate of **1,300 to 1,800 GWh** for a **260 MW** campus implies a load factor near **50 to 53 percent** that the vendor never states, and its water estimate spans **33 to 750 million gallons**, a factor of **22**, because the cooling type is unknown.

### CDL Waypoint MCP - DOT medical card rules and CDL fees

Published as an OCI image and an npm package, MIT, **7** tools, no key and no account, reading `cdldotguide.com/api/v1/`. The OCI route is **amd64 only** and failed on this arm64 host with `exec format error`, so the server was installed from npm (**95** packages, node **22**) and driven over stdio.

Its own resource reports the coverage: **51** states and DC with checked rules, **16,461** clinics, **205** network locations stating they offer DOT physicals and **5,265** CDL training locations, over the **FMCSA Training Provider Registry** (2026-11-11, a U.S. Government work) and the **CMS NPPES** monthly file (2026-11-02), dataset as of **2026-11-26**.

Both calculators were reproduced by hand. An exam on **2026-01-15** with a **24 month** certificate answers expiry **2028-01-15**, **412 days left** and a booking date of **2027-12-16**, which is the arithmetic exactly. A driver on duty at **06:00**, asking at **15:30** after **300** minutes of driving, answers **4 h 30 min** left *set by the 14-hour window* with the window closing at 8:00 PM, and the tool is right to pick that constraint: the 11 hour limit would leave 6 h, so the 14 hour window binds.

The rule answers are the reason for the guide. Texas: **DPS**, checked **2026-11-11**, examiners send results electronically through the **National Registry** since **June 23 2025**, **paper certificates stopped on April 10 2026**, allow **10 business days** for the record. California fees quote the DMV's own lines: **$100** original, **$59** endorsements, **$59** renewal, **$46** retest, **$44** replacement.

Two defects recorded: `hours_of_service_check` declares half-hour clock strings but names its parameters like timestamps, so an ISO date is refused with `MCP error -32602` plus all **48** valid options twice; and there is no date parameter at all, so a shift across midnight cannot be expressed in a trade where overnight runs are routine.

## Held, with the class named

**Wattlas neighbours.** **Form4Lens** (`https://mcp.form4lens.com/mcp`) answers **401** with `Missing API key. Send it in the X-API-Key header.`, no `WWW-Authenticate` and no protected-resource document, so the tool list is unreadable without a key and the entry would have had to restate the vendor's claims; held on verification, with the static-token tier recorded. **StoreQuant** (`https://mcp.storequant.com/mcp`) is **401** with a proper `resource_metadata` pointer on the `/mcp` route; held on the ecommerce-brand-intelligence class. **SalesSignals** (29,492 UK public sector software contract awards) and **GetContractAlerts** (UK, EU and US tender search across Find a Tender, TED and SAM.gov) are both real and both held on **class**: the procurement shelf already carries **sam-gov-mcp**, **ted-tender-monitor**, **bidskim-mcp**, **gov-contract-radar-mcp**, **govcontractscout-mcp**, **tobid-mcp**, **qlows-mcp-tender-search**, **tx-esbd-procurement-mcp**, **acquisition-gov-mcp** and **govgazette-mcp**, and a tenth procurement reader adds no new answer. **Quantkit Asia Market** (A-share, HK and US data, registry **co.quantkit/asia-market-mcp 0.3.1**) is held on the market-data class, which the catalog carries **32** times, and on its own description: *"unofficial, may be delayed, for information only."* **Check My Pet Claim** (sourced pet insurance denial rules behind `checkmypetclaim.com/api/mcp`) is keyless and clean and held on the consumer-insurance class. **Shot To Golf** (strokes gained and expected strokes) is held as recreation.

**Two feed arrivals, both held.** `transmitly` at **2026-11-29T12:03Z** is an email infrastructure product (inboxes, messages, domains, campaigns, usage) on the saturated email class. `bloomy-earth` at **2026-11-29T10:51Z** estimates the CO2e of AI usage and sells tree planting, which is the consumer climate class.

**The queue.** #8360 through #8384, **25** filings with bodies. Nothing crossed the bar: **MoraWP** and **GripMCP** are WordPress and CRM readers on covered classes, **PeekRank** is AI visibility behind **geolint**, **Sway**, **LogNorm** and **Shruwd**, **StorePolicyCheck** is a read-only Shopify GMC audit beside the catalogued store audit guides, **BUZZSIFT** and **AI Comment Exporter** are social tooling, **GetTranscript** is a transcript utility, **FL Studio Agent** is a DAW bridge, **dino.markets**, **Hyperodds**, **IMALI**, **Sports Jedi** and **Moltbook Money** are crypto, betting and agent-wallet surfaces, **Weeple Logistics** and **hyreflow** are operational tools with no published endpoint, **StackBiomed**, **greenai.guide**, **ownmem**, **Smetrix**, **Perfloop**, **LiveLaunch**, **firmanex**, **Sage Frontier** and **OKF Todo** are single-purpose or unpublished.

## Listings re-measured

| Surface | Result |
|---|---|
| mcp.so `/servers/corpusiq-docs` | **200**, 857,607 bytes |
| Glama `/mcp/connectors/io.corpusiq/multi-source-mcp` | **200**, 732,140 bytes |
| Official registry `io.corpusiq/multi-source-mcp` | **4** records, **1.0.0** to **1.0.3**, every one with the `https://mcp2.corpusiq.io/mcp` remote |
| mcpservers.org `/servers/corpusiq-io` | **403**, the Cloudflare interstitial, standing edge policy toward this network |
| Smithery registry API | **500**, provider-side fault, no delisting inferred |
| Anthropic connectors directory watch | exit **0**, **1,228** pages, **0** matches, the November 16 submission still in review |

Nothing was unlisted, so no submission was made this pass.
