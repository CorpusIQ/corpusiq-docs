---
title: "MCP Server Discovery - December 23, 2026 (Evening)"
description: "Evening sweep: 477 additions from servers/18 and a new shard 19, one feed card, 34 queue filings, four guides."
category: "Research"
added: 2026-12-23
source: "mcpservers.org /sitemap.xml index read 2026-12-23 at 21:00 MST (2026-12-24T04:00Z) naming twenty-three maps; its nineteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 35,751-line capture written 2026-12-23 at 10:01 MST (17:01Z); mcp.so /feed read at 2026-12-24T04:02Z at 145,735 bytes and diffed against the 17:00Z capture; chatmcp/mcpso issues #10565-#10598 read with bodies in one authenticated call; https://web-production-5b4f3753.up.railway.app/mcp, https://themerkle.com/mcp, https://replay.specforge.dev/mcp and https://invoice-receipt-qa-mcp.onrender.com/mcp driven on 2026-12-24 over keyless initialize, tools/list and tools/call; the official MCP registry read for io.github.radargghq-ui/endpoint-factory, io.github.marginsystems/merkle-proof-of-reserves, io.github.specforge-dev/specforge-mcp and io.github.imloveleejoy-code/invoice-receipt-qa"
tags: [mcp, discovery, sweep, evening, sec, edgar, merkle, proof-of-reserves, openapi, webhook, invoice, accounting, discord]
last_updated: "2026-12-23"
---

# MCP Server Discovery - December 23, 2026 (Evening)

**The 21:00 MST tick, eleven hours after the 10:00 MST midday capture. The directory refilled `servers/18` to its 2,000 cap and opened a nineteenth shard, carrying 477 additions and no removals. The feed rotated one card in and one out, the queue ran 34 filings, and four guides came out of the pass: SEC 8-K deadlines, Merkle proofs and proof of reserves, OpenAPI and webhook HMAC tooling, and a decimal invoice audit.**

```
Window:        2026-12-23T17:00Z (10:00 MST midday read) to 2026-12-24T04:01Z (21:00 MST evening read), about 11 hours
Documents:     23 maps named, 21 server-bearing all 200 (19 shards, priority, remote)
Raw:           51,375 shard <loc> rows plus priority 236 and remote 15
Union:         36,228 keys against 35,751 = 477 additions, 0 removals (484 raw adds collapse to 477 after %23 fragment normalisation)
Stamps:        48,111 lastmod rows, 33,856 distinct stamps; 1,621 rows at or after the 17:00Z cutoff over 1,151 keys (477 new, 674 restamps); newest 2026-12-24T03:18:04Z
Feed:          200 at 145,735 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 1 in, 1 out
Queue:         #10565-#10598, 34 filings
Shipped:       4 servers with guides
```

## The directory: 477 additions from a shard refill and a new shard

`/sitemap.xml` now names **23** maps from **22**: nineteen numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, plus `static.xml` and `skills.xml`. Of those **21** are server-bearing and all answered **200**. The nineteen shards returned **51,375** raw `<loc>` rows against 51,088 across eighteen shards at the 17:00Z capture; `priority-servers.xml` **236** rows and `remote-mcp-servers.xml` **15**.

Every per-map distinct count held except two, and a new shard appeared: `servers/18` read **2,000** distinct against **1,752** and `servers/19` (new in the index) read **229**. `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` **1,999**, `servers/7` to `servers/18` **2,000** each.

The baseline file carries **35,751** distinct keys. The normalised union is **36,228**: **477 additions and 0 removals**, all 477 sitting in `servers/18` (**248**) and `servers/19` (**229**). Stamps on the additions: 471 at `2026-12-24T00:xxZ`, 5 at `01:xxZ` and 1 at `02:xxZ` (17:xx to 19:xx MST on December 23), inside the window.

**The raw-vs-normalised gap.** Before `%23` fragment normalisation the diff reads 484 additions and 6 removals; the 7 extra additions are fragment anchors of slugs already in the baseline (`actimateai/actimate-plugin`, `ahmedkhaleel2004/gitdiagram`, `ai-shopping-feeds/ai-shopping-feeds-mcp`, `openllmsh/npm`, `podop29/shotpipe-mcp`, `rsjii/touchdown`, and `orcasecurity/orca-skills` which already kept its plain entry). Normalised: **477 additions, 0 removals**.

