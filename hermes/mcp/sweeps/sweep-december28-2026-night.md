---
title: "MCP Server Discovery - December 28, 2026 (Night)"
description: "Night sweep: shard 20 fills to 297 with 146 additions, a flat feed, eighteen filings, two guides: Neuramance Verify and GulfTender Radar."
category: "Research"
added: 2026-12-28
source: "mcpservers.org /sitemap.xml index read 2026-12-28 at 10:01Z (03:00 MST Dec 28) naming twenty-four maps; all 24 maps read the same minute; mcp.so /feed read at 10:01Z at 128,902 bytes and compared card-for-card against the 04:01Z capture; chatmcp/mcpso issues #10898-#10915 read with bodies in one authenticated call; https://verify.neuramance.com/mcp and its five tools called the same hour; github.com/Foxtrot425/gulftender-radar-mcp cloned and driven over stdio the same hour; the World Bank WDS v3 queries the live tool builds reproduced with curl the same hour; official registry records com.neuramance.verify/compliance 1.0.1 and eight sibling com.neuramance.* records read the same hour"
tags: [mcp, discovery, sweep, night, compliance, ofac, leie, npi, sec, federal-register, procurement, uae, gcc, tender, queue, shard-20]
last_updated: "2026-12-28"
---

# MCP Server Discovery - December 28, 2026 (Night)

**The 03:00 MST tick owns the delta since the 21:00 MST evening capture at 04:01Z, about six hours. Shard 20 kept filling - 151 to 297, 146 additions, no removals - all but nine of them stamped inside the same 00-hour wave the evening pass saw open. The feed was flat, the queue ran eighteen filings, and two earned guides: Neuramance Verify and GulfTender Radar.**

```
Window:        2026-12-28T04:01Z (21:00 MST Dec 27 evening capture) to 2026-12-28T10:01Z (03:00 MST Dec 28 read), about 6 hours
Documents:     24 maps named, 22 server-bearing (twenty shards, priority, remote)
Raw:           53,503 shard <loc> rows (against 53,354) plus priority 263 and remote 15
Union:         38,296 keys against 38,150 = 146 additions, 0 removals (shards + priority)
Stamps:        50,271 lastmod rows, 35,934 distinct stamps; 454 rows at or after the 04:01Z cutoff over 323 keys, newest 2026-12-28T08:59:43.602Z
Feed:          200 at 128,902 bytes, 37 anchors over 37 distinct slugs (35 servers, 2 agents), 30 stamps, 0 in, 0 out
Queue:         #10898-#10915, 18 filings
Shipped:       2 servers with guides
```

## The directory: shard 20 fills to 297

