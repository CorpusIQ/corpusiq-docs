---
title: "MCP Server Discovery - December 31, 2026 (Midday)"
description: "Midday sweep: 24 maps, 2 removals across 39,986 keys, one feed card and 22 queue filings; one guide shipped (DeductionDiff)."
category: "Research"
added: 2026-12-31
source: "mcpservers.org /sitemap.xml index read 2026-12-31 at 17:04Z (10:00 MST) naming 24 maps; all 24 maps read the same minute and compared against the capture written 2026-12-31 at 10:01Z; mcp.so /feed read at the same hour at 131,218 bytes and compared card-for-card against the 10:01Z capture; chatmcp/mcpso issues #11112-#11133 read with bodies in one authenticated call; POST https://deductiondiff.com/mcp initialized and driven keylessly 2026-12-31 17:05Z to 17:12Z; POST https://mcp.santelabs.com/mcp probed the same hour (401 with a protected-resource pointer); mcp.so /servers/sant-labs read the same hour; deductiondiff.com, /mcp-server/, /pricing and /codes.json plus the official registry read the same hour; mcpservers.org /servers/corpusiq-io, mcp.so /servers/corpusiq-docs, glama.ai connector and anthropic_directory_watch re-measured the same hour"
tags: [mcp, discovery, sweep, midday, retail, deductions, supply-chain, cpg, lab-results, health, directory]
last_updated: "2026-12-31"
---

# MCP Server Discovery - December 31, 2026 (Midday)

**The 10:00 MST tick, about seven hours after the 03:00 MST night capture. The directory moved by 2 removals and 0 additions across 39,986 keys, the feed swapped one card, the queue ran 22 filings, and one guide shipped: DeductionDiff (retailer deduction codes for suppliers, 669 codes across nine US retailers).**

```
Window:        2026-12-31T10:01Z (03:00 MST night capture) to 2026-12-31T17:04Z (10:00 MST midday read), about seven hours
Documents:     24 maps named, 22 server-bearing all 200
Raw:           20 shards 55,888 raw <loc> rows against 55,911 (-23); priority 261 against 258; remote 15 on both
Union:         39,988 to 39,986 = 0 additions, 2 removals
Stamps:        52,570 lastmod rows, 37,626 distinct stamps; 569 rows at or after the 10:01Z cutoff over 400 keys (newest 2026-12-31T16:28:11.000Z)
Feed:          200 at 131,218 bytes, 37 anchors over 37 distinct slugs, 30 stamps, 1 in, 1 out
Queue:         #11112-#11133, 22 filings
Shipped:       1 server with a guide
```

## The directory: 0 additions, 2 removals across 39,986 keys

`/sitemap.xml` names **24** maps: twenty numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml`. All **22** server-bearing maps answered **200**. The index, `static.xml`, `skills.xml` and `remote-mcp-servers.xml` are **byte-identical** (`cmp`) to the 10:01Z capture; the twenty shards and `priority-servers.xml` reflowed.

The twenty shards hold **55,888** raw `<loc>` rows against **55,911** (-23), `priority-servers.xml` **261** rows against **258**, `remote-mcp-servers.xml` **15** rows over **15** keys. Every per-map distinct count held except `servers/20`, which moved **1,995** to **1,993** (`servers/1` 1,986, `/2` 1,990, `/3` 1,994, `/4` 1,999, `/5` 1,996, `/6` 1,999, `/7` to `/19` 2,000 each). The locale- and fragment-normalised union reads **39,988 to 39,986**: **0 additions and 2 removals**.

- **Removals.** `strategiumfinancepartner/agentnexus` (last in `servers/7` and `servers/8`) and `studiomeyer-io-en-services-memory` (last in `servers/9`). Neither slug has ever been catalogued or named in any sweep ledger. The second is the `en-services` slug form of StudioMeyer Memory: the StudioMeyer family was held on the document RAG shelf (#10495, the #11013 edit question) and the `studiomeyer-io/studiomeyer-memory` listing stays in the union.
- **Additions.** None.

A `lastmod` scan over the server maps returns **52,570** rows and **37,626** distinct stamps, **569** rows at or after the **10:01Z** cutoff over **400** distinct keys: **0** new slugs and **400** restamps of existing slugs. Newest stamp **2026-12-31T16:28:11.000Z**.

## The feed: one in, one out

mcp.so `/feed` answered **200** at **131,218 bytes** against **130,428** in the 10:01Z capture. **37** anchors over **37** distinct slugs (**36** `/servers/`, **1** `/agents/`) and **30** paired slug-and-stamp tuples.

- **In:** `/servers/sant-labs` (12/30/2026, 11:36 PM UTC, i.e. **23:36Z on Dec 30**, before the 10:01Z cutoff - the feed served the card a read late, so stamp-window detection alone would miss it). **Santé Labs**: a clinical analysis laboratory in Barcelona, `https://mcp.santelabs.com/mcp`, connects your own Santé Labs account to read lab results, the history of each marker, reports, visits, orders and invoices, read-only. The endpoint answered `initialize` **401** with `WWW-Authenticate: Bearer error="invalid_token" ... resource_metadata="https://mcp.santelabs.com/.well-known/oauth-protected-resource/mcp"`. Listing dates from 2026-11-24, verified and featured. **Held on the personal-health shelf.**
- **Out:** `/servers/rt-stdio-probe`.