**Composition of the 477:** 25 `apify-com-*` actor listings, 325 other single-segment pages (mostly vendor docs, `connect` and `agents` pages) and 127 namespaced `owner/repo` listings. Eight of the 477 are slugs of filings the midday report already dispositioned (`automatepage-com-docs-ai-assistant`, `hnnu09/jiefeng-amazon-mcp`, `naive-one/irs-fax-preflight`, `naive-one/true-solar-time-bazi-audit`, `signmark/craftpodium-mcp`, `sunfield-dev-mcp-server`, `zzhjjd100-dot/agent-memory-lite`, `zzhjjd100-dot/spanpaw-lite`), all held there and left on their class shelves here.

A `lastmod` scan over the twenty server maps returned **48,111** rows and **33,856** distinct stamps, with **1,621** rows at or after the **17:00Z** cutoff over **1,151** keys: **477** of those keys are the additions and **674** are baseline keys restamped. Newest stamp: **2026-12-24T03:18:04Z**.

## The feed: one card in, one out

mcp.so `/feed` answered **200** at **145,735 bytes** (was 146,759), with **37** card links over **37** distinct slugs (**33** `/servers/` and **4** `/agents/`) and **30** stamps. Against the stored 17:00Z capture, one slug is new and one rotated off.

- **`/servers/pslscore-a46597`** (stamp `12/24/2026, 02:27 AM` UTC): PSLScore, a hosted endpoint at `https://pslscore.ai/api/mcp`, 8 tools that convert facial-trait sliders to a 1.0 to 8.0 PSL score, return tier definitions, convert scales and recommend hairstyles for a face shape. Held on the appearance-scoring shelf; outside the business-operator scope of this catalog.
- Rotated off: `/servers/traxy-0c3a22`.

## The queue: 34 filings, four shipped

The queue ran **#10565-#10598**, **34** filings, read with bodies in one authenticated call. Four were driven to guides: **#10578 Endpoint Factory**, **#10580 SpecForge MCP**, **#10584 Invoice and Receipt QA** and **#10592 Merkle Proofs and Proof of Reserves**. Two are listing corrections (not submissions): **#10574 server-noonien** and **#10576 CryptoQuant**. One is a duplicate: **#10598 Tik2Text** is already catalogued ([tik2text-mcp](/hermes/mcp/servers/external/tik2text-mcp/), added 2026-12-18).

**Held, with the shelf named (27):** **#10565 California CSLB Contractor License Verifier**, **#10566 B2B Invoice and PO PDF Reconciling Parser**, **#10567 Domain RDAP, SPF/DMARC/DKIM and TLS Inspector**, **#10568 US DOT FMCSA Carrier Safety Verifier** and **#10569 Florida DBPR Contractor License Verifier** (one wellversed fleet of five Apify actors, `topical-acacia-xsr--*.apify.actor/mcp`; licence-verification and compliance-data shelf), **#10570 bb84 Wallet** (hosted USDC and EURC wallet, OAuth 2.1 with passkey; crypto wallet shelf), **#10571 PipeDM** (social DM CRM; public initialize and tools/list at `pipedm.com/mcp` as pipedm 1.4.0; social DM shelf), **#10572 Otobiz** (social media automation at `mcp.otobiz.ai`, OAuth 401 with 12 scopes; social scheduling shelf), **#10573 Flint CRM** (CRM at `app.flintcrm.com/api/mcp`, OAuth 401 with protected-resource pointer; CRM shelf), **#10575 Domain Hound** (keyless at `mcp.domainhound.dev/mcp` as domainhound-mcp 0.1.8, 6 tools; domain and naming shelf beside the naming briefs in the catalog), **#10577 FreePDFLab** (local stdio Indian exam-form photo and PDF tool; exam-forms shelf), **#10579 Instagram Posts Scraper** (Apify actor scraper shelf), **#10581 Allius** (PII redaction, 401 with protected-resource pointer at `allius.app/mcp`; privacy shelf), **#10582 APIKami** (45 official-source tools; `tools/list` public, `tools/call` returned `-32001` Unauthorized: Missing API credentials; data-aggregator shelf), **#10583 Vehicles.dev** (US vehicle data, 401 with `Bearer realm="vehicles.dev"`; vehicle-data shelf), **#10585 CS and Review Safety QA** and **#10586 Web SEO, OG and WCAG Audit** (the other two servers of the same MCPlix engine as the shipped invoice QA; single-author fleet, standouts catalogued, these two held), **#10587 APIHub Data Services** (18 tools over 16 data services, `tools/call` keyed; data-services shelf), **#10588 CloneSite** (website cloning, 401 with protected-resource pointer and scope `clone`; web-clone shelf), **#10589 signal-brief-lite**, **#10590 plancraft-lite**, **#10595 caldav-lite** and **#10596 garmin-lite** (four zzhjjd100-dot local stdio Python plugins; personal-productivity shelf; two siblings from the same author were already held at midday), **#10591 HYDRA (hydra-bsc-fleet)** (BSC token due diligence, x402 in USDT; crypto token-risk shelf), **#10593 Health Vietnam** (403 `suspicious_client_blocked` from this egress, a client-fingerprint block; health reference shelf), **#10594 PhoneOnPC** (39-tool Windows iPhone and Android control; device-automation shelf) and **#10597 RefMuse MCP** (local stdio game-art reference library; game-art shelf).

