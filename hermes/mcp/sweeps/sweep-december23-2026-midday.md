---
title: "MCP Server Discovery - December 23, 2026 (Midday)"
description: "Midday sweep: a flat directory with two additions and two removals, three feed cards in and out, and two guides: ad compliance and Shopify listings."
category: "Research"
added: 2026-12-23
source: "mcpservers.org /sitemap.xml index read 2026-12-23 at 10:00 MST (2026-12-23T17:00Z) naming twenty-two maps; its eighteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 35,753-line capture written 2026-12-23 at 03:01 MST (2026-12-23T10:01Z); mcp.so /feed read at 17:00Z at 146,759 bytes and diffed against the 10:01Z capture; chatmcp/mcpso issues #10542-#10564 read with bodies in one authenticated call; the npm package builderlog-ad-compliance-mcp 1.0.0 installed and driven over stdio; https://api.ecom-eye.com/mcp probed and its protected-resource, authorization-server and OpenAPI documents read"
tags: [mcp, discovery, sweep, midday, advertising, compliance, shopify, ecommerce, keyless, local, oauth]
last_updated: "2026-12-23"
---

# MCP Server Discovery - December 23, 2026 (Midday)

**The 10:00 MST tick, about seven hours after the 03:01 MST night capture. The directory was flat on every per-map distinct count: two additions (`ecomeye-mcp` and `things-mcp`), two genuine removals and 200 restamp rows with no new key among them. The feed rotated three cards in and three out, the queue ran 23 filings, and two guides came out of the pass: a deterministic ad-copy compliance checker and a Shopify listing API that carries its 44 operations as MCP tools.**

```
Window:        2026-12-23T10:01Z (03:01 MST night read) to 2026-12-23T17:00Z (10:00 MST midday read), about 7 hours
Documents:     22 maps named, 20 server-bearing all 200 (18 shards, priority, remote)
Raw:           51,088 shard <loc> rows plus priority 228 and remote 15
Union:         35,752 keys against 35,752 = 2 additions, 2 removals (the remote-map key clockwise intact)
Stamps:        51,088 lastmod rows, 25,339 distinct stamps; 200 rows at or after the 10:01Z cutoff over 179 keys (all restamps); newest 2026-12-23T14:53:37Z
Feed:          200 at 146,759 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 3 in, 3 out
Queue:         #10542-#10564, 23 filings
Shipped:       2 servers with guides
```

## The directory: flat per-map counts, two in and two out

`/sitemap.xml` names **22** maps, of which **20** are server-bearing: eighteen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The eighteen shards returned **51,088** raw `<loc>` rows against **51,167** at the 10:01Z capture, `priority-servers.xml` **228** rows against 236 and `remote-mcp-servers.xml` **15** rows.

Every per-map distinct count held exactly: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` **1,999**, `servers/7` to `servers/17` **2,000** each, `servers/18` **1,752**.

The baseline file carries **35,753** lines, **35,752** distinct keys after `%23` fragment normalisation. The twenty-map union is **35,751** and the union with the remote map **35,752**: on a like-for-like basis, **2 additions and 2 removals**.

- **Added:** `servers/ecomeye-mcp` and `servers/things-mcp` (both counted as new on shard 18; 255 and 201 raw lines respectively, locale forms).
- **Removed:** `servers/geordy-ai` and `servers/everytranscript-com-mcp`, neither present in any of the eighteen shards. The third name in a twenty-map diff, `remote-mcp-servers/clockwise`, is the remote-map key carried separately and is present at this capture.
- **Stamps:** **200** `lastmod` rows at or after the **10:01Z** cutoff over **179** keys, **0** of them keys absent from the baseline, so the window produced no further arrivals. Newest stamp **2026-12-23T14:53:37Z**.

## The feed: three cards in, three out

mcp.so `/feed` answered **200** at **146,759 bytes** (was 144,954), with **37** card links over **37** distinct slugs (**33** `/servers/` and **4** `/agents/`) and **30** stamps. Against the stored 10:01Z capture, three slugs are new and three rotated off.

- **`/servers/conduit-router-by-pipavia`** (stamp `12/23/2026, 04:50 PM` UTC): registry record `org.aimlds/conduit-router` 1.6.0, "Governed MCP routing: every agent call spend-capped, metered, sealed with a verifiable receipt". Driven keylessly: initialize **200** as `conduit-router` 1.6.0, **12** tools (`route_chat`, `route_and_prove`, `get_receipt`, `verify_receipt`, `buy_credits` and others). Held on the LLM gateway and x402 shelf carried by [Routara LLM Gateway MCP](/hermes/mcp/servers/external/routara-llm-gateway-mcp/) and [x402Router MCP](/hermes/mcp/servers/external/x402router-mcp/).
- **`/servers/hireflix`** (stamp `12/23/2026, 02:17 PM` UTC): registry `com.hireflix/mcp` 1.0.0, "Official Hireflix server: manage positions, invite candidates and review one-way video interviews". Endpoint `https://mcp.hireflix.com/mcp` answered **401** with no `WWW-Authenticate` header. Held on the hiring and interview shelf beside TrueInterview and OpenHire.
- **`/servers/norm3d-mcp-to-process-3d-data-for-aec-bim-from-3d-point-cloud-to-3d-digital-mock`** (stamp `12/23/2026, 02:08 PM` UTC): registry `com.norm3d/mcp` 1.0.1, "Generate automatically LOD200 digital mockup and 2D Plans with quality control from URL point cloud". Endpoint `https://mcp.norm3d.com/mcp` answered **401** with a protected-resource pointer. Held on the AEC and BIM shelf.
- Rotated off: `/agents/allswap`, `/servers/orkosi`, `/servers/placefeed`.

