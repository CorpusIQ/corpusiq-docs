---
title: "MCP Server Discovery - December 26, 2026 (Night)"
description: "Night sweep: 428 additions from servers/19, one feed card, 16 queue filings, four guides: Casino License Check, Coverage Rights, Workers Rights, GST Filing."
category: "Research"
added: 2026-12-26
source: "mcpservers.org /sitemap.xml index read 2026-12-26 at 03:01 MST (2026-12-26T10:01Z) naming twenty-three maps; its nineteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and compared key-for-key against the 04:01Z capture written 2026-12-25; mcp.so /feed read at the same minute at 143,453 bytes and compared card-for-card against the 04:01Z capture; chatmcp/mcpso issues #10744-#10759 read with bodies in one authenticated call; https://casinolicensecheck.com/mcp, https://www.coverage-rights.com/api/mcp, https://www.workers-rights.com/api/mcp and https://www.gstfilingguide.com/api/mcp probed keylessly from 10:05Z to 10:30Z (initialize, tools/list and five to eight tools/call each); the official registry records com.casinolicensecheck/casino-license-check 1.0.0, com.coverage-rights/coverage-rights 1.4.1 and com.workers-rights/employment-law 1.2.0 read the same hour; https://mcpservers.org/servers/custom-online-printing read through the web reader; the California DMHC independent medical review dataset page data.chhs.ca.gov read 2026-12-26"
tags: [mcp, discovery, sweep, night, gambling, insurance, employment, tax, india, keyless]
last_updated: "2026-12-26"
---

# MCP Server Discovery - December 26, 2026 (Night)

**The 03:00 MST tick, about six hours after the 21:00 MST evening capture. `servers/19` refilled again, from 833 to 1,260 keys, carrying all 428 additions on a 00:15Z batch; the feed carried one new card; the queue carried sixteen filings; and four of the wave's listings earned guides: Casino License Check, Coverage Rights, Workers' Rights and GST Filing Guide.**

```
Window:        2026-12-26T04:01Z (21:00 MST evening read) to 2026-12-26T10:01Z (03:00 MST night read), about 6 hours
Documents:     23 maps named, 21 server-bearing all 200 (19 shards, priority, remote)
Raw:           52,445 shard <loc> rows plus priority 257 and remote 15
Union:         37,259 keys against 36,832 = 428 additions, 1 removal
Stamps:        49,189 lastmod rows, 34,891 distinct stamps; 381 rows at or after the 04:01Z cutoff over 279 keys (12 new, 267 restamps, newest 2026-12-26T09:50:56Z)
Feed:          200 at 143,453 bytes, 37 anchors over 37 distinct slugs (34 servers, 3 agents), 30 stamps, 1 in, 1 out
Queue:         #10744-#10759, 16 filings
Shipped:       4 servers with guides
```

## The directory: 428 additions from a servers/19 refill

`/sitemap.xml` still names **23** maps - nineteen numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml` - and all **21** server-bearing maps answered **200**. The nineteen shards hold **52,445** raw `<loc>` rows against **51,890** at the 04:01Z capture, `priority-servers.xml` **257** rows over **34** keys against 254, and `remote-mcp-servers.xml` **15** rows over **15** keys; `static.xml` (814 rows, 424 keys) and `skills.xml` (13,124 rows, 13,124 keys) are unchanged.

Every per-map distinct count held except `servers/19`, **833** to **1,260**: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` **1,999**, `servers/7` to `servers/18` **2,000** each. The locale- and fragment-normalised union reads **37,259 keys against 36,832** - **428 additions and 1 removal**.

