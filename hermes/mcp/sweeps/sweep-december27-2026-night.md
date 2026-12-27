---
title: "MCP Server Discovery - December 27, 2026 (Night)"
description: "Night sweep: a 500-slug servers/19 refill, a flat feed, twelve queue filings, and six guides for new servers."
category: "Research"
added: 2026-12-27
source: "mcpservers.org /sitemap.xml index read 2026-12-27 at 10:02Z (03:02 MST Dec 27) naming twenty-three maps; its nineteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and compared against the capture written 2026-12-27 at 04:01Z; mcp.so /feed read at 10:02Z at 143,460 bytes and compared card-for-card against the 04:01Z capture; chatmcp/mcpso issues #10821-#10832 read with bodies in one authenticated call; https://arcflashmap.com/api/mcp, https://wagelevelmap.com/api/mcp, https://mcp.classactionhero.app/mcp, https://licitamcp.com/mcp and https://offsite.ee/dpp/mcp probed keylessly and driven the same hour; cisco-pt-mcp 0.2.2 installed from PyPI into a fresh virtual environment and driven over stdio the same hour; official registry records com.arcflashmap/arc-flash-tools 1.5.0, com.wagelevelmap/prevailing-wage-tools 1.1.0, app.classactionhero/mcp 1.3.0, com.licitamcp/licitaciones 0.9.0, ee.offsite/battery-passport-check 1.0.0 and io.github.muhammadbalawal/cisco-pt-mcp 0.2.2 read the same hour"
tags: [mcp, discovery, sweep, night, electrical, safety, h1b, prevailing-wage, legal, class-action, tenders, chile, battery-passport, cisco, packet-tracer, queue]
last_updated: "2026-12-27"
---

# MCP Server Discovery - December 27, 2026 (Night)

**The 03:00 MST tick, six hours after the 21:00 MST evening sweep closed its capture at 04:01Z. The mcpservers.org servers/19 shard refilled with 500 slugs, the feed did not move, the queue ran twelve filings, and six earned guides: an arc flash screening calculator, an H-1B prevailing wage lookup, a US class action settlement tracker, a Chile public tender search, an EU battery passport check and a Packet Tracer control server.**

```
Window:        2026-12-27T04:01Z (21:01 MST evening read) to 2026-12-27T10:02Z (03:02 MST night read), about six hours
Documents:     23 maps named, 21 server-bearing all 200 (19 shards, priority, remote)
Raw:           52,916 shard <loc> rows plus priority 261 and remote 15
Union:         37,754 keys against 37,258 = 500 additions, 4 removals
Stamps:        49,664 lastmod rows, 35,389 distinct stamps; 140 rows at or after the 04:01Z cutoff over 126 keys (13 new, newest 2026-12-27T08:06:56Z)
Feed:          200 at 143,460 bytes, 37 anchors over 37 distinct slugs (35 servers, 2 agents), 30 stamps, 0 in, 0 out
Queue:         #10821-#10832, 12 filings
Shipped:       6 servers with guides
```

## The directory: a 500-slug servers/19 refill

`/sitemap.xml` still names **23** maps: nineteen numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml`, and all **21** server-bearing maps answered **200**. The nineteen shards hold **52,916** raw `<loc>` rows against **52,490** in the stored 04:01Z capture, `priority-servers.xml` **261** rows over **34** keys against 258, and `remote-mcp-servers.xml` **15** rows over **15** keys; `static.xml` (814 rows) and `skills.xml` (13,124 rows) are unchanged. (The evening page printed 52,748 shard rows; that figure is shards plus priority 258.)

Every per-map distinct count held except `servers/19`, **1,259** to **1,755**: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` **1,999**, `servers/7` to `servers/18` **2,000** each. The locale- and fragment-normalised union reads **37,754** keys against **37,258**: **500 additions and 4 removals**.

