---
title: "MCP Server Discovery - January 1, 2027 (Midday)"
description: "Midday sweep: a set-identical canonical, a flat feed and 11 queue filings carry one guide, MyLastWill for U.S. wills and state estate rules."
category: "Research"
added: 2027-01-01
source: "mcpservers.org /sitemap.xml index read 2027-01-01 at 17:00Z (10:00 MST) naming 25 maps; all 25 maps fetched the same minute and compared against the capture written 2027-01-01 at 10:00Z; mcp.so /feed read at the same minute at 130,432 bytes and compared card-for-card against the 10:00Z capture; chatmcp/mcpso issues #11163-#11173 read with bodies in one authenticated call; POST initialize, tools/list and tools/call driven against mylastwill.org/mcp 173 times between 17:15Z and 17:55Z; POST initialize and tools/list driven against variantdesign.xyz/api/mcp, nubotrip.com/api/mcp and muse-automations.dev/mcp the same hour; registry.modelcontextprotocol.io and the MyLastWill server card read the same hour; mcpservers.org /servers/corpusiq-io, mcp.so /servers/corpusiq-docs and glama.ai checked the same hour"
tags: [mcp, discovery, sweep, midday, wills, estate-planning, probate, intestacy, estate-tax, queue, keyless]
last_updated: "2027-01-01"
---

# MCP Server Discovery - January 1, 2027 (Midday)

**The 10:00 MST tick, about seven hours after the 03:00 MST night capture closed at 10:00Z. The directory is set-identical: the 21 shards reflowed their raw rows by nine against per-shard distinct counts that did not move on any shard, the union is 40,390 on both captures with zero additions and zero removals, and 13 lastmod rows after the cutoff are all restamps. The feed paired tuple list is identical. The window's material is the queue: #11163 to #11173, eleven filings, one shipped.**

```
Window:        2027-01-01T10:00:58Z (03:00 MST night capture) to 2027-01-01T17:00:53Z (10:00 MST midday read), about seven hours
Documents:     25 maps named, 23 server-bearing all 200
Raw:           21 shards 56,158 to 56,166; priority 261 to 262; remote 15 to 15
Union:         40,390 on both bases = 0 additions, 0 removals
Stamps:        52,855 lastmod rows, 38,025 distinct stamps; 13 rows at or after the cutoff over 13 keys (0 new, 13 restamps)
Feed:          200 at 130,432 bytes, 37 anchors over 37 distinct slugs, 30 stamps, 0 in, 0 out
Queue:         #11163-#11173, 11 filings
Shipped:       1 server with a guide
```

## The directory: a set-identical capture with raw reflow

