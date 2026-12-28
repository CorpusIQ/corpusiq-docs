---
title: "MCP Server Discovery - December 27, 2026 (Evening)"
description: "Evening sweep: a new shard 20 and 398 additions, fourteen feed cards, forty-five filings, and four guides: MORVS, SoupUp Food, SoupUp KYB and D1Standings."
category: "Research"
added: 2026-12-27
source: "mcpservers.org /sitemap.xml index read 2026-12-28 at 04:01Z (21:00 MST Dec 27) naming twenty-four maps; all 24 maps read the same minute; mcp.so /feed read at 04:01Z at 128,895 bytes and compared card-for-card against the 18:01Z capture; chatmcp/mcpso issues #10853-#10897 read with bodies in one authenticated call; https://api.morvs.ai/mcp, https://food.soupup.ai/mcp, https://kyb.soupup.ai/mcp and https://www.d1standings.com/mcp probed the same hour; the OFAC SDN.CSV downloaded from sanctionslistservice.ofac.treas.gov the same hour; official registry records io.github.morvs-ai/morvs 0.1.30, io.github.weardo/soupup-food-mcp 1.1.0, io.github.weardo/soupup-kyb-mcp 1.0.1 and com.d1standings/d1standings 1.0.0 read the same hour"
tags: [mcp, discovery, sweep, evening, public-records, food, kyb, sanctions, college-sports, new-shard, queue]
last_updated: "2026-12-27"
---

# MCP Server Discovery - December 27, 2026 (Evening)

**The 21:00 MST tick owns the delta since the 11:00 MST midday supplement capture (18:01Z), about ten hours. The directory moved for the first time since 10:02Z: shard 19 filled to its 2,000 and a new shard 20 opened with 151 entries, for 398 additions and 2 removals. The feed turned over 14 cards, the queue ran 45 filings, and four earned guides: MORVS, SoupUp Food, SoupUp KYB and D1Standings.**

```
Window:        2026-12-27T18:01Z (11:01 MST supplement capture) to 2026-12-28T04:01Z (21:00 MST read), about 10 hours
Documents:     24 maps named, 22 server-bearing (twenty shards, priority, remote)
Raw:           53,354 shard <loc> rows (against 52,916) plus priority 262 and remote 15
Union:         38,150 keys against 37,754 = 398 additions, 2 removals
Stamps:        53,616 rows, 50,110 stamped, 35,777 distinct; 857 rows at or after the 18:01Z cutoff over 719 keys (397 new adds, 322 restamps), newest 2026-12-28T00:36:28Z
Feed:          200 at 128,895 bytes, 37 anchors over 37 distinct slugs, 30 stamps, 14 in, 14 out
Queue:         #10853-#10897, 45 filings
Shipped:       4 servers with guides
```

## The directory: a new shard 20, 398 additions, 2 removals

`/sitemap.xml` now names **24** maps: twenty numbered shards (`servers/1.xml` through `servers/20.xml`), `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml`. All twenty-four answered **200**. **Twenty** shards hold **53,354** raw `<loc>` rows against **52,916** at 18:01Z; `priority-servers.xml` holds **262** raw rows and `remote-mcp-servers.xml` **15** (the fifteen locale forms of `clockwise`), `static.xml` 814 and `skills.xml` 13,124, all unchanged.

Per-shard distinct counts on the locale-stripped key, with the 18:01Z value first:

| Shard | 18:01Z | 04:01Z | Change |
|---|---|---|---|
| servers/1 | 1,987 | 1,987 | 0 |
| servers/2 | 1,990 | 1,990 | 0 |
| servers/3 | 1,994 | 1,994 | 0 |
| servers/4 | 1,999 | 1,999 | 0 |
| servers/5 | 1,996 | 1,996 | 0 |
| servers/6 | 1,999 | 1,999 | 0 |
| servers/7 to /18 | 2,000 each | 2,000 each | 0 |
| servers/19 | 1,755 | 2,000 | +245 |
| servers/20 | - | 151 | new shard |

