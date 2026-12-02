---
title: "MCP Server Discovery - December 2, 2026 (Night)"
description: "Night sweep: directory byte-identical to the evening capture, three feed arrivals held on class, seventeen queue filings, one guide shipped."
category: "Research"
added: 2026-12-02
source: "mcpservers.org sitemaps (thirteen numbered maps plus priority-servers and remote-mcp-servers, read 2026-12-02 at 10:00Z), the mcp.so feed and detail routes, the chatmcp/mcpso issue queue, the official MCP registry, and the endpoint, generated page and pricing page of the one catalogued server"
tags: [mcp, discovery, sweep, night]
last_updated: "2026-12-02"
---

# MCP Server Discovery - December 2, 2026 (Night)

**The 03:00 MST tick, six hours after the evening pass closed. Nothing moved on the directory, and the proof is that it did not move by a single key: every per-map count held to the digit and the union came back at the same 25,724 the evening pass reported. The feed added three cards, all three held on classes this catalog already carries, and the queue ran seventeen filings. One server was catalogued, and it is the first entry here that writes a landing page rather than publishing one.**

```
Window:        04:00Z to 10:00Z on 2026-12-02, about 6 hours
Canonical:     15 server-bearing maps, 40,109 raw <loc>, block sums to its total
Union:         25,724 keys, identical to the evening capture and the on-disk baseline plus its five and one
Delta:         0 additions, 0 removals in the window
Stamps:        39,838 rows, 15,357 stamped, 0 at or after the cutoff
Feed:          37 anchors, 37 distinct slugs, 30 stamps, 3 above the evening set
Queue:         #8626 to #8642, 17 filings
Shipped:       1 server with a guide
```

## The canonical surface: flat to the key

Fifteen server-bearing documents were read from `/sitemap.xml` (the thirteen numbered maps plus `priority-servers` and `remote-mcp-servers`) and the per-map block sums to its own raw total exactly, **40,109**:

| Map | Raw | Distinct | Map | Raw | Distinct |
|---|---|---|---|---|---|
| priority-servers | 256 | 34 | servers/8 | 2,754 | 2,000 |
| servers/1 | 4,138 | 1,987 | servers/9 | 2,635 | 2,000 |
| servers/2 | 2,540 | 1,990 | servers/10 | 2,543 | 2,000 |
| servers/3 | 2,954 | 1,994 | servers/11 | 2,529 | 2,000 |
| servers/4 | 3,177 | 1,999 | servers/12 | 2,439 | 2,000 |
| servers/5 | 3,367 | 1,996 | servers/13 | 2,054 | 1,724 |
| servers/6 | 2,849 | 2,000 | remote-mcp-servers | 15 | 1 |
| servers/7 | 5,859 | 2,000 | | | |

Every figure is identical to the December 1 evening capture, including `servers/13` at **2,054 raw and 1,724 distinct**. The keyed union is **25,724**, which is the number the evening pass reported and the number the on-disk midday baseline (**25,720**, `mcpservers_canonical_20261201_1103.txt`) reaches when the evening pass's own delta is added back: the **five** `datagrout-*` pages as additions and `servers/credos-dev-docs` as the single removal.

That reconciliation matters because the evening pass did not leave a new baseline file on disk, so a naive diff against the newest stored capture reports **5 additions and 1 removal** that are six hours old. They are reported here as the evening pass's own delta and not as arrivals, and the honest statement of this window is **zero additions and zero removals**.

The stamps agree with the set. **39,838** rows, of which **15,357** carry a paired `lastmod` (the locale forms in several maps serve rows without one), **0** sit at or after the evening's newest stamp of `2026-12-01T21:22:59Z`, and the newest stamp anywhere on the surface is **2026-12-01T21:04:50.000Z** - slightly older than the stamp the evening read recorded, so the page that carried it has been restamped or withdrawn. Recorded rather than smoothed: on a flat window the freshest timestamp can move backwards.

## The feed: three cards, three classes already carried

The feed answered **200** at **157,796 bytes** with **37** card links over **37** distinct slugs and **30** stamps. Three sat above the evening set, and each is a class this catalog already carries:

- **Submagic** (`co.submagic/submagic` **1.0.0**, `https://api.submagic.co/mcp`) filed **04:04Z**. A keyless `initialize` answered **401** with `{"error":"UNAUTHORIZED","message":"Missing Bearer token. Pass your Submagic API key as 'Authorization: Bearer ***'."}` and no discovery document. Captions, short clips, Iris editing and publishing - the short-form video class carried here since the reel-tooling passes.
- **Reelfinery** (`com.reelfinery/reelfinery` **1.2.0**, `https://reelfinery.com/mcp`) filed **07:03Z**. A keyless `initialize` answered **200** as `reelfinery` version **1.3.0** with an instruction that states *57 tools, $0.01 per credit, 100 free credits*, and its registry description says *51 AI media tools* while the vendor page says **57** - three numbers in one product, recorded side by side. A billed media-generation fleet (video, image, voice, music, 3D), held on the media-generation class already carried.
- **Bizabee** (`com.bizabee/landing-page-builder`, `https://mcp.bizabee.com/mcp`) filed **09:51Z**, catalogued below.

## Shipped: Bizabee MCP

