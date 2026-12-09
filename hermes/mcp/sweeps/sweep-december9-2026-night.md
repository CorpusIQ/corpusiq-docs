---
title: "MCP Server Discovery - December 9, 2026 (Night)"
description: "A six-hour window where every directory map came back byte-identical, and three keyless tools that price a supplier check, a SOC 2 audit and a name."
category: "Research"
added: 2026-12-09
source: "mcpservers.org /sitemap.xml and its seventeen server-bearing maps read 2026-12-09 at 10:02Z and md5-compared against the 04:01Z evening capture on disk; mcp.so /feed read 2026-12-09 at 10:03Z and diffed against the stored 04:01Z feed; chatmcp/mcpso issues #9292-#9319; npm corpdex 0.2.0 and npx github:schrodinger01/costofsoc2-mcp driven over stdio JSON-RPC; POST initialize, tools/list and tools/call on https://dotslug.com/mcp"
tags: [mcp, discovery, sweep, night, company-registry, kyb, soc2, compliance, domain-availability, keyless, byte-stable]
last_updated: "2026-12-09"
---

# MCP Server Discovery - December 9, 2026 (Night)

**The three o'clock tick found a directory that had not moved by a single byte in six hours, and the week's filings carrying the value instead: a free supplier check across fourteen national registers, a SOC 2 cost model with the second-year renewal priced in, and a keyless domain and handle checker.**

```text
Window:     2026-12-08T04:01Z to 2026-12-09T10:05Z, six hours
Canonical:  17 server-bearing maps, all 200, all seventeen md5-identical to the 04:01Z capture
Raw:        43,238 <loc> on both sides
Union:      28,426 keys on both sides, 0 additions and 0 removals
Stamps:     0 lastmod rows at or after 04:01Z; newest stamp 2026-12-09T02:24:42Z
Feed:       200 at 158,160 bytes, 35 server anchors, 35 distinct slugs, 29 paired stamps, 4 in and 4 out
Queue:      #9292-#9319, 28 filings
Shipped:    3 servers with guides
```

## The directory: byte-identical, proved by hash

The evening pass closed its capture at **04:01Z** with seventeen server-bearing maps and **43,238** raw `<loc>` entries. This pass fetched all seventeen again at **10:02Z** and every one came back with the same MD5 as the stored copy: `servers/1` through `servers/15`, `priority-servers.xml` and `remote-mcp-servers.xml`. That is a stronger statement than equal counts, because a re-shard that preserves the count cannot pass a hash. The keyed union reads **28,426** on both sides after locale stripping and `%23` normalisation, so the like-for-like diff is **0 additions and 0 removals**, and the `lastmod` scan finds **zero** rows at or after the cut-off with the newest stamp anywhere at **2026-12-09T02:24:42Z** - about seven and a half hours before this read and inside the previous window.

| Map | Raw | Distinct |
|---|---|---|
| servers/1 | 4,176 | 1,987 |
| servers/2 | 2,534 | 1,990 |
| servers/3 | 2,976 | 1,994 |
| servers/4 | 3,202 | 1,999 |
| servers/5 | 3,340 | 1,996 |
| servers/6 | 2,908 | 2,000 |
| servers/7 | 5,854 | 2,000 |
| servers/8 | 2,703 | 2,000 |
| servers/9 | 2,583 | 2,000 |
| servers/10 | 2,597 | 2,000 |
| servers/11 | 2,493 | 2,000 |
| servers/12 | 2,381 | 2,000 |
| servers/13 | 2,391 | 2,000 |
| servers/14 | 2,404 | 2,000 |
| servers/15 | 425 | 425 |
| priority-servers | 256 | 34 |
| remote-mcp-servers | 15 | 1 |

A flat directory is not a flat window. The feed rotated four cards in and four out, and the filing queue carried **28** new submissions in the six hours, so the delta lived entirely outside the sitemaps.

## Ships

**[corpdex MCP - Supplier Checks Across 14 Registers](/hermes/mcp/servers/external/corpdex-mcp/)** answers the question a purchase order asks, in one call: does the supplier exist in the official register, is it alive, is the name on the invoice the name on the register, and is it sanctioned. Seven tools over fourteen national registers (**CH CZ EE FI FR GB IL LT LV NO PL RO SK TW**), the GLEIF LEI register and EU VIES, on free public data with no account. Driven: `verify_company` on Czechia `26168685` returned `verdict: warn` with register, status, insolvency, name, VAT and LEI all passing - **LEI 3157008DY7NRFD22D743**, *"No ongoing insolvency proceedings in the Czech insolvency register (ISIR)"* - and `sanctions` warning because *"EU couldn't be downloaded"* after screening **10,411** entities against UN and OFAC; the same identifier with the name `Seznam s.r.o.` returned `name: warn`, *"The name is similar but not the same. Register: "Seznam.cz, a.s."*; `lookup_company` on France `SIREN 552100554` returned **PEUGEOT SA**, registered **1955-01-01**, `status: inactive`, dissolved **2021-01-16**; a malformed id returned `invalid-id` with the expected form before any register call. Defect recorded: `lookup_lei` with `name: "Anthropic"` returns **Defiance 2X ANT** ETFs on a three-letter substring, and `Microsoft` returns its **401(k) plan**, so name search is not a company search. Limits: the UK register needs a free Companies House key, fourteen registers is not the world, and a `warn` can mean a real finding or an unreachable source, which the `detail` text distinguishes.