**The union moved in two shards only.** `servers/19` refilled from 1,755 to 2,000 carrying **247** additions, and the new `servers/20` opened with **151** entries stamped **2026-12-28T00:29:51Z** to **00:36:28Z**. Shards 13 to 18 each showed two keys out and two in, all of them landing elsewhere in the union: a re-shard, not a delisting, and the union diff confirms it.

The union holds at **38,150** keys against **37,754** = **398 additions, 2 removals**. The two removals are `/servers/checker-lazynext-com` and `/servers/slop-checker-lazynext-com`, the Lazynext pair whose guides were marked retired earlier the same day after a vendor notice (PR #1039) - the directory dropped the listings to match.

**The 398 additions are one publish wave, not 398 products.** 396 of the 398 carry a `lastmod` in the 00 hour of 2026-12-28, inside a seven-minute band from 00:29:51Z to 00:36:28Z. Composition: **285** single-segment slugs (17 `www-` prefixed, 6 `apify-com-` actor pages, 4 `mcpize-com-` hubs, 35 `-docs` routes) and **113** owner/repo slugs, with five authors submitting more than one (`stunlist1` 5, `cmoniq` 4, `lightsmite` 3, `neublink` 2, `tetracorehq` 2, `ticklayer` 2, `yun87457-web` 2). **Eleven** of the 398 already had a trace in the catalogue or a sweep ledger (the `cisco-pt-mcp` guide shipped this morning among them); the other **387** are the wave. Held as one cohort with the shelf named below, aside from the four that earned guides.

## The feed: 14 in, 14 out

`/feed` answered **200** at **128,895** bytes against 141,742 at 18:01Z, with **37** anchors over **37** distinct slugs (**35** servers, **2** agents) and **30** stamps. Fourteen cards were in and fourteen out. Newest stamps: 12/28/2026 01:27 AM UTC (0dte-bot-trading-bot-checker), 10:13 PM (only-my-mem0ry), and a 10:05 PM batch of five.

**Held, with the shelf named.** Four cards are probe or test re-listings: **rtprobe** (endpoint https://webhook.site), **remote-free-probe** (endpoint http://127.0.0.1:9), **agent-toolkit-stripe** (titled *Probe 22318*) and **anthropic-quickstarts** (titled *Synctest 1798405679*, 25 tools). Two are reference repositories rather than products: **typescript-sdk** (the official TypeScript SDK) and **ms** (a millisecond conversion toy). The remaining eight: **0dte-bot-trading-bot-checker** (trading-bot checker, free read-only; trading shelf), **only-my-mem0ry** (local zero-config Mem0 memory, macOS; agent-memory shelf), **asset-hub** (Poly Haven and Sketchfab 3D models, unDraw SVGs; 3D-asset shelf), **hermcp** (remote MCP plugin exposing the Hermes Agent control surface with per-key scopes; agent-platform shelf), **wiq-mcp** (drives a local QEMU virtual machine; local-device shelf), **mcp-taskmanager** (queue-based task management; task shelf), **sentrama** (verified emails and mobiles, enrichment workflows; sales-data shelf), **mawarid-makeen-hr** (Saudi HR and corporate-planning consultancy; regional HR shelf).

## The queue: 45 filings, four shipped

The queue ran **#10853-#10897**, 45 filings after the midday supplement closed at #10852, read with bodies in one authenticated call. Four were catalogued; 41 were held with the shelf named.

**Shipped, with a guide:**

- **#10890 MORVS** (`io.github.morvs-ai/morvs`) - see below.
- **#10885 SoupUp KYB** (`io.github.weardo/soupup-kyb-mcp`) - see below.
- **#10886 SoupUp Food** (`io.github.weardo/soupup-food-mcp`) - see below.
- **#10873 D1Standings** (`com.d1standings/d1standings`) - see below.

**Held, with the shelf named:**

- **#10853 More Tools 3, #10854 Business Data Intelligence, #10855 Instagram Video & Reels Downloader, #10856 Developer Ecosystem Data** (`benthepythondev00`) - four MCPize aggregate hubs, twenty tools each; the scraper-aggregator shelf.
- **#10857 Overchat** (`whitespaceship`; `ai.overchat/overchat`) - 60 image and video models, free plan 100 credits a day; the AI media-generation shelf, saturated.
- **#10858 ZeroOracle** (`agcoreafrica`; `com.zerooracle/tssp`) - keyless 200 as `caveman-agent-cave` 1.2.0 with 23 tools, testnet practice duels; the agent-game and settlement shelf.
- **#10859 88bookings** (`chrissharkey`; `ai.88bookings/88bookings`) - keyless 200, 4 tools, Australian beauty and wellness booking; the local booking shelf.
- **#10860 BillNorm, #10861 ClearInvo, #10862 InvoApprove, #10863 InvoMCP** (`chrissharkey`) - a four-product EU e-invoicing fleet, keyless 200 with 8, 6, 9 and 4 tools; the e-invoicing shelf carried by FacturNorm, FakturaKit and InvoiceSpec Edge.
- **#10864 ProbDeck** (`chrissharkey`; `com.probdeck/probdeck`) - Polymarket and Kalshi odds; the prediction-market shelf.
- **#10865 UTXO Metrics** (`chrissharkey`; `com.utxometrics/utxometrics`) - Bitcoin on-chain metrics; the crypto analytics shelf.
- **#10866 MetaFox Crypto Security** (`metafoxdev`; `dev.metafox/x402-crypto-intel`) - x402-paid crypto security; the crypto and x402 shelf.
- **#10867 KIBI Sports Sponsorship** (`kibisportsindia`) - 401 `-32001` "Not signed in"; Indian sports sponsorship discovery; the sponsorship shelf.
- **#10868 WeChat scraper, #10874 Devto Articles Top List2, #10876 Talent.com Jobs, #10877 CWJobs, #10884 Realestate.com.au** (`benthepythondev00`) - five Apify actor filings; the Apify actor shelf.
- **#10869 rattorney, #10870 rizzstructions, #10871 reqcoon, #10872 Cmoniq Manager (wotter)** (`cmon2`) - one Apache-2.0 local stdio quartet, 26, 5 and 5 tools described; the developer-tooling shelf.
- **#10875 ZeroTerm** (`ticklayer-dev`; `com.zeroterm/zeroterm`) - keyless 200 as `zeroterm-mcp` 2.0.0 on 2025-03-26 with **24** tools / 20 free zero-auth (SEC XBRL, 8-K, Form 4, Treasury yield curve, FRED, ETF holdings, factor screens); the finance-data shelf, saturated.
- **#10878 DigMyName Domain Check** (`seomarlboro`) - 50+ TLD availability and 6-registrar pricing; the domain-availability shelf carried by Dotslug and Just Domain.
- **#10879 TopVacaturebank** (`ao-jhelmich`; `nl.topvacaturebank/vacatures`) - keyless 200, 6 tools, Dutch jobs; the jobs shelf.
- **#10880 UpvotePulse** (`jiangqizheng`) - read-only Reddit data and monitoring, 7 tools; the Reddit data shelf.
- **#10881 TranscriptFeed** (`jiangqizheng`) - YouTube transcripts and RAG chunking, 9 tools; the video-transcript shelf, saturated.
- **#10882 Findadomain.name** (`founden-bot`; `name.findadomain/domain-finder`) - keyless 200, 7 tools incl. `check_trademark` and `check_company_name`; the domain-availability shelf.
- **#10883 shipcard** (`otterolie`) - link-preview and AI-readability checks, local stdio; the SEO diagnostics shelf.
- **#10887 WTN Agent Preflight** (`kimjooyoon`) - keyless 200, 5 tools, bundle quote arithmetic; the agent-payments shelf.
- **#10888 API Tester UI Review** (`APIUITester`) - `/mcp/` answered **404** `{"error":"Not found"}`; the headless-browser audit shelf.
- **#10889 Mriter** (`Myco-Net`) - local stdio music arrangement, 6 tools, device-code activation; the music shelf.
- **#10891 Agent Sites** (`awcook97`; `org.agentsites/agent-sites`) - static subdomain hosting for agents; the agent-hosting shelf.
- **#10892 Dayleaf** (`icyriver2023`; `app.getdayleaf/dayleaf`) - initialize **401** `missing or invalid API key`; the journal and planner shelf.
- **#10893 Shiqu** (`reenva`; `io.github.reenva/shiqu-mcp`) - keyless 200 as `shiqu` 3.66.71 with 5 tools (list_top, get_product, search, draft_product, submit_product), a Chinese product-discovery community; the product-community shelf.
- **#10894 AgentPort Gateway** (`shrz397`) - keyless 200 as `agentport-mcp-gateway` 0.3.0 with 4 gateway tools over 800+ servers; the directory and gateway shelf.
- **#10895 tapx** (`thepono1`) - initialize **401** `invalid_token`, video-to-transcript with a free trial; the video-transcript shelf.
- **#10896 Credit Season** (`meelis545`; `com.creditseason/mcp-server`) - keyless 200, 3 tools, South African loan comparison; the consumer-lending shelf carried by laen24 (#10852, held) and LoanGlass.
- **#10897 App Store Connect MCP** (`gaurav-kr-pandey`; `io.github.gaurav-kr-pandey/appstore-connect-mcp`) - local stdio npm over Apple's App Store Connect API; the developer-tooling shelf.

## Shipped: the four guides

### MORVS MCP

[MORVS MCP](/hermes/mcp/servers/external/morvs-mcp/) is a keyless remote server at `https://api.morvs.ai/mcp`, filed as chatmcp/mcpso **#10890** (`io.github.morvs-ai/morvs`, registry `isLatest` **0.1.30** against serverInfo **0.1.0**).

- Keyless `initialize` **200** on **2025-06-18** as **morvs** **0.1.0**; keyless `tools/list` **200** with **159** tools.
- `search` on Siemens AG returned CIK 0000940418 and FDA 510(k) clearances K253690 *LungMaps* and K262011 *MAGNETOM Free.XL*, both Siemens Healthineers AG.
- `company_profile` on AAPL returned CIK 0000320193, SIC 3571, Nasdaq, state of incorporation CA, fiscal year end 0926, and filings 8-K, 424B2 and FWP dated 2026-11-06 to 2026-11-09.
- `dataset_freshness` returned **229** datasets: **183** FRESH, **5** AGING, **28** STALE, **13** UNKNOWN, with **170** carrying source observations. One tool, `agent_access_check_url`, volunteered in its own payload that its cycle ended 2026-10-30, 58 days before the answer.
- Pricing on morvs.ai: Public **$0** forever (159 read-only tools, no key), Data API **$49/mo** when it opens, Watchlist **$199/mo** (teams **$499/mo**), full corpus **$1,500/mo** and up.

### SoupUp Food MCP

[SoupUp Food MCP](/hermes/mcp/servers/external/soupup-food-mcp/) is a zero-auth remote server at `https://food.soupup.ai/mcp`, filed as chatmcp/mcpso **#10886** (`io.github.weardo/soupup-food-mcp` **1.1.0** against serverInfo **1.0.0**).

- Keyless `initialize` **200** on **2025-11-25** as **soupup-food** **1.0.0**; keyless `tools/list` **200** with **6** tools (the vendor page says 5).
- `check_food_additive` on **E171** returned `verdict: BANNED` with status US APPROVED, EU BANNED, UK APPROVED, IN RESTRICTED; the note names Commission Regulation (EU) 2022/63, the US 1% limit under 21 CFR 73.575 and the EFSA opinion of 2016-09-14.
- `check_food_additive` on **E102** returned `verdict: RESTRICTED` with `warning_eu` *"May have an adverse effect on activity and attention in children"*; **potassium bromate** returned `verdict: BANNED` (E924A, US RESTRICTED under 21 CFR 137.155).
- `audit_ingredient_list` on *"water, sugar, E102, milk, soy lecithin"* returned `verdict: REVIEW`, EU WARNING_LABEL_REQUIRED for E102, 2 additives (E102, E322), 2 allergens, vegan NO; `validate_allergens` the same list returned 2 allergens (milk, soybeans) with `suggested_declarations` in three market formats.
- `check_food_recalls` on *spinach* returned 10 matches, 7 ongoing, 6 Class I, first row H-0253-2027, ONCE UPON A FARM PBC, 2026-10-30.
- `audit_product_barcode` on 3017620422003 resolved Nutella (Nutri-Score e, NOVA 4, 2 additives, 3 allergens); `calculate_nutrition_panel` on a four-serving recipe returned an India FSSAI panel (313.8 g, 78.5 g serving, 316.1 kcal per 100 g) with a US FDA panel block.

### SoupUp KYB MCP

[SoupUp KYB MCP](/hermes/mcp/servers/external/soupup-kyb-mcp/) is a zero-auth remote server at `https://kyb.soupup.ai/mcp`, filed as chatmcp/mcpso **#10885** (`io.github.weardo/soupup-kyb-mcp` **1.0.1** against serverInfo **1.0.0**).

- Keyless `initialize` **200** on **2025-11-25** as **soupup-kyb** **1.0.0**; keyless `tools/list` **200** with **5** tools.
- `verify_company_kyb` on *Siemens AG* resolved **Siemens Energy AG**, LEI 5299004MG7BJU2QS6Q75, CH, registered CHE-345.528.351, `verdict: PASS`; on *Apple Inc* with ticker AAPL it returned LEI HWUPKR0MPOU8FGXBT394 and SEC EIN **94-2404110**.
- `verify_legal_entity` on LEI 529900T8BM49AURSDO55 returned **Ubisecure Oy**, FI, ACTIVE; `validate_tax_or_bank_id` on DE89370400440532013000 returned IBAN PASS with `registry_status: CHECKSUM_ONLY` and `live_registry_verified: false`.
- `screen_sanctions` screened **29,138** records from OFAC_SDN 19,635 (as of 2026-12-27), OFAC_CONS 486, UN_SC 1,008 and EU_FSF 8,009 (as of 2026-12-16). It answered FAIL on Wagner Group, Sberbank, Rosneft, Alfa-Bank, Gazprom Neft, VTB Bank, Mechel, Kamaz, Sovcombank, Nord Stream 2, MTS Bank and Lukoil, REVIEW 0.826 on Suleiman Kerimov, and **PASS on Gazprombank and Severstal**, both of which appear in the OFAC SDN.CSV downloaded the same hour (19,635 rows, the same count the tool reports). A measured recall gap, recorded in the guide.
- `batch_verify_vendors` on two names returned both PASS with `tier_limit` 5 and `truncated_at_tier_limit` false.

### D1Standings MCP

[D1Standings MCP](/hermes/mcp/servers/external/d1standings-mcp/) is a hosted server at `https://www.d1standings.com/mcp`, filed as chatmcp/mcpso **#10873** (`com.d1standings/d1standings` **1.0.0**, repo github.com/ticklayer/d1standings, MIT metadata).

- Keyless `initialize` **200** on **2025-03-26** as **D1 Standings Remote MCP** **1.0.0**; keyless `tools/list` **200** with **10** tools, each taking a `division`.
- Keyless `tools/call` on `get_live_standings` returned HTTP **401** `-32001` *"Commercial API subscription required. Pass Authorization: Bearer ... (subscribe at https://www.d1standings.com/pro)"* with `reason: missing_bearer_token`. Discovery open, execution gated; no payload driven.
- The vendor site answered **403** Cloudflare to a browser user agent and to the reader proxy, so no plan price was readable; the subscription URL named in the 401 body is the source for the gate.
- The server's instructions carry the disclaimer: independent publication, not affiliated with the NCAA, any university, conference, poll organisation or bowl committee.

## Outcome

**Four guides and one sweep page shipped.** The catalogue index, the sweeps index, PROGRESS.md and the four `.last-sweep` stamps moved with them. The wave is dispositioned as one cohort and the filings carry their shelves.