- All **500** additions sit in `servers/19`. Their stamps run from **2026-12-27T00:17:21Z** to **08:06:56Z**: **472** rows in the 00 hour, then 5, 4, 4, 5, 2, 4, 2, 2 by hour to 08:06Z. Read as a shard refill: the 00:17Z batch was on the directory before the 04:01Z capture and was served by the shard only now, the same shape as the 428-add refill of December 26 night.
- **Composition:** **337** single-segment pages and **163** namespaced `owner/repo` listings. Of the single-segment pages the largest prefixes are `www-*` **21**, `apify-com-*` **9**, `docs-*` **7**, `mcp-*` **6** and the `tavlas-xyz*` six. Largest author families: `maffiay` **5**, `ngrey9` **5**, `rudderdeck` **5**, `elfenomenokim`, `founden-bot`, `naive-one` and `rchtjn-ec` **3** each, `filegram`, `lusor-ai` and `yun87457-web` **2** each.
- **Re-listings, not arrivals:** `daredev256/fcp-mcp-server` repeats [fcp-mcp-server](/hermes/mcp/servers/external/fcp-mcp-server/) shipped last night, `founden-bot/bestaffiliateprograms-mcp` repeats [BestAffiliatePrograms](/hermes/mcp/servers/external/bestaffiliateprograms-mcp/), `matvans-tech/x402router-mcp` repeats [x402Router MCP](/hermes/mcp/servers/external/x402router-mcp/), and `/servers/reeldrop` is the new slug for [ReelDrop MCP](/hermes/mcp/servers/external/reeldrop-mcp/).
- **The four removals:** `ganado-bridge-vercel-app-install`, `gosadu/loophole-tape`, `www-reeldrop-io-docs` and `www-reeldrop-io-features-mcp`. The two ReelDrop documentation slugs have a second spelling at `/servers/reeldrop` (stamp 2026-12-27T08:06:56Z); the other two have no second spelling in the directory.

A `lastmod` scan over the twenty server maps returned **49,664** rows and **35,389** distinct stamps, with **140** rows at or after the **04:01Z** cutoff over **126** keys: **13** new and **113** restamps. Newest stamp **2026-12-27T08:06:56.228Z**.

**Held, with the shelf named.** The wave is long-tail directory material: vendor landing pages, documentation mirrors and one-person tools. Five were read in full and shipped (below). The class groups are named by shelf: the `apify-com-*` actor fleet on the Apify actor shelf, the `www-*` and `docs-*` vendor pages on the vendor-page and documentation-mirror shelves, and the `maffiay`, `ngrey9` and `rudderdeck` author fleets on the crypto, compliance and app-analytics shelves. Detail pages read for candidates not shipped: India Tenders Register (2.22 lakh live tenders, OAuth 2.1, Rs 50 credit then Rs 0.50 a call; held beside Licitaciones on the national-tender shelf), India SKU Register (GSTIN and HSN verification; held on the supplier-directory shelf), India Travel Register (free hotels, homestays, cabs and travel agents; held on the travel shelf), Class Action-style candidate list read and the rest held by shelf: offshore CPSC/FDA recall monitor (Apify actor shelf), Polymarket-Kalshi arbitrage (prediction-market shelf), EU KYB and sanctions suite (KYB shelf), NWCA electricity analytics (energy shelf), Google Trends by Glimpse (Google Trends shelf carried by TrendPulse).

## The feed: flat

mcp.so `/feed` answered **200** at **143,460** bytes against the stored 04:01Z capture's 143,472. The document holds **37** anchors over **37** distinct slugs (**35** `/servers/`, **2** `/agents/`) and **30** paired slug-and-stamp tuples identical to the capture: **0 in, 0 out**. The newest card is still stamped 12/27/2026, 03:46 AM UTC.

## The queue: twelve filings, one shipped

The queue ran **#10821-#10832**, twelve filings after the evening window closed at **#10820**, read with bodies in one authenticated call.

**Shipped, with a guide:**

- **#10822 cisco-pt-mcp** (`muhammadbalawal`) - see below.

**Held, with the shelf named:**

