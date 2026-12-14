---
title: "MCP Server Discovery - December 13, 2026 (Evening)"
description: "Eleven hours of directory restamping, seven feed cards and a 36-filing queue, with two first-of-class guides shipped from mcp.so surfaces."
category: "Research"
added: 2026-12-13
source: "mcpservers.org /sitemap.xml index read 2026-12-14 at 04:02Z naming twenty maps; its sixteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 30,872-key capture written 2026-12-13 at 04:33Z; mcp.so /feed read at 04:06Z at 154,268 bytes; chatmcp/mcpso issues #9724-#9759 read at 04:08Z; POST initialize, tools/list and twenty-three tools/call requests against mcp.brandexa.com, swanum.com, api.eurocompliancestudio.com, api.instantcore.store, jsonry.com, mcp.aso.dev, app.actimateai.io and heymetra.com read between 04:05Z and 04:50Z"
tags: [mcp, discovery, sweep, evening, brand-data, resale, vinted, ecommerce, compliance, keyless]
last_updated: "2026-12-13"
---

# MCP Server Discovery - December 13, 2026 (Evening)

**The directory spent eleven hours restamping, the queue filed thirty-six servers, and both guides this pass came from mcp.so rather than from the sitemaps: a brand catalog that joins a name to a ticker and a CIK, and a resale dataset that reports what items actually sold for with a sample size attached.**

```text
Window:     2026-12-13T17:00Z to 2026-12-14T04:05Z, eleven hours
Documents:  18 server-bearing, all 200 (sixteen numbered shards, priority, remote)
Raw:        45,967 <loc> under /servers/ (45,698 shards + 254 priority + 15 remote)
Union:      30,878 locale- and fragment-normalised keys
            6 additions, 0 removals
Stamps:     42,425 stamped rows, 362 at or after the 17:00Z cutoff
            resolving to 237 distinct slugs, every one already held
Feed:       200 at 154,268 bytes, 37 anchors over 37 distinct slugs, 7 above cutoff
Queue:      #9724-#9759, 36 filings
Shipped:    2 servers with guides
```

## The directory: six arrivals, no departures, no stamped ones

