---
title: "MCP Server Discovery - December 8, 2026 (Night)"
description: "Night sweep: the directory added 320 raw entries and no products, and four guides came from the queue and the feed, led by a B2B review surface."
category: "Research"
added: 2026-12-08
source: "mcpservers.org /sitemap.xml and its fourteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read 2026-12-08 at 10:01Z to 10:03Z and diffed against the 04:02Z capture on disk (27,707 lines); mcp.so /feed read 2026-12-08 at 10:04Z and diffed against the saved 21:02 MST feed; the chatmcp/mcpso queue window #9172-#9195 read the same hour; POST initialize, tools/list and tools/call on https://peerspot.com/mcp, https://crondoctor.site/mcp, https://getdatamask.site/mcp and https://rollingstyle.org/mcp"
tags: [mcp, discovery, sweep, night]
last_updated: "2026-12-08"
---

# MCP Server Discovery - December 8, 2026 (Night)

**The 03:00 MST tick, about six hours after the evening pass closed its capture at 04:02Z. The directory moved 320 raw entries while the product set did not move at all, and all four ships came from the queue and the feed: a B2B software review surface, a cron diagnostic, a Postgres masking planner and a live resale price guide.**

```text
Window:     2026-12-08T04:02Z to 2026-12-08T10:00Z, about six hours
Canonical:  14 numbered maps + priority + remote, all 200
Raw:        42,569 <loc> across the fourteen shards, priority 268, remote 15
Union:      27,706 keys against 27,706, 1 addition and 1 removal, neither a product
Feed:       200 at 157,991 bytes, 35 anchors, 35 distinct slugs, 30 stamps, 3 in and 3 out
Queue:      #9172-#9195, 24 filings
Shipped:    4 servers with guides
```

## A directory that moved 320 raw entries and zero products

The sitemap index named **18** maps. The **14** numbered server shards all answered **200** with per map raw counts of `4,176 / 2,533 / 2,976 / 3,174 / 3,323 / 2,878 / 5,896 / 2,724 / 2,634 / 2,597 / 2,518 / 2,390 / 2,401 / 2,066`, summing to **42,286**; `priority-servers.xml` returned **268** raw entries and `remote-mcp-servers.xml` **15**, for **42,569** in total against **42,249** at the evening read, a rise of **320**.

The keyed union, normalised for locale prefixes across all three route families, is **27,706** on both sides of the window: **1 addition** (`/remote-mcp-servers/clockwise`, the non-locale form of a listing the union already carried under its locale forms) and **1 removal** (`/servers/strunk-io-docs`, a `-docs` mirror route). Neither is a product, so the directory contributed **zero** new servers for the second pass running.

The stamp window agrees. **237** `lastmod` rows across the server maps carry a stamp at or after the **04:02Z** cutoff, they resolve to **124** distinct keys, and every one of those keys is already in the prior union: they are restamps, not arrivals. The newest stamp on the surface is **2026-12-08T08:29:17Z** (`maciekzygmunt/excaliself`), a listing the evening capture already held.

Reporting the three numbers together is what separates this from a dead read: raw count up, key set flat, and a stamp window full of held keys.

## Four ships

