---
title: "MCP Server Discovery - December 6, 2026 (Evening)"
description: "Evening sweep: a 42,126-entry canonical with zero new products, four feed arrivals and four guides from a 29-filing queue."
category: "Research"
added: 2026-12-06
source: "mcpservers.org /sitemap.xml and its sixteen server-bearing maps read 2026-12-07 at 04:08Z to 04:12Z and diffed against the 18:00Z capture of 2026-12-06; the mcp.so /feed read 2026-12-07 at 04:05Z and diffed against the stored 17:00Z document; the chatmcp/mcpso queue window #9038-#9067 read the same hour; POST initialize, tools/list and tools/call on https://mcp.vapesocietysupplies.com/mcp, https://mcp.tenderkit.pl/mcp and https://app.mihenkai.com/mcp, and POST initialize plus the protected-resource document on https://agents.firmable.com"
tags: [mcp, discovery, sweep, evening]
last_updated: "2026-12-06"
---

# MCP Server Discovery - December 6, 2026 (Evening)

**The 21:00 MST tick, about ten hours after the midday supplement closed its capture at 18:00Z. The directory added 41 raw entries and not one new product. The feed carried four cards and the queue carried 29 filings, and every ship in this pass came from those two surfaces.**

```
Window:        2026-12-06T18:00Z to 2026-12-07T04:12Z, about ten hours
Canonical:     18 maps named, 16 server-bearing read, all 200
Raw:           42,126 <loc> across the sixteen against 42,085
Union:         27,445 keys against 27,442, 7 additions and 4 removals
Stamps:        2 rows at or after the cutoff, both restamps
Feed:          200 at 159,209 bytes, 37 anchors, 37 distinct slugs, 30 stamps
Queue:         29 filings, #9038-#9067
Shipped:       4 servers with guides
```

## A canonical that moved and did not grow

All sixteen server-bearing maps answered **200**. The fourteen numbered shards returned **4,127 / 2,490 / 2,986 / 3,161 / 3,314 / 2,884 / 5,833 / 2,775 / 2,671 / 2,582 / 2,502 / 2,427 / 2,416 / 1,692**, `priority-servers` **251** and `remote-mcp-servers` **15**, which sums to **42,126** against **42,085** at the 18:00Z read. Nine maps rose, five fell and two held, so the raw total is composition rather than growth.

The keyed union is **27,445** against **27,442** on the same normaliser: **7 additions and 4 removals**, and the whole of it decomposes without a single new product.

| Addition | What it is |
|---|---|
| `ahmedkhaleel2004/gitdiagramuse-gitdiagram-from-ai-agents` | a fragment form (`#use-gitdiagram-from-ai-agents`) collapsed into the slug |
| `ai-shopping-feeds/ai-shopping-feeds-mcpreadme` | the same, `#mcp-readme` collapsed into the slug |
| `podop29/shotpipe-mcpshotpipe-mcp` | the same, `#shotpipe-mcp` collapsed into the slug |
| `orcasecurity/orca-skillsmcp-configuration` | a documentation route for a skills page in a namespace the index already holds nine times |
| `briefcase-mcp` | a product this catalog guided on the midday pass, the directory catching up |
| `play-digital-signage-mcp` | the night pass's ship, same thing |
| `blakehbops/hackbait-mcp` | a listing the feed carried at 02:07Z and the night pass measured and held |

The four removals are the three superseded fragment forms above and `piotrzapolski/booksy-mcp`, absent from this capture while two other booksy entries remain in the index. Absence from one capture is a hypothesis, not a delisting, and this pass records it as such.

**A capture that leaves out one map invents removals.** The first union built here read the fourteen numbered shards and `priority-servers` only, and the diff named `/remote-mcp-servers/clockwise` as removed. Adding `remote-mcp-servers.xml` (15 raw entries, one slug in fifteen locale forms) removed the phantom. Build both sides on all sixteen maps, every pass.