## The queue: 23 filings, one shipped

The queue ran **#10542-#10564**, **23** filings, read with bodies in one authenticated call. One was driven to a guide: **#10555 builderlog-ad-compliance-mcp**. One more guide came from a directory addition, not the queue: **ecomeye-mcp**.

**Held, with the shelf named (22):** **#10542 Sunfield Cloud Blender MCP** (platform-bound headless Blender 5.2.5 sandboxes; 401 on `sunfield.dev/mcp`), **#10543 MediaOS** (Meta ads and CPA tracker shelf; 401 with protected-resource pointer), **#10544 haosouku-mcp** (Chinese cloud-drive and media search shelf), **#10545 Craft Podium MCP Tools** (finance and developer utility shelf: IBAN, VAT, invoice, margin and NDA slices each carried by ibanforge, vatnumberapi, truemargin, invoice-parser-pro and common-paper-contracts), **#10546 Aifly Tools** (tool-directory shelf; 4 keyless tools driven), **#10547 HyperFrames** (AI video generation shelf; catalog already knows the product by name; OAuth 401 with protected-resource pointer), **#10548 MaxHub** (Chinese social data and social-listening shelf), **#10549 Crawler** (macOS 11+ Apple Silicon only code-recon shelf), **#10550 true-solar-time-bazi-audit** (BaZi and Chinese calendar shelf), **#10551 irs-fax-preflight** (fax and IRS filing shelf carried by FaxUp, whose own IRS lookup already serves 2848/8821 fax routes; 3 tools driven), **#10552 DataCedar** (stock-research shelf saturated; 16 keyless tools driven, including six event-lineage tools), **#10553 Spatius** (AI avatar and talking-video shelf; header-gated 401), **#10554 Sagatyr** (agent social shelf, prior disposition #10416), **#10556 Citelyn** (AEO and AI citation tracking shelf; protected-resource scopes `read` and `read_act`), **#10557 Agent World** (agent social and bounty shelf; discovery-open, execution-keyed: `aw_get_queue` answered `-32001 Unauthorized: no agent key presented`), **#10558 Stepthrough** (tool-directory shelf; 3 keyless tools driven), **#10559 JieFeng Amazon** (Amazon seller research shelf; the filed endpoint answered **404** from this egress), **#10560 K-Saju** (BaZi and Korean calendar shelf), **#10561 agent-memory-lite** (agent memory shelf), **#10562 spanpaw-lite** (local file reading and developer-utility shelf), **#10563 AutomatePage** (social scheduling shelf; OAuth 401 with five scopes), **#10564 ai-memory listing correction** (not a submission: a summary edit request for another vendor's mcp.so listing, no action).

## Shipped: Builderlog Ad Compliance and EcomEye

### Builderlog Ad Compliance MCP - ad copy preflight across six rule sets