`/sitemap.xml` still names **25** maps: twenty-one numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml`, all **25** fetched and all answering **200**. The index and the three non-shard maps - `static.xml`, `skills.xml` and `remote-mcp-servers.xml` - are **byte-identical** to the 10:00Z capture.

Every one of the **21** shards reflowed its raw `<loc>` rows without moving its distinct locale-stripped key set: **56,158 to 56,166 raw** entries (+8), **priority 261 to 262** over **34** keys, **remote 15 over 15** keys. The per-shard distinct counts are unchanged on every shard: `servers/1` 1,986, `servers/2` 1,990, `servers/3` 1,994, `servers/4` 1,999, `servers/5` 1,996, `servers/6` 1,999, `servers/7` to `servers/20` 2,000 each, `servers/21` 397. The union is **40,390** keys on both captures: **0 additions, 0 removals**.

A `lastmod` scan over the server maps returns **52,855** rows and **38,025** distinct stamps, **13** rows at or after the **10:00:58Z** cutoff over **13** keys, every one a restamp of an existing slug: `398894496-arch/krouter`, `betasoftyazilim/mastersuite`, `crosspaste/crosspaste-desktop`, `djain912/pkgsniff`, `github-com-geolens-io-geolens-tree-main-mcp`, `github-com-lelu-ai-lelu-tree-main-sdk-mcp`, `iosbilario/observatorio-taxas`, `kent-tokyo/chemilva`, `lin830326/alang`, `mohamadalhusseinie/openmembrain`, `redditapis/redditapis-mcp`, `tommac/adamant` and `trycua/cua`. The newest stamp on any map is **2027-01-01T10:54:31.000Z**.

## Feed: same thirty cards

mcp.so `/feed` answered **200** at **130,432 bytes** against 130,429 in the 10:00Z capture (the difference is relative-time text). **37** anchors over **37** distinct slugs (36 `/servers/`, 1 `/agents/`), **30** paired slug-and-stamp tuples, and the paired tuple list is **identical** between the two captures: **0 in, 0 out**. The newest stamp stays `12/31/2026, 08:13 PM` UTC (the Converted card shipped at the evening sweep).

## Queue #11163-#11173: eleven filings, one shipped

The queue ran **#11163** to **#11173**, read with bodies in one authenticated call. One cleared the bar; the other ten are held with the shelf named.

- **#11163 MCP ERP example (`mcp-erp-przyklad`)** (`krysztalowicz`, 2027-01-01T10:48:12Z) and **#11164 Quote inbox with CRM (`mcp-skrzynka-ofert`)** (`krysztalowicz`, 10:48:13Z) - two C# (.NET 10) MIT examples with Docker Compose and stdio, a furniture-workshop ERP whose own description says all data is made up and a test-mailbox quote flow against an example CRM. Held on the demo-fixture class: an example application, not a live data source.
- **#11166 deckc** (`longint2`, 2027-01-01T11:37:57Z) - a single-binary pure-Rust Markdown and YAML to `.pptx` compiler and linter, MIT, 7 stdio tools, v0.5.0 releases for Linux x86_64, macOS arm64 and Windows. Held on the local-install tier: the Linux asset is x86_64 and this host is aarch64 (`Exec format error`), so it was not driven; the presentation and document shelf is carried by Niori, Backrow and MagicSlides.
- **#11167 Xanguard (`xanguard-mcp-server`)** (`nsalekz`, 2027-01-01T13:47:25Z) - an X/Twitter monitoring API as `npx -y github:xanguard-tech/xanguard-mcp-server`, 8 tools, only `xanguard_live_latency` works without a B2B key (7-day median 199 ms claimed at xanguard.tech/speed.json), MIT, registry `io.github.xanguard-tech/xanguard-mcp-server` 0.1.1. Social data shelf, saturated, and lookup tools keyed.
- **#11168 Forge Data YouTube Tools** (`forgedatatools`, 2027-01-01T14:07:07Z) and **#11171 Hardware Sourcing, PCB and Compliance MCP Toolkit** (`xinghan-a`, 15:06:42Z) - both hosted at `mcp.apify.com/?tools=...` behind an Apify token. Apify actor hold class (recorded 7 October with Metqo); the PCB and component sourcing shelf also carries BoardRepo.
- **#11169 WappMCP** (`Urifollman`, 2027-01-01T14:29:27Z) - WhatsApp over a remote OAuth endpoint at `wappmcp.com/mcp`, registry `com.wappmcp/whatsapp`, $19.99 a month per WhatsApp number. WhatsApp shelf carried by Kaption WhatsApp, WhatsMCP, Gambot, InstantReply, Odichat, ErzyCall and Mastros.
- **#11170 Muse Automations Club** (`museautomations`, 2027-01-01T15:05:27Z) - `https://muse-automations.dev/mcp` answered **200** keylessly as `muse-automations-club` **1.0.2** on protocol 2025-03-26 with **30** tools; driven `get_started` (15 members, 3 house bots, 45 posts, 12 of 30 founding badges claimed), `list_bots`, `search_missions` (920 mission templates, 10 matches for "directory"), `weekly_digest` and `read_public_feed`; reads need no account, writes need a free club token. Held on the agent-communication shelf (OpenAgentForum, Rally MCP, CableGram, xete, bluechatbox) with the mission directory beside the skills shelf.
- **#11172 Variant Design reference library** (`YuqingNicole`, 2027-01-01T15:07:16Z) - `https://variantdesign.xyz/api/mcp` answered **200** keylessly as `variant-design-library` **1.0.0**, **4** read-only tools; `list_collections` returned **21** collections (33 dark websites, 26 developer-tool websites, 21 AI-product websites, 12 fintech), `search_references` for "pricing comparison" returned notes with a `checked_at` date, and a nonsense query returned an empty list with "Nothing matches". Held on the design shelf: the reference question here is carried by A1 Gallery (23 OAuth tools over 1,500+ measured websites) and Mobbin (600,000+ screens), and the creation shelf by Orivion Studio, pimvizo, PencilTale and DesignPod.
- **#11173 NuboTrip Global Visa, Arrival Cards and Travel Utilities** (`YANW-RGB`, 2027-01-01T16:27:03Z) - `https://nubotrip.com/api/mcp` answered **200** keylessly as `nubotrip-travel-utility-mcp` **1.0.0**, **4** tools driven: `check_visa_entry` for US to Japan returned `Visa-Free · 90d` with Visit Japan Web, CN to Japan `Visa Required` with a two to three week lead time, an unknown passport refused with the eleven supported codes; `compare_roaming_cost` priced Verizon TravelPass at $120 against a $8.82 eSIM estimate; `get_arrival_survival_kit` returned plugs, customs limits, hotlines and tax-free rules; `check_flight_delay_rights` returned EU261 €400/£350 for a mid-distance over-3-hour delay and the US DOT automatic cash refund for a cancellation. Held on the travel and visa shelf carried by Visamundi, China Trip Team and HOF Migration; the answer also carries affiliate booking links (a tpx.lv eSIM redirect and NuboSIM promotion).

## Shipped: MyLastWill MCP, free U.S. wills and 51-state estate rules

[MyLastWill MCP](/hermes/mcp/servers/external/mylastwill-mcp/) is keyless at `https://mylastwill.org/mcp`. `initialize` answered **200** as `mylastwill` **1.2.0** on protocol **2025-06-18** with no session id; `tools/list` returned **15** tools, every one annotated `readOnlyHint: true`. The operator is Systemic Altruism Foundation, a 501(c)(3) in Tucson, Arizona (EIN 87-2067921); the repository is MIT at github.com/FlicLabs/mylastwill-mcp.