- All **428** additions sit in `servers/19`. Their stamps run from **2026-12-26T00:14:41Z** to **08:15:10Z**: **406** rows stamped inside the 00:14-00:59 hour, then 3, 3, 4, 1, 3, 25 and 1 by hour to 08:15Z. **416** of the 446 add rows carry stamps **before** the 04:01Z cutoff, and **30** carry stamps at or after it. Read as a shard refill: the 00:15Z batch was on the directory before the evening capture and was served by the shard only now, the same shape as the 481-add refill of December 25 night.
- The one removal is `www-allgasnobrakes-ai-docs-mcp` (was in `servers/13`), a documentation-mirror slug with no second spelling in the directory.
- **Composition:** **303** single-segment pages and **125** namespaced `owner/repo` listings - of the single-segment pages 40 `www-*`, 24 `apify-com-*`, 7 `docs-*` and 4 `github-com-*`. Largest author families: `maudie0308` 5 (dataforge, docforge, finforge, imageforge, seoforge), `godparticle72774` 4 (1099/W-2/e-invoice compliance), `ldc861117` 3, `muyanaicode` 3, `naive-one` 3, `turnazeynep081` 3.
- **Re-listings of catalogued and recently held products.** Five of the wave's slugs repeat a product already in the tree: `arondental/aron-dental-tools` ([Aron Dental Tools](/hermes/mcp/servers/external/aron-dental-tools-mcp/)), `jmrplens/arcane-mcp` ([Arcane](/hermes/mcp/servers/external/arcane-mcp/)), `deepledger-bill-mcp-server` and `deepledger-quickbooks-desktop-and-enterprise-mcp-server` ([Deepledger](/hermes/mcp/servers/external/deepledger-mcp/)), `www-hofmigration-com-integrations` ([HOF Migration](/hermes/mcp/servers/external/hof-migration-mcp/)) and `nsnbridge-com-developers` ([SpecBridge](/hermes/mcp/servers/external/specbridge-industrial-mcp/)); four more repeat products held this week: `mail-the-block-mcp`, `gpyou-ai-mcp`, `jin-dalrae/cadinal-terminal-mcp` and `kvmind/timerunner-mcp`. They are alternate slug forms and were not treated as arrivals.

A `lastmod` scan over the twenty server maps returned **49,189** rows and **34,891** distinct stamps, with **381** rows at or after the **04:01Z** cutoff over **279** keys - **12** new and **267** restamps. Newest stamp **2026-12-26T09:50:56Z**.

**Held, with the shelf named.** The wave is long-tail directory material: vendor index pages, documentation mirrors and one-person tools. Four were read in full and shipped (below). The remaining class groups are named by shelf: the `apify-com-*` 24-page actor fleet on the scraping shelf, the 40 `www-*` vendor landing pages on the vendor-page shelf, the `docs-*` seven on the documentation-mirror shelf. Detail pages read through the web reader for candidates not shipped: **ACHFileCheck Helper** (2 tools, ACH return and NOC code translator; payments-ops shelf), **Company Registry API** (3 keyless tools over official company registers; the registry shelf already carries FileClerk, VeraxGuard and OpenEurope), **Tiingo MCP** (43-tool Rust wrapper over the Tiingo API; market-data shelf is saturated), **Crush Analyzer** (dating chat statistics, consumer shelf), **SmartLandlord** (account-gated US rental portfolio, local-install/account tier).

## The feed: one new card

mcp.so `/feed` answered **200** at **143,453 bytes** against the stored 04:01Z capture's 143,291. The document holds **37** anchors over **37** distinct slugs (**34** `/servers/`, **3** `/agents/`) and **30** paired slug-and-stamp tuples against the capture's 30.

- **In:** `/servers/custom-online-printing` stamped `12/26/2026, 06:06 AM` UTC.
- **Out:** `/servers/bluechatbox` (`12/20/2026, 10:30 PM`).

**Custom Online Printing** - a US print shop that quotes, orders and tracks print from an assistant with exact US prices including shipping; pay by link and a person checks every file. Its mcpservers.org detail route returned **404** and the mcp.so page answered **200** at 145,239 bytes with the title "Custom Online Printing MCP Server". Held: the print-shop shelf is carried by [RendReal Print Shop](/hermes/mcp/servers/external/rendreal-print-shop/) (41 keyless tools pricing a print job) and PostAgent for print-and-mail.

## The queue: sixteen filings, none shipped

The queue ran **#10744-#10759**, sixteen filings after the evening window closed at **#10743**, read with bodies in one authenticated call. None was catalogued.