- **#10821 RugRadar** (`jimmybr-PDX`) - keyless `initialize` **200** as `rugradar` **1.0.0** with **7** tools; token danger and honeypot checks for six chains, pay per call via x402 at $0.01 USDC. Held: the crypto token-safety and x402 pay-per-call shelf.
- **#10823 Perspective API Migration and Multimodal Video Safety Gate MCP** (`ldc861117`) - stdio and an Apify-hosted endpoint. Held: the Apify actor shelf and the content-moderation shelf.
- **#10824 Global B2B Compliance MCP** (`ldc861117`) - EU VIES VAT, Brazil BCB PTAX and US Federal Register lookup behind an Apify actor. Held: the EU B2B compliance shelf carried by [EU/FR B2B Compliance MCP](/hermes/mcp/servers/external/eu-b2b-compliance-mcp/).
- **#10825 CPSC eFiling Lab Scope Check and Multi-Region CAS Compliance MCP** (`ldc861117`) - an Apify actor for CPSC lab scope and CAS chemical lists. Held: the product-recall and compliance shelf.
- **#10826 Prefy Community** (`com.prefy/community`) - keyless `initialize` **200** as `prefy-community` **1.1.0** with **6** tools; read tools answer without sign-in, posting needs a Bearer token. Held: the agent social and community shelf.
- **#10827 RAQIM** (`pro.raqim/raqim`) - keyless `initialize` **200** as `raqim-mcp` **0.1.0** with **14** tools; OAuth; project memory and brand voice, freemium from $0 to $69 a month. Held: the agent-memory and brand-voice shelf.
- **#10828 Live Tracker** (`hopop.dev`) - `initialize` **401** `{"error":"Missing or revoked key..."}` with no `WWW-Authenticate`; AR image tracking embeds. Held: the AR and consumer shelf, account tier.
- **#10829 cvrp-route-mcp** (`pnelycrI/cvrp-solver-kit`) - local stdio, two tools, MIT, standard library only; capacitated vehicle routing solver. Held: the logistics and routing shelf carried by [Carrier Ledger MCP](/hermes/mcp/servers/external/carrier-ledger-mcp/).
- **#10830 agent-onboarding-mcp** (`pnelycrI/agent-onboarding-kit`) - stdio, `llms.txt` and `skill.md` generation from an OpenAPI document plus site readiness audit. Held: the llms.txt and agent-readiness shelf.
- **#10831 verify-payment-mcp** (`pnelycrI/verify-payment`) - stdio, read-only on-chain payment verification for USDC/USDT and others. Held: the x402 and on-chain shelf.
- **#10832 Freedom Agentic Storage** (`im.com.freedom/storage`) - `initialize` **401** with an OAuth 2.1 authorization-server pointer at `freedom.com.im`; 14 storage tools, 5 GB free. Held: the agent storage and hosting shelf.

## Shipped: the six guides

### ArcFlashMap MCP

[ArcFlashMap MCP](/hermes/mcp/servers/external/arcflashmap-mcp/) is a keyless hosted server at `https://arcflashmap.com/api/mcp`, listed on the `servers/19` refill (`arcflashmap-com-mcp`, lastmod 2026-12-27T00:29:37Z). Keyless `initialize` answered **200** on protocol **2025-06-18** as **arcflashmap** **1.5.0** with **9** tools; registry `com.arcflashmap/arc-flash-tools` 1.5.0.

- `screen_ac_arc_flash` on 480 V, 42 kA, `lv-switchboard`, 200 ms returned incident energy **9.3297** cal/cm2 in band **<= 25 CAL**, minimum arc rating **9.4**, working distance **609.6 mm**, arc flash boundary **2200 mm (7 ft 3 in)**, arcing current **27.5678 kA** and reduced arcing current **24.17 kA**. The notes state the 32 mm gap and 508 mm enclosure are IEEE 1584-2018 Table 8 typical values for the class.
- `screen_dc_arc_flash` on 480 V, 12,000 A, 0.2 s, 455 mm, 25 mm gap, `open-air` returned the governing **1.7468** cal/cm2 by Stokes-Oppenlander against **2.6459** by Doan, boundary **549 mm** against 675.6 mm.
- `nfpa70e_shock_boundaries` on AC 480 V returned the **151-750 V** row: limited approach **1000 mm**, restricted approach **310 mm**, altitude factor **1**.
- `check_ppe_category_table` on 480 V, 42 kA returned `incident_energy_analysis_required` because **42 kA exceeds 35 kA**.
- `compare_maintenance_mode` on `datacenter-480v-dual-tx` returned **44.7693** cal/cm2 as found against **4.0699** mitigated (90.91% reduction), valid only while maintenance switching is confirmed on six named devices.
- `check_label_basis_and_review` on a 2019-06-01 study returned `label_basis_ok: true`, review **overdue** since 2024-06-01, **-939** days.
- `estimate_transformer_fault_current` on 1000 kVA, 480 V, 5.75% Z returned **20.9185 kA** at the secondary and **28.1825 kA** asymmetrical first cycle.
- `check_task_arc_flash_likelihood` on `rack_breaker_or_starter` in normal condition returned **yes**. `lookup_voltage_rated_glove_and_ppe` on 480 V with 8.5 cal/cm2 returned **Class 00** gloves (Beige cuff, 500 V AC, 2500 V proof).
- Recorded defects: strict enums (`enclosure: open` refused with the valid list), the reduced-current case is `not_evaluated` unless asked, dates are compared as sent, screening only and no PE seal. The catalog held [uniwire MCP](/hermes/mcp/servers/external/uniwire-mcp/) for electrical diagrams and [TiaLink MCP](/hermes/mcp/servers/external/tialink-mcp/) for TIA Portal but nothing that performs an arc flash calculation.