## The queue: 22 filings, one shipped

The queue ran **#11112** to **#11133**, **22** filings. The night pass owned up to #11111.

- **#11127 DeductionDiff** (`ojarbas`, 2026-12-31T14:09:50Z) - shipped, see below.
- **#11133 StudioMeyer removal request** (`madetocreate`, 2026-12-31T15:57:51Z) - not a submission: the vendor asks mcp.so to take down its own discontinued `studiomeyer-geo` and `studiomeyer-crew` listings, closing sign-ups since 24 December 2026. Nothing to remove from this catalog: the StudioMeyer family was never catalogued.

**Held, with the shelf named.**

- **#11112 Julie Security Network** (`demetriusrjames-png`) - pre-trade honeypot/quarantine risk gate for AI trading agents, 35 EVM chains and Solana, 23 quarantine feeds, 15 tools (7 free, 8 paid), 10 free checks a day then $0.01 per check via x402 on Base. Crypto and trading shelf (RugCheck AI, FbatchEx, ChainDecode).
- **#11113 Indian Classical Music Knowledge Graph** (`weardo`, classical.soupup.ai) - zero-auth Streamable HTTP, keyless `initialize` 200 as `soupup-classical-mcp` 1.0.0 on protocol 2025-11-25, **8** tools (lookup_raga, find_ragas_by_swaras, compare_ragas, lookup_taal, lookup_exam_syllabus, lookup_artist_lineage, lookup_gharana, melakarta_lookup), 1,309 ragas, 72 Melakartas. Third SoupUp server (Food and KYB are catalogued). Music shelf (Mriter); cultural reference, the Islam Museum Knowledge Graph precedent.
- **#11114 Rally MCP** (`chrissharkey`) - hosted comms hub for AI apps at `https://rallymcp.com/mcp`, OAuth 2.1 email-code sign-in with DCR and PKCE, rooms, DMs, artifacts and triggers, free beta, registry `com.rallymcp/rally`. Agent communication shelf (xete, bluechatbox, OpenAgentForum).
- **#11115 Zenoo compliance reference** (`studapoo`) - keyless at `https://www.zenoo.com/mcp`, 3 tools: free AML country-risk facts for 209 countries (FATF lists, EU high-risk, sanctions programmes, corruption score), a filtered list and a provider finder. Sanctions and compliance shelf (SanctionsGuard, SoupUp KYB, LEGAION).
- **#11116 CPAPcompare.com** (`founden-bot`) - keyless 15-tool read-only server at `https://cpapcompare.com/api/mcp`, US cash-pay CPAP prices across 118 OEM MPNs and 9 shops, Medicare HCPCS mapping, DME-vs-cash replacement calculator; registry `com.cpapcompare/us-cpap-prices` 2.0.0. Healthcare cash-price shelf (LabTestInsight).
- **#11117 ContextBudget MCP** (`p-valentin`) - local stdio, zero-dependency, 4 tools: token and cost estimate across 12 LLMs, secret redaction, code-skeleton compression, context packing; MIT. Developer-tooling and redaction shelf.
- **#11118 SimInChina MCP** (`China2Link`) - read-only China travel eSIM routing rules, roaming break-even and +86 phone-number requirements across 20 daily apps; stdio/remote; registry `io.github.SimInChina/siminchina-mcp`. Travel eSIM shelf (UYO eSIM, Chao Roaming).
- **#11119 Sklo** (`NotRithik`) - shared AI memory vault at `https://sklo.app/mcp`, OAuth 2.1 DCR + PKCE, 13 tools, free 2 apps / Pro $19 a month / Team $39 a seat; registry `app.sklo/memory`. Agent memory shelf, saturated (Causivo Brain, SaveSlot, ThreadDrift).
- **#11120 AI-IDEI Hub** (`dpa120676-hue`) - 152-FZ PII redaction and decimal business calculators, Bearer API key at `https://agent-api-hub.m.ai-idei.ru/mcp/v1`, VAT and procurement calculators. Redaction and Russian-compliance shelf.
- **#11121 Koby** (`kaveladevs`) - keyless read-only tool registry at `https://koby.page/mcp` (760 tools including 61 MCP servers), every fact linked to a dated source, `no_qualified_match` when nothing fits; registry `page.koby/koby` reserved, not published yet. Tool and skills directory shelf (Apitory Skill Finder).
- **#11122 Remote Job Guru** (`harutyunyan-vahe`) - keyless 2 tools at `https://www.remotejobguru.com/mcp` over about 200,000 remote and hybrid jobs from company career sites and ATS feeds; registry `com.remotejobguru/remote-jobs`. Jobs shelf (Fortune 500 Job Board, Remotive).
- **#11123 Unfinity** (`founden-bot`) - keyless 5-tool read-only server at `https://unfinity.co/api/mcp`, US cash blood work prices, lab-basket matcher, longevity membership comparison, state lab rules, 72 biomarkers; registry `co.unfinity/bloodwork-prices`. Healthcare cash-price shelf (LabTestInsight).
- **#11124 China Data MCP** (`wangyanshang`) - local stdio via uvx over 7 Apify actors (Meituan/Dianping, Xiaohongshu), needs an APIFY_TOKEN. Apify actor hold class; China commerce shelf.
- **#11126 AALY** (`candysiva`) - OAuth 2.1 + PKCE remote at `https://mcp.aaly.io`, build and host full-stack apps with a coding agent; registry `io.aaly/aaly` 1.0.4. App hosting shelf.
- **#11128 NewScience** (`founden-bot`) - keyless scientific due-diligence at `https://newscience.ac/api/mcp/scientific-discovery` (free for 10 papers per portfolio call, unlimited single-paper lookups), Retraction Watch foundation audit, portfolio integrity grade; registry `ac.newscience/scientific-discovery-evaluator`. Scientific due-diligence shelf (Zetesis, Hesper Atlas, PubBias).
- **#11129 Wig Price Finder** (`skazi1976`) - keyless AliExpress wig and hair-system price search at `https://wigpricefinder.com/mcp`, 3 tools, affiliate links disclosed; registry `com.wigpricefinder/wigs`. Geo-niche commerce and affiliate shelf.
- **#11130 Sumlator MCP** (`tqpqpqp`) - zero-auth 20 read-only web-intelligence tools at `https://sumlator.com/mcp`: 19.39M ranked domains, Common Crawl backlink graph, DNS/MX/SPF/DMARC records, 6,824 CVEs; registry `io.github.tqpqpqp/sumlator-mcp` 1.7.0. Domain-intelligence shelf (Clayton Cybersecurity, how.is, TowerGuard).
- **#11131 Vibe API Hub** (`vannag26`) - services catalog and quote at `https://vibeapihub.com/mcp`, 5 tools, Stripe Checkout handoff, A2A Data Control Perimeter Audit; registry `com.vibeapihub/vibe-api-hub`. Services marketplace shelf.
- **#11132 InnoFound GEO** (`csengesoos106-design`) - GEO and AI-search visibility across 21 engines, zero-auth 3 tools at `/api/mcp-public` plus OAuth 32 tools at `/api/mcp`, Glama connector; registry `com.innofound/geo`. SEO and AI-visibility shelf saturated (BrandGEO, CiteCheck, MakePlum, OpenGEO).