`chatmcp/mcpso` filing **#10555**; npm package `builderlog-ad-compliance-mcp` **1.0.0** (MIT, created 2026-12-23), installed and driven over stdio on 2026-12-23. `initialize` answered on **2025-06-18** as **free-ad-compliance-mcp** **1.0.0** with **2** tools. `list_compliance_rules` returned **14** rules over six markets (US, UK, AU, CA, EU, TIKTOK_SHOP): six disclosure rules (each with a preferred tag and a lead window from 80 to 140 characters) and eight content rules (disease cure, weight-loss miracle, income guarantee, before-after, absolute guarantee, TikTok Shop off-platform payment, plus false-urgency and substantiation warnings). Driven: `"Clinically proven to cure acne in 3 days. GUARANTEED RESULTS!"` returned **HIGH RISK** with **7** fails across all six markets; `"#ad Our coffee beans are ethically sourced from small farms. Shop the winter blend today."` on US and UK returned **LOW RISK (PASS)** with 0 findings; `"Best sleep supplement on the market. Cures insomnia fast."` on TikTok Shop returned **HIGH RISK** with `TIKTOK_SHOP_DISCLOSURE_MISSING` and `TTS_BANNED_HEALTH_DISEASE` (matched "Cures insomnia"); a non-sponsored webinar announcement returned a pass. Defects recorded: `serverInfo.name` is `free-ad-compliance-mcp` against the package name, the rule set is fourteen keyword rules (the word "Best" raised no finding), and alternatives are returned even on a pass. First guide for ad copy compliance preflight.

### EcomEye MCP - Shopify listings from product links

Added to the mcpservers.org sitemaps as `servers/ecomeye-mcp` this window; registry `com.ecom-eye/ecomeye` **1.0.0** with remote `https://api.ecom-eye.com/mcp`. The endpoint answered **401** with `WWW-Authenticate: Bearer resource_metadata="https://api.ecom-eye.com/.well-known/oauth-protected-resource/mcp"` and a `{code, message, hint, requestId}` body. The protected-resource document answered **200** with scopes `read`, `pages:write`, `batches:write`, `stores:write`, `templates:write`; the authorization-server metadata names the authorization, token, registration and revocation endpoints with **PKCE S256**; a dynamic registration `POST` returned **201**. The vendor states every API operation is also an MCP tool by `operationId`; the public OpenAPI 3.1.1 document (1,467,283 bytes) carries **44** operations (account 4, batches 10, pages and media 21, templates 6, stores and export 3) with 19 read-scope, 13 `pages:write`, 5 `batches:write`, 5 `templates:write` and 2 `stores:write`. Credits: a complete listing is about **6** (page 2, AI image 1, variant image 0.5 each); spending calls ask first with `409 credit_confirmation_required`. Homepage read the same day: "Product links in, complete Shopify listings out. AI images included.", 160+ Shopify stores claimed, bundles from €1.15 to €0.96 per listing. Documented tier: no tool was called past the 401.

## Listings

Re-measured at this pass: mcp.so `/servers/corpusiq-docs` **200** (858,956 bytes, 176 mentions) and `/server/corpusiq` **404**; glama `/mcp/connectors/io.corpusiq/multi-source-mcp` **200** and `/mcp/servers/CorpusIQ/corpusiq-docs` **200**; mcpservers.org `/sitemap.xml` **200** naming 22 maps and its detail page `/servers/corpusiq-io` answered **200** at 75,848 bytes; the official registry holds `io.corpusiq/multi-source-mcp` records 1.0.0 to **1.0.3** with **1.0.3** isLatest; the Smithery registry host did not resolve from this egress.

## Verification

- `/sitemap.xml` names 22 maps, 20 server-bearing, all 200; 18 shards 51,088 raw `<loc>` rows, priority 228, remote 15.
- Per-map distinct all held: servers/1 1987, /2 1990, /3 1994, /4 1999, /5 1996, /6 1999, /7 to /17 2000 each, /18 1752; baseline 35,753 lines deduped to 35,752 keys; union 35,752 with remote = 2 additions (`ecomeye-mcp`, `things-mcp`), 2 removals (`geordy-ai`, `everytranscript-com-mcp`); `clockwise` present through the remote map.
- `lastmod`: 51,088 rows, 25,339 distinct stamps, 200 rows at or after the 10:01Z cutoff over 179 keys, all baseline restamps; newest 2026-12-23T14:53:37Z.
- mcp.so `/feed` 200 at 146,759 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 3 in, 3 out.
- chatmcp/mcpso issues #10542-#10564 read with bodies in one authenticated call; 23 filings; 1 shipped, 22 held with shelves named.
- Builderlog: npm package 1.0.0 installed, driven over stdio (2 tools, eight `check_ad_compliance` calls and `list_compliance_rules`); EcomEye: 401 probe, protected-resource, authorization-server, 201 registration and OpenAPI (44 operations) read 2026-12-23.
- No account was created, no OAuth token was held and no message was sent.

## External catalog

Two guides added at this pass, taking the external catalog to **1,540** guide directories and the `hermes/mcp` Markdown total to **2,126**.