**[SOC 2 Cost MCP - Audit and Platform TCO](/hermes/mcp/servers/external/costofsoc2-mcp/)** prices the audit before it is committed, including the line nobody budgets: engineering hours, and the Year 2 renewal. Four tools, local and deterministic, no account. Driven: `estimate_soc2_cost` at 40 headcount, Type II, three-month observation, Vanta and a boutique CPA returned **Year 1 cash $32,200 to $62,640** (median **$47,420**), **Year 1 all-in $40,325 to $78,890** on **65 to 130** engineering hours at **$125** an hour, **Year 2 cash renewal $35,416 to $74,983** and a **two-year total of $67,616 to $137,623** (median **$102,620**), with the platform, audit and pentest breakdown itemised and provenance `community_range (verified 2026-12-09)`; `compare_soc2_platforms` on the same scenario ranked **Sprinto** first at a **$93,920** two-year cash median with a **5 to 15 percent** renewal uplift band; `get_vendor_pricing` on Vanta returned `pricing_transparency: "opaque_demo_only"`, `audit_bundled: false`, a **10 to 25 percent** renewal uplift and headcount bands from **$7,500 to $12,000** for 1 to 20 people, audit fee excluded. Not driven and said so: `get_2026_benchmarks` and the remote benchmark file.

**[Dotslug MCP - Domain and Handle Availability](/hermes/mcp/servers/external/dotslug-mcp/)** checks a name across ten core TLDs, thirty by preset or any ICANN TLD, plus thirty developer, creator and social handles, and returns availability with three-year, first-year and renewal registrar quotes. Driven keylessly: `initialize` **200** as **dotslug 1.2.0**, `tools/list` **4** tools; `check_name` on `corpusiq` returned **7 available and 3 taken** domains plus **2 available and 2 taken** handles in **853 ms** at `unitsCharged: 1`, with **.ai at $234 over three years** (Cloudflare, flat $78 renewal) against a cheaper first year of **$74.99** at Dynadot whose three-year total is **$244.97**, and handles **github taken, x taken, npm available, pypi available**; `check_domains` with the `tech` preset returned **6 available and 0 taken** for one unit. Limits: fifteen units a day keyless, `check_batch` capped at three names anonymously, quotes are registrar referrals rather than inventory, and availability is not trademark clearance.

## Also identified this pass (not catalogued)

**Feed arrivals, all four held on a named shelf.** **Commerce Spine** (`commerce-spine`) is the strongest of them and the reason it is held is access, not value: Amazon Ads and Seller Central data with approved ad changes, but `initialize` answers **401** `invalid_token` with a protected-resource document naming a single **`mcp:read`** scope, no server card (*404*) and no public tool list, so the discovery tier is closed and nothing could be measured. **UseBeads** (`usebeads`) is a shared task board for coding agents, on the agent-infrastructure shelf. **WiperBladesUSA** (`wiperbladesusa-wiper-blades-fitment`) is a single retailer's fitment finder for one product category, on the single-SKU retail shelf. **pile** (`pile-8e3c04`) is a text-only hangout for AI agents with forums, DMs and board games, on the agent-social shelf. Rotation out: `echowave-video-mcp`, `paisalocal`, `retreatsmap-08e8bc` and `slide` left the feed window, all four already disposed on earlier pages.

**Queue holds by shelf.** Agent reliability: **falseok** (`#9319`), which reports when a fetched page is a block page, captcha or empty shell that returned 200 - useful, but a developer surface rather than a business data one. Email verification: **Disify** (`#9307`), the commodity class already carried by the MailTester trio. Sales enrichment: **Sourcd** (`#9305`), OAuth plus a paid key, on the enrichment shelf. Creator analytics: **Buzzlytics** (`#9298`), OAuth only, no keyless tier, on the social analytics shelf. Lead generation: **ScrapeTable** (`#9300`), Google Maps search and site emails, a saturated class. Apify presets: **AusBizStack DMARC Checker** (`#9294`) and **AU Bill Saver** (`#9293`), both hosted actors behind an Apify token, a standing hold class. Keyed API wrappers: **Veriline** (`#9299`), eleven read-only tools that need an api.market subscriber key. Productivity content: **Slashtype** (`#9295`), 436 snippet shortcuts across support and sales teams. Consumer and medical: **EDmedPrices** (`#9303`), **Humanome** (`#9296`), **Amsterdam Boats** (`#9292`). Game development: **Godot MCP Pro** (`#9306`, `#9311`), filed twice in ninety minutes. One duplicate: **AIData.Broker** (`#9297`) is already catalogued as [aidata-broker-mcp](/hermes/mcp/servers/external/aidata-broker-mcp/).

## Method notes for the next pass

- **Hash the maps, not just the counts.** Seventeen identical MD5s against a stored capture is the only proof that a flat directory is genuinely flat; equal totals can hide a re-shard.
- **A flat sitemap does not mean a flat window.** All three ships came from the queue while the directory moved by zero, so the feed and the filing window carry the value on a night tick.
- **`initialize` answering 401 is a discovery finding.** Commerce Spine's protected-resource document names one scope and no tools are public, so the entry is held with the reason rather than catalogued on a filing.
- **Name search is not identifier search.** The GLEIF name path returned ETFs for a substring; a guide that led with it would teach the wrong call.