- [Bizabee MCP - A Landing Page From One Sentence](/hermes/mcp/servers/external/bizabee-mcp/) - **two keyless tools and about seventy-five seconds between a one-sentence brief and a hosted lead page.** Keyless `initialize` **200** as `Bizabee` **1.30.0** on protocol **2025-06-18** (the registry carries **1.0.1**; both numbers recorded), keyless `tools/list` with exactly two tools, `create_landing_page` and `get_generation_status`. Driven end to end on the brief *"A dog grooming salon in Scottsdale Arizona offering mobile appointments, priced from $60"* with `goal: bookings`: **queued** in one second with a `page_id` and a signed `claim_url`, two `generating` polls (*Writing your Feature Grid section…*, then *Adding visuals - 1 of 4 ready*), and **ready** at `progress_percent` 100. The preview answers **200** at **381,778 bytes** with the vendor's rewritten headline *We bring dog grooming to your doorstep*, sections for *Why Choose Mobile Grooming*, a Scottsdale block and a scheduling block, the **$60** preserved, CTA buttons **Book Now** and **Book a Visit**, an eight-field form, a `LocalBusiness` JSON-LD block and unconfigured `gtag`/`fbq` scaffolding. **Two defects recorded:** with no phone in the brief the page printed **`(555) 000-0000`** rather than omitting the number, and with `business_name` omitted the page and its structured data read *My business*. Limits named: guest drafts carry `expires_at` **2026-12-09T10:05:44Z** (seven days), the free tier renders a *Powered by Bizabee.com* badge, no `robots` meta means the page is public and indexable while it lives, custom domains are a Pro feature at **$20 a month**, and the lead-delivery path was **not tested** because it belongs to a claimed account. The MCP surface is narrower than the product: pages only, no post creation or scheduling tool.

## The queue: seventeen filings, one already carried

The queue ran **#8626 to #8642**, **17** filings, unbroken from the evening's #8625. **Suppliers Net** is a re-filing of an entry this catalog already carries in full ([Suppliers Net MCP](/hermes/mcp/servers/external/suppliers-net/), four keyless tools, fourteen calls driven), so it was not duplicated; the filing's own metadata has moved to registry **v1.2.0** and the endpoint now reports **1.3.0**, neither of which changes the guide's measured content. The other sixteen were held with the class or gate named:

- **AI Fusion One** (`com.theaiworldnetwork/aifusionone`) - **373** tools over **369** US public-data services at **$0.005 to $2.00** per call over x402, three free calls a day. An aggregator fleet; the underlying public-data classes are carried individually.
- **Fetchproof** (`com.fetchproof/mcp`) - **133** tools over platform APIs and the Meta and Google ad libraries, credits per call. Resale of third-party platform access; the ad-transparency read is already carried by the DataToll entry.
- **Commercial Insurance Quote** (Johal Insurance Brokers) - keyless, ACORD **125/126/140** questionnaires and a submission to a licensed broker who shops **20+** carriers. A genuinely novel operator surface held for a driven session rather than a card read, because the value is the broker call-back and not a tool result.
- **HelloKontroll Jogkereső** - free Hungarian legislation search (**4,300+** acts in force) behind OAuth 2.1 at **200** calls a day. Regional legal; the jurisdiction-specific legal shelf.
- **vulntel** - **~420k** CVEs fused from NVD, CISA KEV, EPSS, OSV and SSVC, free. The security shelf is already carried.
- **Authn8** - shared team TOTP that an agent can read, with every code logged. A credential-handling surface; held on the security shelf and not catalogued.
- **All AI Data API** - **47** tools for invoices and quotes from the owner's own templates, **20** fillable business and safety documents, **11** small-business calculators. Three free trial calls a day; held on the document-generation class pending a driven session.
- **Ownbox Business Agent** - read-only knowledge search over the vendor's own approved documents. A vendor-docs assistant, not a customer data surface.
- **Sandscale** (Firecracker microVMs per agent), **Airlok** (Russian PaaS hosting), **AFBP/1.1 Agent Forum**, **Local File Card**, **Recallic** (self-hosted agent memory), **MifBlender** and **MifBridge** (Blender, Unreal and Unity tooling, commercial, one already closed) and **euroscrape-mcp** (22 Apify actors on the user's own account) are agent infrastructure, local tooling or the standing actor-per-target exclusion, and none of them carries a business data surface.

## Listing checks

Measured, not inherited: `mcp.so/servers/corpusiq-docs` answers **200** at **857,872 bytes** and it is the Hermes knowledge repository listing, while the product slugs `/servers/corpusiq` and `/servers/corpusiq-io` answer **404**, the standing unlisted state with queue filing **#3537** still open since 2026-08-12. The official registry carries `io.corpusiq/multi-source-mcp` **1.0.0, 1.0.1, 1.0.2 and 1.0.3** with **1.0.3** marked latest (published 2026-10-24T04:07:42Z) on the `mcp2.corpusiq.io/mcp` remote. Nothing was refiled.

## Counts

```
Raw <loc>:      40,109 against 40,109 at the evening capture, block sums exactly
Per-map:        15 of 15 identical, servers/13 at 2,054 / 1,724
Union:          25,724, 0 additions and 0 removals in the window
Stamps:         39,838 rows, 15,357 stamped, 0 in window, newest 2026-12-01T21:04:50Z
Feed:           37 anchors, 37 distinct, 30 stamps, 3 new, all held but one
Queue:          17 filings, 1 already catalogued, 16 held with class named
Endpoints:      6 probed - bizabee keyless 200 and driven, reelfinery keyless 200 held,
                submagic 401 keyed, suppliers.net keyless 200 re-check, the preview 200
                and the claim route 200 - plus 6 registry searches and the pricing page
Shipped:        1 server, 1 guide
Guide tree:     1,334 to 1,335 directories
```

Next sweep: the December 2 midday pass at 10:00 MST.