`/sitemap.xml` names the same **24** maps: twenty numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml`. All answered **200**. The twenty shards hold **53,503** raw `<loc>` rows against **53,354**; `priority-servers.xml` **263** raw rows over **34** keys and `remote-mcp-servers.xml` **15** rows over **15** keys; `static.xml` 814 rows and `skills.xml` 13,124 rows, both unchanged.

Per-shard distinct counts on the locale-stripped key, with the 04:01Z value first:

| Shard | 04:01Z | 10:01Z | Change |
|---|---|---|---|
| servers/1 | 1,987 | 1,987 | 0 |
| servers/2 | 1,990 | 1,990 | 0 |
| servers/3 | 1,994 | 1,994 | 0 |
| servers/4 | 1,999 | 1,999 | 0 |
| servers/5 | 1,996 | 1,996 | 0 |
| servers/6 | 1,999 | 1,999 | 0 |
| servers/7 to /18 | 2,000 each | 2,000 each | 0 |
| servers/19 | 2,000 | 2,000 | 0 |
| servers/20 | 151 | 297 | +146 |

Raw `<loc>` counts churned in nineteen of the twenty shards (servers/10 lost 24 raw rows and servers/7 gained 19) while every per-shard distinct count held but `servers/20`, which took all **146** additions and lost nothing. The union holds at **38,296** keys against **38,150** = **146 additions, 0 removals**.

**The 146 additions are the tail of the same publish wave, not 146 products.** 137 carry a `lastmod` between **00:36:30Z** and **00:43:00Z** - the same 00-hour band the evening pass recorded for its 398 - and 9 arrive later: five at 01:10Z to 03:57Z (ofxdesk-mcp, mortisbox, linkedin-ad-library-mcp, rook, stepthrough-directories-mcp) and four after the cutoff at **06:01:46Z** to **06:02:46Z** (sentrama-mcp, dialfar-mcp, quickpod-mcp, fama-plugin). Composition: **117** single-segment slugs and **29** owner/repo slugs, with two authors submitting twice (cyanbaol 2, rbreen983 2).

**Fleets, held as one line each:** the `pen-160-workers-dev` ten (aiact-guard, bik-batch, cbam-vault, cra-sbom, efti-guard, fgas-guard, invoice-xml, med-xml, platform-xml, sustainability-xml - EU compliance engine shelf), the `sparrowplugins-com-docs` five (calibrationdue, contractnotice, inspectiondates, retainage, truckingfilings - filing-deadline shelf), thirteen French Amazon-affiliate comparison sites ending `-fr` (affleureuse.fr, cloueuse.fr, sauteuse.fr and ten more, with affiliate links on the page read), the five `bowmark-ai-sites` pages (browser-automation shelf, held there the day before), four `apify-com` actor pages (Apify actor shelf), two `alpenglow-ai-products`, two `cyanbaol`, two `rbreen983/stepthrough`.

**Traced to a prior disposition:** zerooracle-mcp (#10858), clearinvo-com (#10861), n-asuy/shadb-mcp (catalogued Dec 27), prooofs-dev (#10847), quickpod (feed hold), raqim-pro (#10827), sentrama-mcp (feed hold), transcriptfeed-com (#10881), upvotepulse (#10880), transcribeavideo-com-developers (#10443), wpagent-dev (prior hold), icedracon/aidrive (#9534). Four fresh reads: 3dbuilds-org is an image-to-3D generator (media-generation shelf), dialfar/dialfar-mcp answered **401** `missing authorization header` (voice-calling shelf, carried by VoixCall; vendor page lists 16 tools, OAuth or an API key, and a keyless docs server `com.dialfar/docs`), pmoorcraft/fama-plugin is a link-building outreach agent (SEO shelf saturated, BacklinkGPT and GWG SEO precedence), liongpu/rook is a Rust headless browser (browser-automation shelf). **The remaining wave cohort is held with those shelves named.**

## The feed: flat, 0 in 0 out

`/feed` answered **200** at **128,902** bytes against 128,895 at 04:01Z. The **37** anchors over **37** distinct slugs (**35** servers, **2** agents) and the **30** paired stamps were card-for-card identical to the 04:01Z capture - a 7-byte render difference, no arrivals and no departures.

## The queue: 18 filings, two shipped

The queue ran **#10898-#10915**, 18 filings after the evening pass closed at #10897, read with bodies in one authenticated call. Two were catalogued; 16 were held with the shelf named.

**Shipped, with a guide:**

- **#10911 GulfTender Radar** (`Foxtrot425`) - see below.
- **#10912 Neuramance Verify** (`neuramance`) - see below.

**Held, with the shelf named:**

- **#10898 Laenuraha.ee** (`meelis545`; `ee.laenuraha/mcp-server`) - keyless 200 as `laenuraha` 1.0.0, 3 tools, Estonian consumer-lender requirements; the consumer-lending shelf carried by laen24 (#10852) and Credit Season (#10896).
- **#10899 OpenZebra** (`yqy624`) - local stdio Rust engine for construction CPM schedules and AutoCAD DXF; the construction and CAD shelf.
- **#10900 Agent Web Toolkit** (`arphyiii-hub`) - seven web utilities (page extract, table extract, SEC EDGAR financials and filings, site analysis, dependency audit, domain trust); the web-reader and data-aggregator shelf.
- **#10901 EveryNurseJob** (`Udbhav8`; `io.github.Udbhav8/everynursejob`) - keyless 200 as `everynursejob` 1.1.0, 4 tools, US nursing jobs; the jobs shelf carried by NursingJobs.Now.
- **#10902 Apitory Skill Finder** (`Apitory`; `com.apitory/skill-finder`) - keyless 200 as `apitory-skill-finder` 1.1.0, 3 tools, 300 skills; the skills directory shelf.
- **#10903 CISA KEV Catalog List2 Scraper** (`benthepythondev00`; `io.github.benthepythondev00/cisa-kev-catalog-list2-scraper`) - an Apify actor page; the Apify actor shelf.
- **#10904 Outfia** (`lixunemail-svg`; `io.github.lixunemail-svg/outfia-mcp`) and **#10907 Outfia** (`outfia-io`; `io.outfia/mcp` 1.0.1) - one product filed twice; initialize **401** with `WWW-Authenticate` naming `https://api.outfia.io/.well-known/oauth-protected-resource`; the media-generation shelf, saturated.
- **#10905 Align** (`kevinflynn0503`) - desktop MCP client and worktree coordinator for parallel coding agents; the developer-tooling shelf.
- **#10906 Claufari** (`StopBanning`; `io.github.StopBanning/claufari`) - drives the user's own Safari; the browser-automation shelf.
- **#10908 OpenBuild Website Templates** (`Code-Crew-Developers`; `fun.openbuild/templates`) - keyless 200 at `/mcp/open` as `openbuild-website-templates` 1.0.0, 9 tools; the website-template shelf.
- **#10909 LAMBDAR Studio** (`Code-Crew-Developers`; `pro.lambdar/studio`) - initialize **401** `WWW-Authenticate Bearer resource_metadata` with `scope="mcp"`; video generation; the media-generation shelf, saturated.
- **#10910 Bonnie Codes** (`joefatora`; `io.github.Bonnie-Builds/codes`) - initialize **401** `Sign in to Bonnie to use this server.`; agent memory and code scanning; the developer-tooling shelf.
- **#10913 Rodinia** (`getrodinia`; `io.github.getrodinia/rodinia`) - initialize **401** `Sign in to Rodinia to use this.`; one hosted server over Google Ads, GA4, Search Console, Meta, Shopify, Klaviyo and QuickBooks with approved writes; the all-in-one aggregator shelf.
- **#10914 AGNTBUY Japan** (`AGNTBUY`; `io.github.AGNTBUY/agntbuy-jp`) - keyless 200 as `agntbuy-jp` 1.1.0, 5 tools (cost comparison in Japanese); the cost-comparison and LLM-pricing shelf.
- **#10915 Listlis** (`quiteliderally`; `com.listlis/mcp`) - initialize **401** with `WWW-Authenticate Bearer resource_metadata="https://mcp.listlis.com/.well-known/oauth-protected-resource/mcp"`; a keyboard-first outliner; the productivity and notes shelf.