Exactly **2** of **38,564** paired `lastmod` rows sit at or after the **18:00Z** cutoff: `/servers/clickhouse/loom` at **18:05:50Z** and `/servers/dogrucanemek-alt/cedulon` at **18:24:55Z**. Both were already in the baseline, so both are restamps, and neither is catalogued.

## The feed, four in and four out

The mcp.so feed answered **200** at **159,209 bytes** with **37** anchors over **37** distinct `/servers/` slugs and **30** paired stamps. Against the stored 17:00Z document, four slugs arrived and four left: in are `firmable-f55e90` (**02:26Z**), `islam-museum-knowledge-graph` (**00:50Z**), `paara-connector-audit` (**22:18Z**) and `vape-laws-tax-tools` (**20:55Z**); out are `medcp-aabd02`, `memodue-agent-tools`, `orvain-ui` and `website-screenshot-world`.

## Twenty-nine filings

The queue window **#9038-#9067** carried **29** issues in eleven hours, with **#9054** absent from the issue list and therefore not a filing to triage.

| Filing | Product | Disposition |
|---|---|---|
| [#9067](https://github.com/chatmcp/mcpso/issues/9067) | mcpguard-kit | held - MCP security checks for CI, the developer-tooling shelf |
| [#9061](https://github.com/chatmcp/mcpso/issues/9061) | Bulko cold email | held - cold-email shelf, Coldrig and Emailchaser |
| [#9059](https://github.com/chatmcp/mcpso/issues/9059) | Mentioned in Podcasts | held - book and podcast research, no business data |
| [#9056](https://github.com/chatmcp/mcpso/issues/9056) | gh-launch-checklist | held - repo-audit fleet, with #9046 and #9053 |
| [#9055](https://github.com/chatmcp/mcpso/issues/9055) | circuit | held - tool index behind an API key at `initialize` |
| [#9053](https://github.com/chatmcp/mcpso/issues/9053) | gh-star-audit | held - same repo-audit fleet |
| [#9052](https://github.com/chatmcp/mcpso/issues/9052) | VeriBulk | held - email verification, saturated |
| [#9050](https://github.com/chatmcp/mcpso/issues/9050) | ServerRoam | held - game-server discovery |
| [#9049](https://github.com/chatmcp/mcpso/issues/9049) | Pariflow | held - prediction markets, Kalshi and Polymarket Scan |
| [#9048](https://github.com/chatmcp/mcpso/issues/9048) | AlpineDataWorks | held - data-catalog shelf, held on December 5 |
| [#9046](https://github.com/chatmcp/mcpso/issues/9046) | gh-trending-calc | held - same repo-audit fleet |
| [#9045](https://github.com/chatmcp/mcpso/issues/9045) | Plain Week | held - personal planner |
| [#9043](https://github.com/chatmcp/mcpso/issues/9043) | certXiv | held - open-access journal, no business surface |
| [#9042](https://github.com/chatmcp/mcpso/issues/9042) | Mihenk | **shipped** - measured crypto KOL data, keyless |
| [#9041](https://github.com/chatmcp/mcpso/issues/9041) | Counterparty MCP | held - OFAC and EDGAR shelves already carried |
| [#9040](https://github.com/chatmcp/mcpso/issues/9040) | Inbox | held - agent messaging shelf |
| [#9039](https://github.com/chatmcp/mcpso/issues/9039) | GridShare | held - GPU cloud pricing, Corehu GPU Cloud |
| [#9038](https://github.com/chatmcp/mcpso/issues/9038) | HTF Video Frame Evidence | held - Apify actor distribution |
| [#9044](https://github.com/chatmcp/mcpso/issues/9044) | tenderkit | **shipped** - Polish procurement awards, keyless |
| [#9047](https://github.com/chatmcp/mcpso/issues/9047) | Jammin | held - consumer video chat |
| [#9051](https://github.com/chatmcp/mcpso/issues/9051) | EveryGen AI | held - media-generation aggregator class |
| [#9057](https://github.com/chatmcp/mcpso/issues/9057) | promptwright | held - same aggregator class |
| [#9058](https://github.com/chatmcp/mcpso/issues/9058) | KoalaFix | held - shared agent memory |
| [#9060](https://github.com/chatmcp/mcpso/issues/9060) | TabBraid | held - browser control |
| [#9062](https://github.com/chatmcp/mcpso/issues/9062) | AI Nav Hub | held - AI-tools directory |
| [#9063](https://github.com/chatmcp/mcpso/issues/9063) | Versabot | held - no measurable capability published |
| [#9064](https://github.com/chatmcp/mcpso/issues/9064) | Wuai | held - app support answers only |
| [#9065](https://github.com/chatmcp/mcpso/issues/9065) | Hongyan | held - Chinese social content operations |
| [#9066](https://github.com/chatmcp/mcpso/issues/9066) | UniDocVerse | held - document RAG shelf |

## Four ships

Two came from the feed and two from the queue. Three are keyless and were driven; the fourth is OAuth-gated and ships on its protected-resource document and published pricing.

- [Vape Laws and Tax Tools - US Excise Tax for Agents](/hermes/mcp/servers/external/vape-laws-tax-tools/) - **the first excise-tax surface here: nine keyless tools that price state, county and city vape tax on an actual order, list the licences a store needs, name each return and its next due date, state shipping rules by product type and return dated law changes with primary sources.** Measured: `initialize` **200** as `vss-vape-tools` **1.5.0**, `tools/list` **200** with **9** tools, `vape_tax` for two 60 mL bottles at $24.99 shipped to Chicago returning **$180.00** built from **$9.00** Illinois at 45% of estimated wholesale plus **$24.00** Cook County at $0.20 per mL plus **$147.00** Chicago at $1.50 per item and $1.20 per mL, the same call without a price returning a named `missing` field instead of a guess, `state_licenses` on PA returning an OTP retail licence at **$25** per location, a wholesaler licence at **$1,500**, an ENDS directory rule enforced since **2026-10-19** with **$500** per-product fines, `filing_deadlines` returning the 40% OTP tax monthly with the next return **2026-12-20** and the PACT report **2026-12-10**, and `find_coils` on a GeekVape Aegis Legend 3 returning three coil families with resistance and wattage. Limits recorded: not tax or legal advice, wholesale estimated at 40% of retail unless supplied, one product category, checkout collection not live, and shop links carrying a `utm_source=vss-product-finder` parameter.
- [tenderkit - Polish Procurement Awards With Prices](/hermes/mcp/servers/external/tenderkit/) - **the settled half of procurement intelligence: four keyless tools over 92,790 BZP and 38,414 TED notices that return a formal per-lot award with the contractor's tax number, the winning price and the number of offers.** Measured: `initialize` **200** as `tenderkit` **0.1.0**, `tools/list` **200** with **4** tools and two resources, `tenderkit://coverage` reporting both sources `PENDING` with the last four refreshes and their finish times (the newest **03:56Z**), `search_notices` on CPV **72\*** returning TED **846919-2026** for Kraków tram SCADA with buyer **Zarząd Dróg Miasta Krakowa**, value **1,382,113.82 PLN** and an award to **ELESTER Sp. z o.o.** at **1,375,000 PLN** on one offer sourced `TED:SettledContract`, `procedure_results` agreeing with it, and `search_results` on **serwer** returning **1,878** awards with the offer counts that make a three-lot procedure readable (6, 4 and 1 offer). Limits recorded: award search took **55.2 seconds** and one attempt exceeded a 60-second timeout, documents are not served, Polish titles and regions, coverage `PENDING`, and source text is untrusted data.
- [Mihenk - Measured Crypto KOL Data for Agents](/hermes/mcp/servers/external/mihenk/) - **influencer measurement rather than a leaderboard: a score, the reach a post actually gets against its follower count, the organic share of attention on a token, and the volume and price that followed a KOL's posts.** Measured keylessly: `initialize` **200** as `mihenk` **1.0.1**, `tools/list` **200** with **5** tools, `kol_lookup` on `cobie` returning a score of **9.6**, real reach **531,431** against **1,194,541** followers, audience quality **0.208** and a `measured_on` of **2026-08-25** with an empty call record stated as `measured: 0`, `organic_interest` on PEPE over 7 days returning **55** KOLs, **103** posts, **159,273** views, **100%** organic and **0** coordinated posts, and `ecosystem_report` on Solana over 7 days returning **254** KOLs, **507** posts, **96** tokens and **25%** of posts followed by more volume. Limits recorded: **3 tool calls a day per IP address** with the fourth refused as `Free limit reached`, full records sold per call over x402 at **0.01 USDC**, measurement dates vary per account, and two tools were left undriven when the allowance closed.
- [Firmable - Australian Sales Intelligence for Agents](/hermes/mcp/servers/external/firmable-mcp/) - **21 million companies and 141 million people across 13 markets behind an OAuth MCP server, with tools that return a company's tech stack with evidence, answer a yes-or-no question as yes, no or unknown, and score how far a company has adopted AI.** Measured: `initialize` on both `/mcp` and `/developer/mcp` answered **401** at **73 bytes** with `WWW-Authenticate: Bearer` naming `https://agents.firmable.com/.well-known/oauth-protected-resource/mcp` and five scopes, the protected-resource document answering **200** at the `/mcp` suffix and **404** at the bare route, the documentation index listing four setup paths and the five tool names, and the credit table published (1,000 free credits stated as worth **US$250**, 40 monthly, 1 per new profile, search free, decisions 1 per 25 answers, AI adoption 1 per 5 companies found). Limits recorded: nothing keyless so no tool was driven, the MCP URL and Client ID are per-account values, coverage is stated as Australia and New Zealand first, and the Microsoft 365 Copilot path needs values emailed by the vendor.

## Also identified this pass

Paara Connector Audit (feed) is held as a developer security kit rather than a business-data surface: an open-source local server scoring 13 audited MCP connectors on seven risk factors with two tools (`lookup_connector`, `list_connectors`), a critical band defined as F7 plus any of F1, F3 or F4, and two published identifiers, SSRN `10.2139/ssrn.6784078` and Zenodo `10.5281/zenodo.24325766`. Counterparty MCP (#9041) is a five-source due-diligence brief (OFAC SDN screen, SEC EDGAR filings with 8-K red flags, XBRL financials, GLEIF LEI) and is held because the sanctions and filing shelves are already carried by [GOFACT](/hermes/mcp/servers/external/gofact-mcp/), [Sanctions Screening](/hermes/mcp/servers/external/sanctions-screening-mcp/) and [Edgrapi](/hermes/mcp/servers/external/edgrapi-mcp/); only its `resolve_company` tool is free, with the rest behind x402. Islam Museum Knowledge Graph (feed) is a cultural collection of 95,118 nodes and 131,759 relationships in six tools, outside the business scope of this catalog.

## Listings re-measured

mcpservers.org: all sixteen server-bearing maps **200**, with `corpusiq-io` and `corpusiq/corpusiq-docs` both present in the union this pass built, and detail routes **403** by edge policy. mcp.so: `/servers/corpusiq-docs` answered **200** at **857,241 bytes**, the product slug `/servers/corpusiq` answered **404** with filing **#3537** open since 2026-08-12, so nothing was refiled. The official registry holds `io.corpusiq/multi-source-mcp` at versions **1.0.0 through 1.0.3** on the `mcp2.corpusiq.io/mcp` remote. The Smithery search API answered **500** at a **40-byte** body, so that surface is recorded as unmeasured rather than lost. Glama was not re-measured in this pass.
