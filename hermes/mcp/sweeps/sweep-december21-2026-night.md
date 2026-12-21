---
title: "MCP Server Discovery - December 21, 2026 (Night)"
description: "Night sweep: a flat canonical, one feed card, a 19-filing queue and three guides - LEX ARGO, Data to AI and Stackwatch."
category: "Research"
added: 2026-12-21
source: "mcpservers.org /sitemap.xml index read 2026-12-21 at 10:01Z (03:01 MST) naming twenty-two maps; its eighteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 34,492-key capture written 2026-12-21 at 04:01Z; mcp.so /feed read at 10:01Z at 141,137 bytes and diffed against the 04:01Z capture; chatmcp/mcpso issues #10369-#10387 read with bodies in one authenticated call; endpoints driven on 2026-12-21: lexargo.com.ar/mcp, datatoai.app/mcp and api.stackwatch.de/mcp plus its protected-resource and authorization-server documents"
tags: [mcp, discovery, sweep, night, legal, argentina, marketing, social-data, security, alerts, cve]
last_updated: "2026-12-21"
---

# MCP Server Discovery - December 21, 2026 (Night)

**The 03:00 MST tick, about six hours after the 21:01 MST evening capture. The directory was flat to the key, the feed rotated one card in and one out, and the queue ran 19 filings. Three guides came out of the window: a keyless Argentine case-law and legislation search, a 25-platform social and commerce capability catalog, and an OAuth-gated stack vulnerability alert server from Germany.**

```
Window:        2026-12-21T04:01Z (21:01 MST evening capture) to 2026-12-21T10:01Z (03:01 MST night read), about 6 hours
Documents:     22 maps named, 20 server-bearing all 200 (18 shards, priority, remote)
Raw:           49,902 shard <loc> rows plus priority 236 and remote 15
Union:         34,492 locale- and fragment-normalised keys against 34,492 = 0 additions, 0 removals
Stamps:        49,902 lastmod rows, 24,104 distinct stamps; 0 rows at or after the 04:01Z cutoff (newest 2026-12-20T23:29:01Z)
Feed:          200 at 141,137 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 1 in, 1 out
Queue:         #10369-#10387, 19 filings (all issues)
Shipped:       3 servers with guides
```

## The directory: flat to the key and the raw count

`/sitemap.xml` names **22** maps, of which **20** are server-bearing: eighteen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The eighteen shards returned **49,902** raw `<loc>` rows, the same count as the 04:01Z capture; `priority-servers.xml` carried **236** raw entries over **34** distinct keys and `remote-mcp-servers.xml` **15** rows over **1** key.

Every per-map distinct count held against the 04:01Z capture: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` to `servers/17` **2,000** each and `servers/18` **492**. The locale- and fragment-normalised union read **34,492** against **34,492**: **0 additions and 0 removals**.

A `lastmod` scan over the eighteen server maps returned **49,902** rows and **24,104** distinct stamp strings, with **0** rows at or after the **04:01Z** cutoff; the newest stamp on any map was **2026-12-20T23:29:01Z**.

## The feed: one in, one out

mcp.so `/feed` answered **200** at **141,137 bytes** (was 142,425), with **37** card links over **37** distinct slugs (**33** `/servers/` and **4** `/agents/`) and **30** stamps. Against the stored 04:01Z capture, **1** slug is new and **1** rotated off (`/servers/phoneburner`).

- **`/servers/stackwatch`** (`12/21/2026, 06:43 AM` UTC, created **2026-12-21T06:43:07Z**, submitted by Jan-Luca Pfeiffer, verified): Stackwatch, a German vulnerability-monitoring service for code and servers, with an OAuth-protected endpoint at `https://api.stackwatch.de/mcp`; driven this pass and shipped below.

## The queue: 19 filings, two shipped

The queue ran **#10369 to #10387**, **19** filings, all issues, no gap in the numbering. Two were driven to guides: **LEX ARGO #10370** and **Data to AI #10377** (the third guide, Stackwatch, came from the feed). The other 17 are held, with the shelf named, at the end of this page.

## Shipped: LEX ARGO, Argentine case law and legislation

[LEX ARGO MCP](/hermes/mcp/servers/external/lexargo-mcp/) at `https://lexargo.com.ar/mcp` answered a keyless `initialize` **200** on protocol **2025-06-18** as `lex-argo` **mcp-externo/1.0.0** with **3** tools. Driven keyless: `estadisticas_corpus` read the front-page counter at **1,554,408** rulings and **556,758** laws (**2,111,166** total), updated **2026-12-13**, with Jujuy **383,654**, Buenos Aires **346,775** and Chubut **319,323** the largest jurisdictions; `buscar_jurisprudencia` for `despido laboral` returned **3** rulings led by a Cámara del Trabajo de Mendoza record dated **2023-02-15**, CUIJ **13-06844639-7**, with an anonymised passage and an official link; `buscar_normativa` for `IVA` returned Ley **23.349** (Impuesto al Valor Agregado, rate **21%**) from the national tax digest. Registry `io.github.lujanpedrojoaquin-spec/lex-argo-mcp` **1.0.0**, published 2026-12-21T05:24:38Z.

## Shipped: Data to AI, 25-platform social and commerce data

[Data to AI MCP](/hermes/mcp/servers/external/datatoai-mcp/) at `https://datatoai.app/mcp` answered a keyless `initialize` **200** on protocol **2025-06-18** as **Data to AI MCP (datatoai.app)** **1.1.0** with **5** tools (`find`, `describe`, `call`, `read_more`, `account`). Driven keyless: `find` for `xiaohongshu` returned **5** capabilities at **$0.002** (one ad-search) and **$0.02** (four social) with all `live_ready: true`; `find` for platform `tiktok` returned **5** at **$0.002** each, two of them `live_ready: false`; `describe` on `xiaohongshu.notes.comments.list` gave the parameter schema and a $0.02 per-call price; a `call` with `quote_only: true` returned `estimated` **$0.02** over **200** credits at 10,000 credits per USD. `account` answered `authenticated: false`, `mode: live`.