The index names **twenty** maps. Eighteen are server-bearing - sixteen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml` - and all eighteen answered **200**. The shards carry **45,698** raw `<loc>` rows, priority holds **254** and remote **15**, for **45,967** against the **45,721** the midday capture held. That **+246** is forms, not products: every shard's distinct count held at **1,986** to **2,000** (shard **16** at **883**, priority at **34** distinct from **254** rows, remote at **1** from **15**) while each shard serves its rows under several locale prefixes.

The union read **30,878** keys against **30,872** on the stored baseline: **6 additions, 0 removals**. None of the six carries a `lastmod` stamp, and every one of the **237** slugs stamped at or after the **17:00Z** cutoff sits in the baseline already, so the window's canonical activity was a restamp of held rows rather than an arrival.

| Addition | Disposition |
|---|---|
| `clockwise` | the remote-map slug held on December 11 on a published endpoint with no resolvable address, and again under its non-locale form on December 6 |
| `finatic-portfolio-mcp` | held twice already, the December 12 midday and the December 13 night, as a docs-only developer endpoint beside a **401** portfolio endpoint |
| `cpapass-uniform-cpa-exam-mcp` | the feed card **cpapass-uniform-cpa-exam** held at midday on the exam-reference shelf of the `miloprep-exam-reference` card |
| `miloprep-exam-reference-mcp` | the same shelf, held at 08:31Z |
| `netts-mcp` | no detail page - `/servers/netts` answers the generic shell at **404** - recorded unattributed rather than named |
| `the-next-race-mcp` | same, `/servers/the-next-race` **404** |

## The feed: seven cards, one ship

`/feed` answered **200** at **154,268 bytes** with **37** anchors over **37** distinct slugs and **30** stamps. Seven cards sit above the 17:00Z cutoff:

| Card | Stamp | Disposition |
|---|---|---|
| `brandexa` | 03:16Z | shipped, below |
| `shipready-metrics` | 03:02Z | held, an `/agents/` card that scans AI-built apps for security gaps, on the security-scanning shelf |
| `octio-415e85` | 02:03Z | the pay-per-call market already catalogued as [Octio](/hermes/mcp/servers/external/octio-mcp/), a slug variant rather than an arrival |
| `getmcpindex-mcp` | 21:40Z | held, a search index over 36,000 servers, on the directory shelf alongside Jsonry in the same window |
| `monoscope` | 21:25Z | held, an AGPL OpenTelemetry observability server, agent-infrastructure class |
| `youtube-transcript-mcp-server-96a543` | 20:01Z | held, the transcript shelf is saturated |
| `linkedin-ads-organic-748460` | 19:07Z | held, [AdPlug LinkedIn Ads MCP](/hermes/mcp/servers/external/adplug-linkedin-ads-mcp/) carries the shelf |

## The queue: thirty-six filings, one ship and six driven holds

Issues **#9724** through **#9759** were filed inside the window.

- **Comps** (**#9747**) shipped, below.
- **Ultrathink Labs Edge** (**#9758**) answered keyless as `ultrathink-labs-edge-mcp 4.0.0` with **41** read tools. Driven: `eu_ted_tenders` returned **5** live EU tenders with publication numbers and buyer names (`828127-2026`, a **DEU** buyer, deadline **2026-12-08**); `france_bodacc_events` returned **3** BODACC notices (`B202602391404`, BOULANGERIE LA CHAPELLE, **2026-12-13**); `company_compliance_dd` returned `tier: free_sandbox_demo` with an x402 upgrade endpoint for anything outside the sandbox; `tariff_hts_lookup` returned a typed failure, *"Tool execution error: USITC tariff data unavailable. Please retry later."* Held: every one of those shelves is already carried - tenders by [Alsaba Cloud](/hermes/mcp/servers/external/alsaba-cloud-mcp/), [Marches du Maroc](/hermes/mcp/servers/external/marches-du-maroc-mcp/) and [tenderkit](/hermes/mcp/servers/external/tenderkit/), tariffs by [DutyKit](/hermes/mcp/servers/external/dutykit-mcp/), e-invoicing by [FacturNorm](/hermes/mcp/servers/external/facturnorm-en16931-mcp/).
- **Jsonry** (**#9726**) answered keyless as `jsonry 0.2.0` with **6** tools, synced hourly from the official registry and ranked 0 to 100 on live checks. Held on the directory shelf: a recommender of other servers is a discovery surface, not a business data surface.
- **InstantCore Store** (**#9751**) answered keyless as `instantcore-mcp 1.0.0` with **7** tools, **4** of them public (search, brand hub, savings comparison, quote) and the wallet, order and status tools gated. Held on an editorial ground: the catalog is digital subscription and licence-key resale, and a guide would route readers to a store reselling other vendors' subscription licences.
- **ASO.dev Data MCP** (**#9748**) answered `401` with `WWW-Authenticate: Bearer resource_metadata="https://mcp.aso.dev/.well-known/oauth-protected-resource/mcp"` and a JSON problem body naming OAuth or an `X-API-Key` header. Held on the app-store shelf carried by [Sonar ASO MCP](/hermes/mcp/servers/external/sonar-aso-mcp/).
- **Actimate** (**#9754**) answered `401` with the same protected-resource shape at `app.actimateai.io`. Held: OAuth 2.1 with a paid Pro subscription and no account to drive.
- **HeyMetra** (**#9734**) answered a **405** to `POST` on both `/mcp` and `/mcp/`, so no MCP surface was reachable in this pass. Recorded unmeasured, and held on class: it is a multi-account business data aggregator, the competitor shelf this catalog separates from the products it lists.
- Held with the shelf named: **Hourlore** (**#9755**, AI documentary generation), **MotionSwap** (**#9756**, video prompt rewrites), **ViNano** (**#9750**, image generation), **TextHuman** (**#9745**, AI-text rewriting), **Galatrix** (**#9749**, 3D game building), **Drukflink** (**#9741**, Dutch print ordering, the print-and-mail shelf), **Custolog** (**#9732**, regional custody law), **ColorID** (**#9733**, paint reference), **Calibrate Circadian** (**#9724**, a scheduling calculator), **ObsCrawl** (**#9740**, crawler class), **OfficePilot** (**#9729**, office automation), **MoveKit** (**#9744**, exercise reference), **Daren** (**#9738**, self-hosted TikTok Shop affiliate app needing a deployed Next.js host), **AU Compliance** (**#9757**, local npx, compliance shelf), **Gate MCP** (**#9746**, crawler readability, the AI-visibility shelf), the MeltFlex trio (**#9735-#9737**), and the UseFlowAPI filing (**#9759**), an automation API with no business data surface.

## Ships

**[Brandexa MCP: Brand Data, Ownership and Benchmarks](/hermes/mcp/servers/external/brandexa-mcp/)** is the brand registry shelf. Twelve keyless read tools over a **26,313**-brand catalog (`catalog-26313`), stateless, no session header. Measured: `resolve_brands` matched `nike.com` on domain to `brand_id 2010aac6`, `get_brands_by_ticker` resolved `NKE` to **XNYS** with `issuer_id sec-cik:320187` observed **2026-12-11**, `get_competitors` returned a **5**-brand peer set (Deckers Outdoor, Crocs, Brooks Running, Jordan Brand, HOKA), and `get_brand_benchmark` returned `benchmark-v2` on a **subcategory: Athletic shoes** cohort of **5 of 5** with field observations (logo present on **1 of 5** peers, colours on **0 of 5**). Five limits recorded, led by `get_brand_family` returning an empty owner list for NIKE while the ticker tool resolves its SEC CIK.

**[Comps MCP: What Items Actually Sold For on Vinted](/hermes/mcp/servers/external/swanum-comps-mcp/)** is the resale comps shelf. Two keyless tools, **8** countries, `days` from **7** to **365**. Measured free: Levi's 501 in the UK at **1,027** sales and **£2 to £42**; Adidas Samba at **1,383** sales in the UK and **487** in Germany; Zara Golden Decade 80ml in Spain at **5** sales and **€24 to €30**; `nike air force 1` across all eight markets at **UK 922, FR 833, PL 733, ES 546, IT 316, DE 300, NL 233, US 0**. The five fields that answer *what to list at* came back `null` with `locked: true` behind a **$2.99/day** unlock, and a **400**-day request was clamped to **365** in the echoed field.

## Listings

CorpusIQ surfaces re-measured in this pass: **mcpservers.org** carries **both** slugs in the canonical union (`/servers/corpusiq-io`, `/servers/corpusiq/corpusiq-docs`); **mcp.so** `/servers/corpusiq-docs` **200** at **856,993 bytes**, `/servers/corpusiq` still **404** with filing **#3537** open; **Glama** connector `/mcp/connectors/io.corpusiq/multi-source-mcp` **200** at **549,548 bytes**.

## External catalog

Two guides added at this pass, taking the external catalog to **1,435** guide directories. No earlier disposition was reversed: `clockwise`, `finatic` and the two exam-reference cards stay held, and no held slug was re-decided on new evidence.