- [PeerSpot MCP - B2B Software Reviews for Agents](/hermes/mcp/servers/external/peerspot-mcp/) - **the review evidence behind a software choice in a shape an agent can quote: category boards with rank, rating, review count and mindshare with year over year change, product pros and cons, and full review objects with the body split into thirteen fields.** Measured keylessly: `initialize` **200** as `peerspot` **1.0.0** on protocol **2025-06-18** with `tools`, `prompts`, `resources` and `logging`, `tools/list` **200** with **6** tools, `show_category` on `CRM` returning `productCount` **228** and a top five of Zoho CRM (rank **1**, **4.1**, **11** reviews, mindshare **2.2** against **1.5**, **+46.0** percent), Microsoft Dynamics CRM (**3.9**, **+9.3**), Salesforce Sales Cloud (**4.2**, **+16.2**), LeadSquared (**4.0**, **+43.0**) and monday.com (**4.7**, mindshare **1.2** against **1.3**, **-8.2**), `get_product_profile` by id **19049** returning Zoho CRM pros and cons plus category ranks, `fetch_product_reviews` on Zoho CRM with a 4 star floor returning **12** reviews at **55,094** bytes with `use_case`, `valuable_features`, `stability_issues`, `scalability_issues`, `customer_service`, `previous_solutions`, `ROI`, `setup_cost`, `deployment_model` and the rest, a per review URL and a `published_at` date, and `get_report` returning a tokenised `CRM Report` PDF link rebuilt **2026-11-22**. Limits recorded: name resolution is literal (`HubSpot` resolved to HubSpot Service Hub with zero reviews, `Salesforce` to product **39005** rather than Sales Cloud **18219**), `compare_products` returned empty `comparisons` and `sharedCategories` for three products from different categories, the review base is PeerSpot's own campaign-collected corpus, and the contact fields were null while the reference and contact flags were present.
- [CronDoctor MCP - Cron and Crontab Checks for Agents](/hermes/mcp/servers/external/cron-doctor-mcp/) - **the first surface here built for the morning a backup, an ETL load or a report job does not show up: validate the expression, review the whole crontab, explain the failure from its output.** Measured keylessly: `initialize` **200** as `crondoctor` **1.0.0** on protocol **2025-06-18**, `tools/list` **200** with **3** tools, `check_cron_schedule` on `0 2 * * *` returning each field spelled out, a 1 day interval and the next five runs dated 9 to 13 December 2026, `*/15 * * * * *` refused with "expected exactly 5 fields, found 6" and the alternatives, `0 25 * * *` refused with "end of range (25) above maximum (23)", `check_crontab` on a four line sample returning "0 can't run, 4 warning(s)" with the missing trailing newline and three unredirected output jobs named, and `diagnose_job_failure` on a psycopg2 connection refused trace returning "Likely cause (medium confidence)", the quoted line and five numbered checks. Limits recorded: a real defect on `30 3 31 2 *` printing "Every ; next Mon 1 Jan 0001" for a February 31 expression, text in and text out only, one time zone per call, and the vendor's monitor is a separate product from this MCP surface.
- [DataMask MCP - Postgres PII Masking Plan for Agents](/hermes/mcp/servers/external/datamask-mcp/) - **the step between copying production to staging and leaking it: a per column masking plan decided from the schema alone, plus runnable `mask.sql` and the `check.sql` that proves it worked.** Measured keylessly: `initialize` **200** as `datamask` **1.0.0** on protocol **2025-06-18**, `tools/list` **200** with **2** tools, `plan_masking` on a two table **17** column schema returning "10 of 17 columns get a masking method" with a reason per column, `city` kept because "city alone is not identifying", `date_of_birth` reduced to `year_only`, `ip_address` to its /16, `stripe_customer_id` to a hashed `identifier`, and `card_last4` set to `null` with the note that the classifier chose `redact` but its values need 10 characters and the column holds 4; the generated `mask.sql` salts every fake value per run so joins survive and the fakes are not reversible, and `list_masking_methods` returned **16** methods with the types each fits. Limits recorded: PostgreSQL only, schema in and no rows in, SQL generated but never executed here, and the plan is a review artefact rather than a compliance decision.
- [Rolling Style MCP - Second-Hand Fashion Price Data](/hermes/mcp/servers/external/rolling-style-mcp/) - **what a used item actually clears at, with the sample size attached: live resale listings in Israel, per item detail and a category price guide that prints its own basis.** Measured keylessly: `initialize` **200** as `rollingstyle` **1.0.0** on protocol **2025-06-18**, `tools/list` **200** with **3** tools, `price_guide` on jeans returning "typical ₪60, common ₪50 to ₪100 (31 listings)" and "Based on 714 real listings", `search_listings` on the jeans category returning four rows at ₪100, ₪50, ₪30 and ₪60 with size, condition and city, `search_listings` with no arguments returning a Zara coat at ₪350 and three more items, `get_listing` on id **832** returning price, availability, size, condition, city and the seller text, and a brand query returning "No active listings matched" with the category browse route instead of an invented match. Limits recorded: Israel only with Hebrew titles, private sellers with no payment, shipping or buyer protection, three tools total, and figures that move as listings turn over.

## Twenty-four filings, #9172-#9195

The queue carried **24** filings between **04:31Z** and **09:52Z**. Two of the four ships came from it.