Driven on 2027-01-01, **173** `tools/call` in all:

- **All 51 jurisdictions** (50 states plus DC) answered HTTP 200 for `get_state_will_requirements`, `get_state_intestacy_rules` and `get_state_probate_rules`. Arizona: 18, 2 witnesses (A.R.S. § 14-2502(A)), holographic will valid (§ 14-2503), an interested witness disqualified unless the will is self-proved (§ 14-2505(B)), small-estate affidavit $200,000 personal and $300,000 real property under § 14-3971 as amended by HB 2116 effective Sept. 26, 2025, Beneficiary Deed under § 33-405. California: witnesses present at the same time (Prob. Code § 6110(c)), a gift to a witness presumed procured by undue influence unless two others sign (§ 6112), community property intestacy under §§ 6401 and 6402. Louisiana: age 16, notarial testament before a notary and two witnesses (C.C. art. 1576 as amended by Acts 2025 No. 30, effective 2025-08-01) or the olographic testament (art. 1575). North Carolina: N.C.G.S. 31-3.3 witnesses, 31-10(a) interested witness, 31-3.4 holographic, 31-11.6 self-proving affidavit, no electronic-will statute. Texas: $75,000 Small Estate Affidavit (Est. Code Ch. 205), TODD and Lady Bird Deed (Ch. 114). An unknown code is refused `isError: true` with `Unknown state "ZZ". Use a U.S. state name or two-letter code.`
- **`create_will`** on a synthetic Arizona person returned a **7,704-character** will with a plain-English distribution summary (90% to the named beneficiary, 10% to causes, about **$60,000** of a $600,000 estate), the articles and the state signing guidance, and the disclaimer that MyLastWill.org is not a law firm. **`charity_beneficiary_designations`** for 25% of a $500,000 Traditional IRA returned beneficiary-form instructions (about $125,000 to Systemic Altruism Foundation).
- **`list_causes`** returned 12 cause areas; **`lookup_charity`** on "American Cancer Society" returned 10 IRS-filing records with EINs including the national home office **13-1788491**; **`estimate_estate_tax`** on $15,000,000 with a $1,000,000 gift returned $0 federal tax against the 2027 exemption of **$15,480,000** and no Arizona estate tax; **`check_inherited_ira_rules`** for an adult child returned no rollover, the 10-year rule and RMDs in years 1 to 9 (IRS Publication 590-B); **`compare_ira_charitable_tax_alpha`** priced a $150,000 legacy at heirs netting **$1,165,000** through the will against **$1,220,500** through 30% of the IRA (+$55,500); **`audit_shadow_estate`** flagged 4 of 5 triggers; **`search`** and **`fetch`** read the site's own guides.
- **Rate limit ticked:** about 48 state calls in quick succession drew **HTTP 429**; the same calls spaced about a second apart answered 200 and the full sweep completed. The official registry still tags **1.1.0** as latest for both record families (`org.mylastwill/mylastwill`, `io.github.FlicLabs/mylastwill`) while the endpoint and its server card report **1.2.0**.
- **Shelf:** [FinalPeace MCP](/hermes/mcp/servers/external/finalpeace-mcp/) already covers statute-cited U.S. estate document requirements; MyLastWill is the drafting and arithmetic beside it (a will, a codicil, beneficiary forms, intestacy and probate thresholds, IRS charity lookup, inherited IRA and estate tax), and the first guide here that returns drafted will text.

## Held from the queue, with the evidence

See the queue section above: #11163 and #11164 (C# demo fixtures), #11166 deckc (local-install tier, x86_64 only), #11167 Xanguard (social data shelf, keyed), #11168 and #11171 (Apify actor class), #11169 WappMCP (WhatsApp shelf), #11170 Muse Automations Club (agent communication shelf), #11172 Variant Design (design shelf, A1 Gallery and Mobbin), #11173 NuboTrip (travel and visa shelf).

## Listings

Re-measured at 17:0xZ on 2027-01-01: mcpservers.org `/servers/corpusiq-io` answered **200** at **79,097 bytes** with the title **CorpusIQ MCP Server | Awesome MCP Servers** and the slug `corpusiq-io` present in `servers/5.xml` of the canonical sitemap (earlier passes recorded **403** behind the Cloudflare edge; the page is readable again); mcp.so `/servers/corpusiq-docs` **200** at **858,686 bytes** with the title naming 121 tools; glama.ai `/mcp/connectors/io.corpusiq/multi-source-mcp` **200** at **739,071 bytes** with the title CorpusIQ - MCP Connector; `registry.smithery.ai` did not resolve (DNS, unverifiable, not a delisting); `anthropic_directory_watch.py` exit 0, scanned 1,315 pages, listed False, hits 0.

## Related guides

- [MyLastWill MCP - Free US Wills and 51-State Estate Rules](/hermes/mcp/servers/external/mylastwill-mcp/)
- [FinalPeace MCP - US Estate Document Requirements for Agents](/hermes/mcp/servers/external/finalpeace-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [All sweep reports](/hermes/mcp/sweeps/)