## Shipped: Stackwatch, vulnerability alerts triage over OAuth

[Stackwatch MCP](/hermes/mcp/servers/external/stackwatch-mcp/) at `https://api.stackwatch.de/mcp` answered `initialize` with **HTTP 401** and `WWW-Authenticate: Bearer realm="mcp", resource_metadata="https://api.stackwatch.de/.well-known/oauth-protected-resource/mcp"`. The protected-resource document answered **200** (resource `https://api.stackwatch.de/mcp`, scope `mcp`, documentation `https://stackwatch.de/hilfe/mcp-server`) and the authorization-server document answered **200** with the authorize, token, register and revoke endpoints, S256 and authorization code plus refresh token grants. The vendor help page (updated 18 December 2026) states the server is included in every plan including the 14-day trial, needs no API key, offers a read-only sign-in choice, and lets an assistant read and assign alerts, search the stack for a CVE or package, and fetch the fix for an alert; account and login actions stay out of MCP. Registry `de.stackwatch/stackwatch` **1.0.0**, published 2026-12-18T10:09:18Z.

## Held from the queue, with the shelf named

- **StrataParse Labs #10369**: keyless `initialize` 200 as `strataparse-mcp-server` **1.2.0**, **2** tools (AI brand-visibility audit; 1688 image to Shopify OCR); held on the saturated AI-visibility shelf (geolint, LogNorm, Website Auditor), the OCR tool noted as a distinct surface.
- **CelebMakerAI #10371**: `initialize` **401** asking for an API key; adult-adjacent character media generation, held on the AI video and image generation shelf.
- **DeutschPrep #10372**: keyless `initialize` 200 as `deutschprep` **1.0.0**, **7** tools for German A1-C2 exam practice; held on the exam-prep shelf (PTE Mate, Gavel Prep, CPAPass, MiloPrep).
- **SupaSEO #10373**: GitHub repo MIT, a local SEO/GEO audit server; held on the saturated SEO audit shelf.
- **TrainingLoad.ai #10374**: `initialize` **401** with a protected-resource document; held on the training-plan shelf carried by [The Next Race MCP](/hermes/mcp/servers/external/the-next-race-mcp/).
- **IELTS Pathway #10375**: keyless `initialize` 200 as `ieltspathway` **1.0.0**, **9** tools for IELTS practice; held on the exam-prep shelf.
- **Viralytics #10376**: `initialize` **401** with a protected-resource document; UGC creator tracking and posting, held on the creator-analytics shelf (UGC VZ).
- **soupup.ai #10378**: keyless `initialize` 200 as `soupup-greenscreen-mcp` **1.0.0**, **4** tools over 1,177 green-screen templates; held on the video-asset shelf.
- **Datailo #10379**: `initialize` **401** with a protected-resource document (scope `datailo`); EU tenders, grants and law hub; held on the saturated tender shelf.
- **REAL (rea-life) #10380**: local Python stdio physics, optics and acoustics lab; held on the developer-tool shelf.
- **MidasLoot #10381**: keyless `initialize` 200 as `midasloot-mcp` **3.0.0**, **4** tools driven (US price check, comparison, recommendation, need ladder); held on the price-comparison shelf carried by [ShopSavvy MCP](/hermes/mcp/servers/external/shopsavvy-mcp/) and [BestPrice Shopping MCP](/hermes/mcp/servers/external/bestprice-shopping-mcp/); the filing's tool names differ from the live ones and the registry is at 3.1.0.
- **Avokata #10382**: `initialize` **401** with a protected-resource document (scope `avokata`); Baltic legal research; held on the legal-research shelf.
- **CryptoIA #10383**: keyless `initialize` 200 as `cryptoia` **1.0.0**, **6** tools (GPU-mining coin radar, launches, token unlocks, SEC Form D, project profiles); held on the saturated crypto shelf.
- **Vehicle Imagery #10384**: npm stdio vehicle-image server behind a `VI_API_KEY`; held on the vehicle-data shelf.
- **HanziWorksheet #10385**: npm stdio Chinese-character dataset, **8** read-only tools; held on the language-learning niche shelf.
- **now8 Storefront #10386**: `initialize` **401** with a protected-resource document; storefront website builder on a now8 store; held on the website-builder shelf.
- **Noidium #10387**: public endpoint keyless `initialize` 200 as `noidium-mcp` **2.4.0**, **45** public tools over the Parano1d blockchain, OAuth 401 on the full route; held on the saturated crypto and blockchain shelf.

## Listings

CorpusIQ's own presence, re-probed this pass: **mcpservers.org** both detail pages answered **200** (75,821 bytes, 57 mentions; 95,583 bytes, 166 mentions); **mcp.so** `/servers/corpusiq-docs` answered **200** at 858,689 bytes (176 mentions), `/server/corpusiq` **404**; **glama.ai** `/mcp/servers/CorpusIQ/corpusiq-docs` **200** at 191,715 bytes (219 mentions); the **Smithery** registry query failed to answer; the **Official Registry** carries `io.corpusiq/multi-source-mcp` **1.0.3** `isLatest`.

## External catalog

Three guides added at this pass, taking the external catalog to **1,520** guide directories and the `hermes/mcp` Markdown total to **2,097**.