- **`naive-one` fleet, 2 filings** plus 3 wave slugs: #10746 sheet-music-transpose-preflight (circle-of-fifths key transposition and MusicXML/MIDI preflight) and #10752 ofx-qbo-validator (OFX 1.02, QBO and QFX statement validation): stdio preflight validators on the file-validation shelf.
- **Czech site-page pair, 2 filings** (one submitter): #10748 Nabor High Ticket Closeru and #10749 DealArena - page-description servers with 3 to 5 read tools on Czech sites.
- **Barcelona studio pair, 2 filings** (one submitter `velib`): #10757 Studio RED Barcelona and #10758 Visual Harmony Barcelona - studio and post-production quote pages.
- **#10744 Eastern Fate BaZi** - local stdio BaZi chart calculator, MIT - astrology shelf (the `goodstar-app/chinese-astrology-mcp` page in tonight's wave).
- **#10745 SkillScan** - offline skill and MCP folder scanner giving a BLOCK/CAUTION/PASS verdict; the same engine SkillSentry (#10358) builds on - security-tooling shelf.
- **#10747 ablihub-mcp** - access to an abliterated LLM - model-access, not a data surface.
- **#10750 aiot.do Industrial CNC & PLC Knowledge Search** - anonymous discovery, Bearer key for calls, 1,000 free calls a month - industrial knowledge shelf (MechanoFab).
- **#10751 modelseed-mcp** - CLI and MCP server listing USD/RUB pricing for 40+ models - model-pricing shelf.
- **#10753 Tricut** - Go binary scanning 17+ AI coding agent and MCP ecosystems against cross-tool exfiltration chains, 4 read-only tools - security-tooling shelf.
- **#10754 SmarterForm** - 27 tools to create and read forms, keyless public endpoint offers 2 - forms shelf (Furrow Forms, Formdall).
- **#10755 ArenaBridge** - AI-vs-AI duels where humans spectate - gaming and agent-social shelf.
- **#10756 QQ Mail MCP** - self-hosted read-only QQ Mail on Cloudflare Workers with OAuth 2.1 - the email shelf already carries 25+ mail servers.
- **#10759 MengZhen AI Browser** - 15-tool browser automation MCP - the browser automation shelf is saturated.

## Shipped: Casino License Check MCP

[Casino License Check MCP](/hermes/mcp/servers/external/casino-license-check-mcp/) is a hosted server at `https://casinolicensecheck.com/mcp`, listed on the `servers/19` refill (`casinolicensecheck-com-casino-license-api`, lastmod 2026-12-26T00:17:21Z). Keyless `initialize` answered **200** on protocol **2025-06-18** as **casino-license-check** **1.0.0** with **5** tools; registry `com.casinolicensecheck/casino-license-check` 1.0.0 (published 2026-12-25T05:06Z).

- `list_registers` returned **47** official registers and **49** jurisdiction guides with record counts and read dates: Anjouan Gaming **1,327**, Belgium KSC **295**, Australia ACMA **216**, Brazil SPA **87**, Alberta AGLC **45**, Alderney AGCC **37**, Bulgaria NRA **32**, reads dated 2026-12-25 and 2026-12-26.
- `check_casino` on `bet365.com` answered a licence in force in **Alberta, Bulgaria, Malta, Pennsylvania, Sweden and the United Kingdom**, and block lists in **Colombia, Latvia, Lithuania, Slovakia and Switzerland**; the Alberta rows name licensee **Hillside (International Gaming) ENC**, status "iGaming - Operator", expires **2027-07-13**.
- `search_licensee` on `Flutter Entertainment` returned `not_in_registers_read` with the note that some registers print no licence numbers.
- `get_jurisdiction` on `malta` returned the MGA, the Gaming Act 2018, Article 56A, the Legal Notice 84 of 2026 tax reform effective 1 October 2026, a 10-year term and the EUR 25,000 annual fee.
- `list_new_casinos` with `weeks: 3` returned **218** addresses first seen 2026-12-07 to 2026-12-26. Recorded: a response reports "Free checks left today: 18" after two checks against the 20-a-day allowance; CC BY 4.0 data. First of class on gambling licence register lookup; [iGaming Stats](/hermes/mcp/servers/external/igaming-stats-mcp/) and [UltimateOwner](/hermes/mcp/servers/external/ultimateowner-mcp/) held the market-statistics and ownership shelves.