| Filing | Product | Disposition |
|---|---|---|
| [#9186](https://github.com/chatmcp/mcpso/issues/9186) | DataMask | **shipped** - keyless, plan plus both SQL files and the method list driven |
| [#9187](https://github.com/chatmcp/mcpso/issues/9187) | CronDoctor | **shipped** - keyless, all three tools driven on valid, invalid and failing inputs |
| [#9175](https://github.com/chatmcp/mcpso/issues/9175) | Rolling Style | **shipped** - keyless, six calls across all three tools |
| [#9169](https://github.com/chatmcp/mcpso/issues/9169) | BotsRated | held again after a driven re-test - **19** tools and a live store of **7,544** hosts, but it measures x402 and MCP **sellers** rather than a customer's business data, and it answered `not_covered` for our own host; the provider-measurement shelf, next pass if an operator-facing use appears |
| [#9190](https://github.com/chatmcp/mcpso/issues/9190) | workman.rent | held - first of the human task marketplace class and worth a pass of its own, but only `list_task_templates` answered publicly (**14** tools, everything else `invalid_token`), so the sandbox signup would have to run first |
| [#9192](https://github.com/chatmcp/mcpso/issues/9192) | Lidsradar | held - the leads shelf is already carried, and the listing's "10 leads free without a card" did not survive contact: all four calls including `radar_get_balance` returned `{"error":"Unauthorized"}` inside HTTP 200 |
| [#9173](https://github.com/chatmcp/mcpso/issues/9173) | TraderMarketCap | held - **19** keyless tools and a clean surface, on the crypto price shelf this catalog already carries several of |
| [#9189](https://github.com/chatmcp/mcpso/issues/9189) | RankPilot SEO audit | held - one tool, the SEO audit shelf carried by the audit console and the keyless audit guides |
| [#9188](https://github.com/chatmcp/mcpso/issues/9188) | ApplyLoop | held - resume against posting, the job matching shelf already carried |
| [#9174](https://github.com/chatmcp/mcpso/issues/9174) | OpenData Shop | held - **298** tools over retail and property sites priced per call through x402, the scraping aggregator shelf |
| [#9178](https://github.com/chatmcp/mcpso/issues/9178) to [#9184](https://github.com/chatmcp/mcpso/issues/9184) | BeatAPI fleet (7 filings) | held - one vendor's model wrappers behind a key, the media generation shelf |
| [#9177](https://github.com/chatmcp/mcpso/issues/9177) | Bzzoiro Sports Data | held - sports odds and results, the sports data shelf |
| [#9193](https://github.com/chatmcp/mcpso/issues/9193) | Zolid | held - a local stdio 3D builder on npm, developer tooling |
| [#9194](https://github.com/chatmcp/mcpso/issues/9194) | Crypto Swap No KYC | held - an anonymous swap service with a create path that moves funds, a class this catalog holds out of scope |
| [#9195](https://github.com/chatmcp/mcpso/issues/9195) | Devplan | held - OAuth product management tool, a product to run rather than a data surface |
| [#9191](https://github.com/chatmcp/mcpso/issues/9191) | Kompy (Walmart data) | held - `initialize` refused **401**, OAuth gated, e-commerce data shelf carried |
| [#9185](https://github.com/chatmcp/mcpso/issues/9185) | Stackhand | held - OAuth website builder, a product rather than a data surface |
| [#9176](https://github.com/chatmcp/mcpso/issues/9176) | PocketBase Cloud | held - OAuth infrastructure control plane, developer tooling |
| [#9172](https://github.com/chatmcp/mcpso/issues/9172) | Job Search MCP (7 boards, Arbeitsagentur) | held - a Bearer key on a 50 calls a month free tier, the job search shelf already carried |

## The feed, three in and three out

The mcp.so feed answered **200** at **157,991 bytes** with **35** anchors over **35** distinct slugs and **30** paired stamps, the newest reading `12/08/2026, 08:21 AM` UTC, about two hours before the read. Against the stored 21:02 MST document the slug set moved three in and three out.

| Arrival | Stamp (UTC) | Disposition |
|---|---|---|
| `/servers/peerspot` | 12/08/2026, 08:21 AM | **shipped** - keyless B2B software reviews, eight calls driven |
| `/servers/agent-room` | 12/08/2026, 06:12 AM | held - a shared room for several coding agents, **14** tools, developer tooling |
| `/servers/mora-ai-33d055` | 12/08/2026, 04:31 AM | held - **60** tools for ad creative generation, the media generation shelf |

The three departures (`dream-workforce`, `orla`, `web-page-viewer-for-ai-agents`) were all held dispositions from the December 6 pass, so their leaving the feed changes no record.

## Also identified (not catalogued)

The queue's business surfaces held with the shelf named: **BotsRated** on provider measurement, **workman.rent** on human task marketplaces pending a sandbox signup, **Lidsradar** on local and B2B leads with an auth gate its own listing understates, **TraderMarketCap** on crypto prices, **RankPilot** on SEO audit, **ApplyLoop** on job matching, **OpenData Shop** on scraping aggregators, the **BeatAPI** fleet on media generation, **Bzzoiro** on sports data and **Kompy** on e-commerce data. Out of scope by class: **Crypto Swap No KYC**. Products rather than data surfaces: **Devplan**, **Stackhand**, **PocketBase Cloud**, **Zolid**.

## Verification

All **16** server bearing maps answered **200** on the first attempt; the sitemap index was read before the shards so no path was assumed. The feed was diffed against the stored 21:02 MST capture on disk rather than against memory, and the three arrivals were identified from their own detail pages rather than from the card labels. Every ship was driven keylessly with `initialize`, `tools/list` and at least three `tools/call` requests, and every figure quoted above comes from a response body recorded at the timestamps in each guide's `source` field. Nothing was written on any of the four servers.