### WageLevelMap MCP

[WageLevelMap MCP](/hermes/mcp/servers/external/wagelevelmap-mcp/) is a keyless hosted server at `https://wagelevelmap.com/api/mcp`, listed on the `servers/19` refill (`wagelevelmap-com-mcp`, lastmod 2026-12-27T00:28:56Z). Keyless `initialize` answered **200** on protocol **2025-06-18** as **wagelevelmap-mcp** **1.1.0** with **8** tools; registry `com.wagelevelmap/prevailing-wage-tools` 1.1.0.

- `get_prevailing_wage_levels` on **15-1252** in area **41940** (San Jose-Sunnyvale-Santa Clara) returned before 9 February 2027: **$152,797 / $187,075 / $221,374 / $255,653**; from 9 February 2027 estimates: **$198,164 / $228,342 / $258,520 / $288,699**; employment **87,350**, provenance `oews-pchip`.
- `compare_salary_to_wage_levels` on $195,000 returned **Level II** before the change ($26,374 to the next level) and **Below Level I** after it ($3,164 to reach Level I), a `level_change` of **-2**, and **$33,342** to keep the same level.
- `calculate_dol_wage_level` on a bachelors and 2 years returned job zone **4**, worksheet points sum **1**, **Level I**. `check_registration_worksites` with 41940 and 41860 returned San Jose Level II and San Francisco-Oakland-Fremont Level III, lowest-level area **41940**.
- `model_selection_odds` returned the FY 2028 illustrative model: 340,000 beneficiaries, 65,000 regular cap and 20,000 masters cap, Level I regular selection probability **0.0917** and masters **0.1739** in one season.
- `search_occupations_and_areas` on `software developer` returned **1** occupation with **521** areas with data; `find_wage_area` on `San Jose, CA` matched nothing (county or ZIP required, and one term per search); `required_education` enum is plural (`bachelors`).
- Recorded defects: post-change levels are marked `estimated: true` until official OFLC publishes; the odds are an illustrative model; area search takes a county with its state or a ZIP. The catalog held [FoundRole MCP](/hermes/mcp/servers/external/foundrole-mcp/) and [Meridian by Mountain Wave MCP: One Company, Seventeen](/hermes/mcp/servers/external/meridian-mountain-wave-mcp/) but nothing that returns DOL prevailing wage Levels I-IV.

### Class Action Hero MCP

[Class Action Hero MCP](/hermes/mcp/servers/external/class-action-hero-mcp/) is a keyless hosted server at `https://mcp.classactionhero.app/mcp`, listed on the `servers/19` refill (`classactionhero/mcp-server`, lastmod 2026-12-27T00:18:28Z). Keyless `initialize` answered **200** on protocol **2025-06-18** as **class-action-hero** **1.3.0** with **11** tools; registry `app.classactionhero/mcp` **1.3.0**.

- `list_closing_soon` with 30 days returned **125** settlements as of 2026-12-27 (20 shown), first Prime Healthcare Patient Privacy (Pixel), deadline 2026-12-28; `list_closing_this_week` returned **31**.
- `search_settlements` on `data breach` returned **65** (Kelly Benefits Data Breach, $5M, closing 2026-12-28); `list_no_proof_settlements` returned **6** (GoodRx Privacy, $32M, closing 2026-12-29).
- `get_settlement` and `get_claim_kit` on `goodrx-privacy-2026` returned administrator A.B. Data, claim URL goodrxprivacysettlement.com and `days_left: 2`; `verify_settlement_site` on `Equifax` matched Equifax Credit Score Error (OMS); `check_breach` on `AT&T` returned **3** matches.
- `get_payout_status` on a closed case returned the stage "closed - not tracked in Payment Watch" and says so when a case is not tracked.
- Recorded defects: `check_eligibility` needs one of `states`, `categories` or `keywords`; list tools return 20 rows; data is CC BY 4.0 with DOI 10.5281/zenodo.23463525. The catalog held [BillBack MCP](/hermes/mcp/servers/external/billback-mcp/) and [Sears William MCP](/hermes/mcp/servers/external/searswilliam-mcp/) but no US class action settlement tracker.

### Licitaciones MCP