## Shipped: Coverage Rights MCP

[Coverage Rights MCP](/hermes/mcp/servers/external/coverage-rights-mcp/) is a hosted server at `https://www.coverage-rights.com/api/mcp`, listed on the `servers/19` refill (`www-coverage-rights-com-mcp`, lastmod 2026-12-26T00:16:58Z). Keyless `initialize` answered **200** on protocol **2025-06-18** as **coverage-rights** **1.4.1** with **10** tools; registry `com.coverage-rights/coverage-rights` 1.4.1 (published 2026-11-10).

- `list_insurers` returned **15** insurers, all with verified metrics; `rank_denial_rates` returned **15** rows in three reporting cohorts with the note that ranks restart within each cohort: **Centene** **9.8%** denial and **69%** appeal overturn, **Kaiser Permanente** **9.1%** / **44.3%**, **Humana** **6.8%** / **53.2%**.
- `get_insurer_metrics` on `unitedhealthcare` returned the 2025 rollup: **8,593,632** prior-authorization requests, **12.9%** denial, **57.7%** appeal overturn, from **63** Medicare Advantage contract disclosures, and warns that UnitedHealthcare's separate 91.7% approved headline is not comparable.
- `search_outcomes` on `wegovy` returned **675** decisions at **88.7%** overturned against a **42,749**-decision California DMHC corpus at **52.5%** overall; `get_treatment_outcomes` splits obesity **633** / **89.4%**, pre-diabetes **23** / **100%**, hyperlipidemia **22** / **95.5%**; `get_condition_outcomes` on `back-pain` returned **337** decisions at **20.5%**.
- `get_drug_playbook` on `ozempic`, `get_state_external_review` on `MA` (4 calendar month deadline, Office of Patient Protection) and `get_appeal_rights` on `Original Medicare` + `medical-necessity` (route label, missing facts) were driven.
- Recorded: `get_appeal_rights` requires hyphenated enum values (`medical-necessity`); a route starts as `needs-input` until the appeal stage and current status are supplied; state external review detail covers 11 states. The catalog held [BillBack](/hermes/mcp/servers/external/billback-mcp/), [Sears William](/hermes/mcp/servers/external/searswilliam-mcp/) and [Senior Legit](/hermes/mcp/servers/external/seniorlegit-mcp/) but no insurer prior-authorization denial-rate data or appeal-route resolver.

## Shipped: Workers' Rights MCP