## Shipped: the two guides

### Neuramance Verify MCP

[Neuramance Verify MCP](/hermes/mcp/servers/external/neuramance-verify-mcp/) is a keyless-capable hosted server at `https://verify.neuramance.com/mcp`, filed as chatmcp/mcpso **#10912** (`com.neuramance.verify/compliance` **1.0.1**, published 2026-12-28T09:17:08Z, against serverInfo **1.0.0**).

- Keyless `initialize` **200** as **neuramance-verify** **1.0.0** on protocol **2024-11-05**; keyless `tools/list` **200** with **5** tools: sanctions (OFAC SDN/ALT + BIS CSL), healthcare (HHS OIG LEIE + NPI), SEC XBRL facts, FDA NDC and 510(k), Federal Register CFR.
- `verify_sanctions_ofac_bis` on **Gazprombank**, **Severstal** and **Siemens AG** returned CLEAR **3** at `top_match_score` **0.0**; on the listed names **GAZPROMBANK JOINT STOCK COMPANY**, **PUBLIC JOINT STOCK COMPANY SEVERSTAL**, **WAGNER GROUP** and **SBERBANK** it returned EXACT_MATCH at **1.0** (match counts 5, 4, 3, 1; OFAC-17016, OFAC-37503, OFAC-22543). Snapshot: OFAC SDN **19,635** entries, BIS CSL **26,390**, **46,025** indexed; latency **3.91 ms**.
- `verify_healthcare_oig_npi` returned CLEAR for **Mayo Clinic** (MN, NPI 1881018208 resolved, registry status **A**), **EXCLUDED_EXACT_NPI** for NPI **1972902351** (101 FIRST CARE PHARMACY INC, type 1128b8, 2022-03-20) and **EXCLUDED_EXACT_NAME** for **184TH STREET PHARMACY CORP** (type 1128a1, 2018-04-19). LEIE meta: **84,316** exclusions, **9,116** with an NPI, file dated 2026-12-10.
- `verify_sec_xbrl_facts` on **AAPL** returned the FY2026 10-K (filed 2026-11-03, accession 0000320193-26-000026) **VERIFIED_BALANCED** with `equation_delta_cents` **0**: assets **404,548,000,000.00**, liabilities **292,455,000,000.00**, equity **112,093,000,000.00**; on **MSFT** the Q1 FY2027 10-Q: assets **779,403,000,000**, liabilities **308,894,000,000**, equity **470,509,000,000**.
- `verify_federal_register_cfr` on *sanctions* returned document **2026-19678** (*Sanctions Penalties Regulations*, Rule, 2026-09-25); `verify_fda_ndc_510k` returned `isError` - paid per call via a Glama Router link, not in the keyless tier.
- Defects recorded in the guide: the short-name recall gap (CLEAR at 0.0 on Gazprombank and Severstal), a four-subject call silently dropped the fourth at the 3-subject free cap, SEC calls returned HTTP **429** on repeat, protocol 2024-11-05, and registry 1.0.1 against serverInfo 1.0.0. Nine `com.neuramance.*` registry records appear across the two days; FilingPulse was held earlier.