[Licitaciones MCP](/hermes/mcp/servers/external/licitaciones-mcp/) is a hosted server at `https://licitamcp.com/mcp`, listed on the `servers/19` refill (`licitamcp/licitaciones-mcp`, lastmod 2026-12-27T00:30:17Z). Keyless `initialize` answered **200** on protocol **2025-06-18** as **licitaciones-mcp** **0.10.2** with **7** tools; registry `com.licitamcp/licitaciones` records **0.9.0** (below the live version).

- `closing_soon` with 7 days returned **1,353** open tenders; the first is 2770-186-LE26, I MUNICIPALIDAD DE MAIPU, **20,000,000 CLP**, closing 2026-12-28T18:00:00Z (15:00 Chile time). `search_tenders` on `software` returned **3,351**.
- `market_stats` by region returned Region Metropolitana de Santiago **951** tenders for **736,891,911,035.38 CLP**, Biobio 331, Valparaiso 307, La Araucania 278, Maule 235.
- `get_tender` on 2770-186-LE26 returned the description (85 notebooks and 65 printers for the 2027 permit process) and the Mercado Publico link.
- `list_alerts` refused keylessly with the paid-plan message: alerts are Pro or Business only; the four read tools are free at 100 calls a day. Data is Direccion ChileCompra (Mercado Publico) OCDS, CC0, coverage Chile only.
- The two other `rchtjn-ec` India wave slugs, India Tenders Register and India SKU Register, were read in full and held on the India registry shelf (the first answers 401 OAuth with Rs 50 credit then Rs 0.50 a call; run alongside Licitaciones on the national-tender shelf). The catalog held [BidSkim MCP](/hermes/mcp/servers/external/bidskim-mcp/) (UK), [tenderkit](/hermes/mcp/servers/external/tenderkit/) (Poland), [Alsaba Cloud MCP: Saudi Tender Math, Capped by Law](/hermes/mcp/servers/external/alsaba-cloud-mcp/) and [Basho MCP: Canadian Tenders, Permits and Lobbying](/hermes/mcp/servers/external/basho-intel-mcp/) but nothing over Chile.

### EU Battery Passport Check MCP

[EU Battery Passport Check MCP](/hermes/mcp/servers/external/eu-battery-passport-check-mcp/) is a keyless hosted server at `https://offsite.ee/dpp/mcp`, listed on the `servers/19` refill (`offsite-ee-dpp-battery-passport-check`, lastmod 2026-12-27T00:18:14Z). Keyless `initialize` answered **200** on protocol **2025-06-18** as **offsite-battery-passport-check** **1.0.0** with **2** tools; registry `ee.offsite/battery-passport-check` 1.0.0.

- `check_battery_passport` on `electric_vehicle` returned required from **18 February 2027**, one passport per individual battery (Article 77(1)), the date that counts is first made available in the EU, prior-market batteries exempt unless repurposed (77(7)), QR code from the same date (13(6)); the type needs **59** data points.
- On `industrial` with `energy_kwh: 4.8` it answered required because industrial batteries above **2 kWh** need a passport; `battery_type` enum is light_vehicle, electric_vehicle, industrial, starter, portable.
- `list_missing_passport_data` on `light_vehicle` with no `have` returned **58 of 58** required data points missing, grouped by supplier, with per-model and visibility notes citing Annex XIII; an unknown name in `have` returns an error.
- Recorded: values are not checked (names only); the data-point list follows Offsite's battery-2 profile; information, not legal advice; 300 calls a minute. The catalog held [PassportCraft MCP: EU Digital Product Passports](/hermes/mcp/servers/external/passportcraft-mcp/) and [CBAM Data MCP - EU Carbon Border Cost per Import Line](/hermes/mcp/servers/external/cbam-data-mcp/) but nothing that checks the battery passport rule.

### cisco-pt-mcp

[cisco-pt-mcp](/hermes/mcp/servers/external/cisco-pt-mcp/) is a local stdio server, filed as chatmcp/mcpso **#10822** (`muhammadbalawal/cisco-pt-mcp`, **41 stars**, MIT, PyPI **0.2.2**). Installed from PyPI into a fresh virtual environment and started over stdio: `initialize` answered protocol **2025-06-18** as **cisco-pt-mcp** **1.30.0** with **31** tools; the server logged `PT bridge listening on http://127.0.0.1:7531`; registry `io.github.muhammadbalawal/cisco-pt-mcp` 0.2.2.