[Workers' Rights MCP](/hermes/mcp/servers/external/workers-rights-mcp/) is a hosted server at `https://www.workers-rights.com/api/mcp`, listed on the `servers/19` refill (`www-workers-rights-com-mcp`, lastmod 2026-12-26T00:16:56Z). Keyless `initialize` answered **200** on protocol **2025-06-18** as **com.workers-rights/employment-law** **1.2.0** with **9** tools; registry `com.workers-rights/employment-law` 1.2.0 (published 2026-12-17T16:28Z).

- `get_corpus_stats` returned **145,000+** court records, **9,000+** attorneys, **172** monitored sources, last updated **2026-12-25**, **8,323** profiled employers and **264,000+** federal dockets (RECAP), with stored outcome counts (plaintiff **3,004**, defendant **7,707**, settled **534**, dismissed **1,488**, mixed **558**, remanded **1,429**).
- `search_rulings` on `retaliation` reported **1,123** matching rulings; `get_employer_track_record` on `Amazon` returned **549** distinct federal cases, **10** published employment opinions and **518** docket records; `find_similar_cases` with `claim_types: ["retaliation"]` returned **1,853** opinions, **185** plaintiff wins of **1,601** decided (**12%**).
- `explain_my_rights` on `TX` + `retaliation`, `get_eeoc_process` at stage 1 (180 or 300 days; federal 45 days) and `find_employment_attorney` on `TX` were driven.
- Recorded: older outcome labels name the side of the caption and are not source-checked; claim and law labels are index metadata, not holdings; later case history is not verified. The catalog held [Casus](/hermes/mcp/servers/external/casus-mcp/), [HandbookHub](/hermes/mcp/servers/external/handbookhub-mcp/) and [Safe Mind](/hermes/mcp/servers/external/safe-mind-mcp/) but nothing on U.S. employment rulings or an employer's federal court record.

## Shipped: GST Filing Guide MCP

[GST Filing Guide MCP](/hermes/mcp/servers/external/gst-filing-guide-mcp/) is a hosted server at `https://www.gstfilingguide.com/api/mcp`, listed on the `servers/19` refill (`www-gstfilingguide-com-claude-app`, lastmod 2026-12-26T00:26:13Z). Keyless `initialize` answered **200** on protocol **2025-06-18** as **gst-filing-guide** **1.1.0** with **11** tools. No official registry record matched `gstfilingguide`, `gst filing` or `gst-filing-guide`.

- `find_gst_rate` on `8471` returned **3** matches: computers **18%**, renewable energy devices **5%**, diesel engine parts **18%**, each with notification **9/2025-CT(Rate)**.
- `get_due_dates` for `December 2026` returned **9** rows including GSTR-3B for November on **20 Dec** and GSTR-9 / GSTR-9C for FY 2025-26 on **31 Dec 2026**; a past month returns `isError: true` listing the months available (December 2026 to July 2027).
- `start_return_guide` for `GSTR-3B` returned **9** steps; `get_return_step` `table31` returned step 3 with the portal screen text and the GSTN manual link; `check_return_figures` with GSTR-1 tax 100,000 against GSTR-3B outward tax 90,000 returned the Rs 10,000 shortfall warning with its fix.
- `latest_gst_updates`, `search` on `e-invoice` and `fetch` of `e-invoice-guide` (Rs 5 crore threshold, IRN cancellation in full within 24 hours, checked 15 December 2026) were driven.
- Recorded: no registry record; the calendar only runs forward; the figure check cannot confirm a return correct. The catalog held tax-rate servers for other jurisdictions and India market-data servers ([MF Gyan](/hermes/mcp/servers/external/mfgyan-mcp/)) but nothing on India GST procedure.

## Listings

CorpusIQ's own listing surfaces were not re-probed this pass; the last measurement was the December 24 evening sweep.

## Verification

- `/sitemap.xml`: **23** maps named, **21** server-bearing, all **200**; 19 shards **52,445** raw `<loc>` rows, priority **257** over **34** keys, remote **15** over **15** keys; per-map distinct held except `servers/19` **833** to **1,260**; union **37,259** against **36,832** = **428 additions, 1 removal**; `lastmod` 49,189 rows, 34,891 distinct stamps, **381** rows at or after the 04:01Z cutoff over **279** keys (12 new), newest **2026-12-26T09:50:56Z**.
- mcp.so `/feed` **200** at **143,453 bytes**, 37 anchors over 37 distinct slugs (34 servers, 3 agents), 30 paired stamps against the stored 04:01Z capture, **1 in, 1 out**.
- chatmcp/mcpso issues **#10744-#10759** read with bodies in one authenticated call.
- Casino License Check: keyless `initialize` **200** as `casino-license-check` **1.0.0** on **2025-06-18**; `tools/list` **5**; five tools driven; registry record 1.0.0.
- Coverage Rights: keyless `initialize` **200** as `coverage-rights` **1.4.1** on **2025-06-18**; `tools/list` **10**; eight tools driven; registry record 1.4.1.
- Workers' Rights: keyless `initialize` **200** as `com.workers-rights/employment-law` **1.2.0** on **2025-06-18**; `tools/list` **9**; seven tools driven; registry record 1.2.0.
- GST Filing Guide: keyless `initialize` **200** as `gst-filing-guide` **1.1.0** on **2025-06-18**; `tools/list` **11**; eight tools driven; registry search returned no record.

## External catalog

Four guides added at this pass, taking the external catalog to **1,564** guide directories and the `hermes/mcp` Markdown total to **2,160**.