## Shipped: four guides

### Endpoint Factory MCP - SEC 8-K deadlines and merger terms

`chatmcp/mcpso` filing **#10578**; endpoint `https://web-production-5b4f3753.up.railway.app/mcp`, keyless **initialize 200** on protocol **2025-06-18** as **Endpoint Factory** **1.0.0** with **8** tools and `mode: preview`. The four SEC tools returned **501** listing and trading deadlines (RIBB, Ribbon Acquisition Corp., request_hearing deadline 2026-06-11; GOCO, GoHealth, trading_suspension 2026-06-16 under rule 5550(b)(2)), **343** merger outside dates (SGN, Signing Day Sports, 2026-02-17 amended), **847** merger terms (CMRC, Commerce.com, $4.15 cash per share filed 2026-12-23; PEN, Penumbra, $374.00 plus 3.8721 exchange) and **167** reverse splits (LGVN 1-for-10, new CUSIP 54303L302), every row carrying a `source_sentence` and a sec.gov `filing_url`. `python_upgrade_check` on pandas 1.5.3 to 2.2.3 named `pandas.DataFrame.append` removed and `pandas.read_csv` signature-changed; `esports_model_track_record` returned 39 graded CS2 forecasts (log loss 0.6796 against a coin-flip 0.6931). Defects recorded: registry 1.2.0 and 1.2.1 against serverInfo 1.0.0; preview payment mode with no x402 protocol set; deadlines parsed from prose. Guide: `/hermes/mcp/servers/external/endpoint-factory-mcp/`.

### Merkle Proofs and Proof of Reserves MCP - proofs and exchange reserves

`chatmcp/mcpso` filing **#10592**; endpoint `https://themerkle.com/mcp`, keyless **initialize 200** on **2025-06-18** as `merkle-proof-of-reserves` **1.0.0**, **5** tools, registry `io.github.marginsystems/merkle-proof-of-reserves` **1.0.0**, MIT repository. `exchange_proof_of_reserves` returned **10** exchanges, all `reserves_and_liabilities`: Binance and Gate use a Poseidon Merkle tree with a zk-SNARK, Bybit and OKX a Merkle sum tree (OKX a zk-STARK), Bitget a SHA-256 sum tree cut to 64 bits, Kraken SHA-256 with leaves cut to 64 bits; snapshots Bybit 2026-12-01, OKX 2026-12-03, Bitget 2026-12-14, Crypto.com 2022-12-07, four null (Binance's page refuses automated requests). `build_merkle_tree` (sha256, four leaves, `proofsFor: [0]`) returned root `1f2829c6...` and a two-step proof; `verify_merkle_proof` returned `valid: true` for `alice` and `valid: false` for a tampered leaf; `verify_bitcoin_inclusion` on the genesis transaction returned `proven`, block 0, **981,387** confirmations, all three cross-checks true. Only Binance, Bitget, Bybit, Gate and Kraken can be re-verified from a customer file. Guide: `/hermes/mcp/servers/external/merkle-proof-of-reserves-mcp/`.

### SpecForge MCP - OpenAPI diff, webhook HMAC and MCP audit