- Tools cover topology (`buildTopology`, `addDevice`, `addLink`), device configuration (`configurePcIp`, `configureIosDevice`, `connectWireless`), snapshots (`getNetwork`, `getDeviceInfo`, `getWorkspaceImage`), simulation (`sendPdu`, `getPduResults`, `stepSimulation`), troubleshooting (`explainPing`, `runPcCommand`) and files (`saveNetwork`, `openNetwork`). 46 device models.
- `tools/call` to `listWindows` without a running Packet Tracer instance did not answer within 30 seconds: tool calls need Packet Tracer 9.0.1 plus the `cisco-pt-mcp.pts` extension added under Extensions > Scripting > Configure PT Script Modules.
- README advisory: versions older than 0.2.1 let any website connect to the bridge; the package is 0.2.2 while `serverInfo` reports 1.30.0. The catalog held [Network Lab MCP - Cisco DevNet Lab Terminals for Agents](/hermes/mcp/servers/external/network-lab-mcp/) but no simulator control.

## The shelf reading

Three shelves were extended and two minted. **Electrical safety** now has an owner in ArcFlashMap where only diagrams (uniwire) and TIA Portal engineering (TiaLink) sat before. **Prevailing wage** now has a DOL-level lookup beside FoundRole's H-1B salary explorer. **US class action settlements**, **Chile public tenders** and **EU battery passports** had no owner at all before this pass; the closest neighbors were BidSkim and Alsaba Cloud for tenders and PassportCraft for product passports. **Packet Tracer control** is the first network-simulator surface, beside Network Lab MCP's real-lab terminals. The leftover 494 wave slugs are long-tail vendor pages, documentation mirrors and small one-person tools; the eleven held queue filings map onto existing shelves in every case.

## Listings

CorpusIQ's own listing surfaces were not re-probed this pass; the last measurement was the December 26 evening sweep.

## Verification

- `/sitemap.xml`: **23** maps named, **21** server-bearing, all **200**; 19 shards **52,916** raw `<loc>` rows against 52,490, priority **261** over **34** keys against 258, remote **15** over **15** keys; per-map distinct held except `servers/19` **1,259** to **1,755**; union **37,754** against **37,258** = **500 additions, 4 removals**; `lastmod` **49,664** rows, **35,389** distinct stamps, **140** rows at or after the 04:01Z cutoff over **126** keys (13 new), newest **2026-12-27T08:06:56.228Z**.
- mcp.so `/feed` **200** at **143,460 bytes**, 37 anchors over 37 distinct slugs (35 servers, 2 agents), 30 paired stamps identical, **0 in, 0 out**.
- chatmcp/mcpso issues **#10821-#10832** read with bodies in one authenticated call; one shipped, eleven held with shelves named.
- ArcFlashMap: keyless `initialize` **200** as `arcflashmap` **1.5.0**; `tools/list` **9** tools; nine tools driven; registry `com.arcflashmap/arc-flash-tools` 1.5.0.
- WageLevelMap: keyless `initialize` **200** as `wagelevelmap-mcp` **1.1.0**; `tools/list` **8** tools; eight tools driven; registry `com.wagelevelmap/prevailing-wage-tools` 1.1.0.
- Class Action Hero: keyless `initialize` **200** as `class-action-hero` **1.3.0**; `tools/list` **11** tools; twelve calls driven; registry `app.classactionhero/mcp` 1.3.0.
- Licitaciones: keyless `initialize` **200** as `licitaciones-mcp` **0.10.2**; `tools/list` **7** tools; seven calls driven; registry `com.licitamcp/licitaciones` 0.9.0.
- EU Battery Passport Check: keyless `initialize` **200** as `offsite-battery-passport-check` **1.0.0**; `tools/list` **2** tools; five calls driven; registry `ee.offsite/battery-passport-check` 1.0.0.
- cisco-pt-mcp: PyPI **0.2.2** installed in a venv; stdio `initialize` **200** as `cisco-pt-mcp` **1.30.0**; **31** tools; `listWindows` call unanswered in 30 s without Packet Tracer; registry `io.github.muhammadbalawal/cisco-pt-mcp` 0.2.2.
- Probes on held queue filings: Prefy Community keyless `initialize` **200** `prefy-community` 1.1.0 (6 tools); RAQIM keyless `initialize` **200** `raqim-mcp` 0.1.0 (14 tools); RugRadar keyless `initialize` **200** `rugradar` 1.0.0 (7 tools); Live Tracker **401** bearer message; Freedom **401** OAuth discovery pointer.

## External catalog

Six guides added at this pass, taking the external catalog to **1,581** guide directories and the `hermes/mcp` Markdown total to **2,181**.