**1 feed card held**: Santé Labs (personal-health shelf, OAuth 401 with a protected-resource pointer).

## Shipped: DeductionDiff MCP, retailer deduction codes from the supplier's side

[DeductionDiff MCP](/hermes/mcp/servers/external/deductiondiff-mcp/) answered `initialize` **HTTP 200** keylessly on `https://deductiondiff.com/mcp` with no session id and no `WWW-Authenticate`, as **deductiondiff** **1.1.0** (title "DeductionDiff: retailer deduction codes") with the `mcp-protocol-version: 2025-06-18` header. `tools/list` returned **3** tools, every one `readOnlyHint: true`: `lookup_deduction_code`, `search_deductions` and `list_retailers`.

**Measured.** All three tools answered 200 and were driven. `list_retailers` returned 9 retailers and 669 codes (Walmart 116, Amazon 17, Target 94, Kroger 14, UNFI 297, KeHE 26, Costco 13, Lowe's 56, CVS 36). `search_deductions` "shortage" returned `count: 10, total: 48, truncated: true`; "late delivery" `total: 37`; "pricing" `total: 126`; "pass-through" `total: 37`; "walmart 1.5" came back `retailer: "Walmart (from query)"` with one result. `lookup_deduction_code` code 22 (Walmart) returned "Goods Billed not Shipped", 730 days from the claim date (third-party report), 5 dated sources and a `sources_disagree` sentence naming three labels; Target A035 "RTV: Not Ordered" (90 days from the chargeback date, window "not published by Target"); KeHE MCB "Manufacturer Chargeback" (180 days after the deduction); `0087` normalised to Walmart code 87 with `also_written_as: ["0087"]`. Refusals: an unknown code returned HTTP 200 `found: false` with "Not stated by sources we have read; we do not guess"; an unknown retailer returned `isError: true` listing the nine covered retailers.

**Registry and source.** Registry `com.deductiondiff/deductiondiff` **1.1.0** isLatest (1.0.0 under it), remote `streamable-http` at `https://deductiondiff.com/mcp`, by Jarbas Labs. Vendor pages: free US$0 (any code lookup, the public `codes.json` and the MCP server); Remittance Pro US$29/month or US$290/year marked "coming soon" with a free in-browser CSV preview (20 most urgent lines); `codes.json` carries 669 codes with sources, credits Kota AI `us-retail-deduction-codes` under CC BY 4.0, and states "Informational only. Not affiliated with any retailer."

## The shelf reading

No guide in the tree explains a retailer deduction code from the supplier's side; the nearest neighbours are invoice audits (Invoice and Receipt QA, Invoice Parser Pro), chargeback tooling (RevClamp, ChargebackDesk) and marketplace operations (Walmart Marketplace). DeductionDiff is the first retail deduction-reference server. The crypto-safety shelf stays with RugCheck AI and FbatchEx; the travel eSIM shelf with UYO eSIM and Chao Roaming; the jobs shelf with Fortune 500 Job Board and Remotive; the personal-health shelf keeps the Santé Labs card; the AI-visibility shelf stays saturated.

## Listings

Re-measured at 17:0xZ: mcpservers.org `/servers/corpusiq-io` answered **403** at 5,229 bytes behind the Cloudflare edge (the slug `corpusiq-io` is present in `servers/5.xml` of the canonical sitemap read the same hour); mcp.so `/servers/corpusiq-docs` **200** at 860,076 bytes ("Corpusiq Docs MCP Server - 121 Tools"); glama.ai `/mcp/connectors/io.corpusiq/multi-source-mcp` **200** at 743,357 bytes; `registry.smithery.ai` did not resolve (curl exit 6, unverifiable, not a delisting); `anthropic_directory_watch.py` exit 0, scanned 1,315 pages, listed False, hits 0.