`chatmcp/mcpso` filing **#10580**; endpoint `https://replay.specforge.dev/mcp`, keyless **initialize 200** on protocol **2025-03-26** as `specforge-mcp` **1.2.0**, **9** tools, server card 200, registry `io.github.specforge-dev/specforge-mcp` 1.0.0 to 1.2.0 (endpoint at latest), MIT repository. `audit_mcp_server` on the server's own endpoint returned score **100**, grade **A**, 9 tools, 1,438 tokens, seven checks passing (CORS `OPTIONS 204` with `Access-Control-Allow-Origin: *`); `sign_webhook_headers` for Stripe produced a `t=...,v1=...` header that matched a manual HMAC-SHA256; `verify_webhook_hmac` returned `verified` on the fresh header and `invalid` with a one-byte body change; `diff_mcp_tools` flagged `REQUIRED_PARAM_ADDED` (get_order.expand) as breaking and `TOOL_ADDED` (list_orders) as non-breaking, tokens 35 to 69; `diff_openapi_specs` flagged a new required query parameter; `generate_deterministic_mock` returned a schema-valid object. Replay inbox tools not driven. Guide: `/hermes/mcp/servers/external/specforge-mcp/`.

### Invoice and Receipt QA MCP - decimal invoice audit

`chatmcp/mcpso` filing **#10584**; endpoint `https://invoice-receipt-qa-mcp.onrender.com/mcp`, keyless **initialize 200** on **2025-06-18** as `invoice-receipt-qa` **1.0.0**, **5** tools, registry `io.github.imloveleejoy-code/invoice-receipt-qa` **1.0.0**. `audit_invoice_math` on an invoice whose line total read 900.00 for 2 x $500.00 and whose subtotal, tax and total were all built on it returned `needs_fix`, score 20, "4 of 5 checks failed", computed subtotal 1,150.00, tax 115.00 and total 1,265.00, with `IR-MATH-01` and `IR-MATH-02` and one-line fixes; `detect_duplicate_charges` scored three same-reference Adobe charges `duplicates_found` 100; `screen_invoice_fraud` returned `caution` 30 with two signals; `normalize_financial_fields` refused to guess `03/04/2026` (ambiguous, both readings); `calc_margin_breakeven` returned net profit 14.55, margin 58.20%, breakeven 10.01. Defect recorded: an unrecognised argument (`card_fee_pct`) was silently ignored and fees computed at zero. Its two sibling servers from the same author were held. Guide: `/hermes/mcp/servers/external/invoice-receipt-qa-mcp/`.

## Listings

Re-measured at this pass: mcp.so `/servers/corpusiq-docs` **200** (860,122 bytes) and `/server/corpusiq` **404**; glama `/mcp/connectors/io.corpusiq/multi-source-mcp` **200** (594,304 bytes); the mcpservers.org sitemap union carries both `servers/corpusiq-io` and `servers/corpusiq/corpusiq-docs`, its `/servers/corpusiq-io` detail route answered **403** to curl (Cloudflare edge block, as before); the official registry holds `io.corpusiq/multi-source-mcp` 1.0.0 through **1.0.3**. Smithery not re-measured.

## Verification

- `/sitemap.xml` names **23** maps, **21** server-bearing, all 200; 19 shards 51,375 raw `<loc>` rows, priority 236, remote 15.
- Per-map distinct: servers/1 1987, /2 1990, /3 1994, /4 1999, /5 1996, /6 1999, /7 to /18 2000 each, /19 229; baseline 35,751 keys; union 36,228 = **477 additions, 0 removals** (484 raw adds collapse to 477 after `%23` normalisation; 7 fragment anchors of baseline slugs, 6 raw removals are the same flips).
- Additions all in servers/18 (248) and servers/19 (229); stamps 471 at 00:xxZ, 5 at 01:xxZ, 1 at 02:xxZ on 2026-12-24.
- `lastmod`: 48,111 rows, 33,856 distinct stamps, 1,621 rows at or after the 17:00Z cutoff over 1,151 keys (477 new, 674 baseline restamps); newest 2026-12-24T03:18:04Z.
- mcp.so `/feed` 200 at 145,735 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 1 in (pslscore-a46597), 1 out (traxy-0c3a22).
- chatmcp/mcpso issues #10565-#10598 read with bodies in one authenticated call; 34 filings; 4 shipped, 27 held with shelves named, 2 listing corrections, 1 duplicate.
- Endpoint Factory: 6 tools driven keyless; Merkle: 4 of 5 driven keyless; SpecForge: 7 of 9 driven keyless; Invoice QA: 5 of 5 driven keyless. No account was created, no OAuth token held and no message sent.

## External catalog

Four guides added at this pass, taking the external catalog to **1,548** guide directories and the `hermes/mcp` Markdown total to **2,135**.