### GulfTender Radar MCP

[GulfTender Radar MCP](/hermes/mcp/servers/external/gulftender-radar-mcp/) is a MIT local stdio server from `github.com/Foxtrot425/gulftender-radar-mcp` (created 2026-12-28T08:08:49Z, 0 stars), filed as chatmcp/mcpso **#10911**; no registry record.

- Cloned and driven over stdio with `node --experimental-strip-types` (package declares node >= 24; ran on 22.23.4); `initialize` **200** as **wolfpack-gulftender-radar-mcp** **1.0.0** on protocol **2025-03-26**, `tools/list` **200** with **3** tools.
- `parse_gcc_tender_notice` on an RTA notice (AED 2,400,000, 3%) returned `DUBAI_ESUPPLY`, **ICT_AI_CYBER**, `requiredBidBondAed` **72000**, document fee 1000, deadline 2027-01-08; on a DEWA notice `USD 1,770,000` converted at 3.6725 to **6,500,325 AED** with a **325,016** bond; on an ADGPG notice returned `requiredBidBondAed` **90000**, `hoursUntilDeadline` 50, `isUrgent72h` true.
- `evaluate_gcc_bid_gonogo` returned **NO_GO_BID_BOND_LIMIT** (readiness 25) at a 50,000 AED facility, **CONDITIONAL_GO** (78) at 500,000, **NO_GO_ICV_MISSING** (35) without an ICV certificate, and **STRONG_GO** (88) on the DEWA notice with ICV and 500,000, plus a Slack brief.
- Defects recorded in the guide: `list_live_mena_procurement_notices` returned `{"items": []}` and the World Bank WDS `docty_exact=Procurement Notice` query it builds answers `total: 0` (Procurement Plan returns 145,888); `hoursUntilDeadline` is computed against a hard-coded reference time `2026-12-28T12:00:00+04:00`; the portals named in the README appear only in the portal-detection regex.

## Outcome

**Two guides and one sweep page shipped.** The catalogue index, the sweeps index, PROGRESS.md and the four `.last-sweep` stamps moved with them. The shard-20 wave is dispositioned as one cohort with its fleets and shelves named, and the eighteen filings carry their dispositions.
