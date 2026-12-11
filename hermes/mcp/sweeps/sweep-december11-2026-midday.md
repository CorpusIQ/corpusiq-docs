---
title: "MCP Server Discovery - December 11, 2026 (Midday)"
description: "A directory flat to the key set for seven hours, five feed cards out, and three keyless servers: a CNC part priced, Brazil 2027 tax, a SEPA file checked."
category: "Research"
added: 2026-12-11
source: "mcpservers.org /sitemap.xml and its fifteen server-bearing shards plus priority-servers.xml and remote-mcp-servers.xml read 2026-12-11 at 17:00Z and diffed against the 28,776-key canonical written at 10:04Z; mcp.so /feed read at 17:00Z at 156,555 bytes and diffed against the 10:04Z capture; chatmcp/mcpso issues #9527-#9555 listed at 17:01Z with all twenty-nine bodies read; POST initialize, tools/list and twenty-one tools/call requests against https://calculaimpostos.com.br/mcp, https://get.kineticad.ai/mcp, https://checksepa.com/mcp, https://checkxrechnung.com/mcp, https://safetocall.xyz/mcp, https://quiteafew.com/api/mcp and https://edmedprices.com/api/mcp"
tags: [mcp, discovery, sweep, midday, geo, finance, manufacturing, tax, sepa, invoicing, keyless]
last_updated: "2026-12-11"
---

# MCP Server Discovery - December 11, 2026 (Midday)

**The directory did not move, and the value came from three servers that each answer a priced business question without an account: what a machined part costs, what Brazil's new consumption tax charges in 2027, and which line of a SEPA payment file the bank would reject.**

```text
Window:     2026-12-11T10:04Z to 2026-12-11T17:00Z, about seven hours
Documents:  17 server-bearing, all 200 (15 numbered shards, priority, remote)
Raw:        43,320 <loc> against 43,320, no drift
Union:      28,776 locale- and fragment-normalised keys on both bases
            0 additions, 0 removals
Stamps:     0 lastmod rows at or after the cutoff, newest 2026-12-11T04:32:48Z
Feed:       200 at 156,555 bytes, 37 anchors over 37 distinct slugs, 5 in and 5 out
Queue:      #9527-#9555, 29 filings, all bodies read
Shipped:    3 servers with guides
```

## The directory: flat to the key, and the raw count did not drift either

All fifteen numbered shards plus `priority-servers.xml` and `remote-mcp-servers.xml` answered **200**. The shards hold **43,055** raw rows, priority holds **250** and remote holds **15**, for **43,320** - the same total as the **10:04Z** capture. `skills.xml` was fetched and excluded because its **13,124** entries are skills, not server pages, and `static.xml`'s **814** rows are not server pages either.

The key set is the binding number: **28,776** locale-stripped, fragment-normalised keys on both bases, a set diff of **0 additions and 0 removals**. A raw count that holds to the row and a key set that holds to the page needs no narrative. Only two maps moved internally: `servers/7.xml` at **5,874** raw rows is still the largest shard by duplicate forms, and the per-map distinct counts read identically to the night capture.

The `lastmod` scan agrees. **0** rows are stamped at or after **10:04Z** across the server maps; the newest stamp anywhere is **2026-12-11T04:32:48Z**, which the night pass had already read. This is the seventh consecutive pass with no new product from the directory.

## The feed: five in, five out, all held

`/feed` answered **200** at **156,555 bytes** with **37** anchors over **37** distinct slugs and **30** timestamps. Five cards arrived inside the window and five left:

| Card | Card stamp (UTC) | Fate |
|---|---|---|
| `/servers/probe-x2` | 16:12 | held, crypto and x402 tooling |
| `/servers/rankrush-remote` | 14:33 | held, the SEO and AI-visibility shelf |
| `/servers/ghost-writer-4522a1` | 12:09 | held, AI writing |
| `/servers/esignly` | 11:01 | held, the e-signature shelf |
| `/servers/pluck-23-mcp-tools-31-x402-ai-tts-extract-tiktok-shop-apis` | 10:51 | held, the multi-API aggregator shelf, priced in x402 |

Five left the rotation: `commerce-spine`, `lazybooks`, `pile-8e3c04`, `usebeads` and `wiperbladesusa-wiper-blades-fitment`, none of them catalogued here.

## The queue: 29 filings, and the ships came from here

Issues **#9527** through **#9555** were filed inside the window, against **#9526** as the last number the night pass read. All **29** bodies were read in one authenticated pass. Three became ships; one was a class-covered hold; the rest are listed with their shelf.

## Ships

**[Calcula Impostos MCP - Brazil's 2027 Tax Reform Priced](/hermes/mcp/servers/external/calculaimpostos-mcp/)** puts the Receita Federal calculator's own base behind **13** keyless tools in Portuguese: cClassTrib, CST, NCM, NBS, service-item correlation, and a regime comparison. Measured: `aliquota_cbs_2027` returned `referencia_vigente: 10.5` fixed by **Resolução nº 61/2026**, from **PRS 76/2026**, approved **2026-12-09**, signed **2026-12-10**, published **DOU 11/12/2026**, with the TCU's **11.3** calculation beside it and the charged split separated (**10.4** CBS plus **0.1** IBS test); **200003** is the cesta básica zero rate under **Art. 125** with **91** accepted NCMs; `calcular_ibs_cbs_item` on **10,000.00** at **200003** returned `total_ibs_cbs: 0` at eight decimal places; **84713012** is full taxation at CST **000**; and `simples_por_dentro_ou_por_fora` at Anexo III, **R$ 50,000** a month, **60 percent** B2B, returned por-dentro **R$ 5,280.00** against por-fora **R$ 3,986.66** plus **R$ 4,753.57** of IBS/CBS, with the break-even at **97.81 percent**. One honest empty recorded: the literal search for `cesta básica` returns **0**.

**[KinetiCAD MCP - A Machined Part Priced in One Call](/hermes/mcp/servers/external/kineticad-mcp/)** builds a part from CadQuery, measures it and prices US CNC machining in **4** keyless tools. Measured: a **80 x 60 x 8 mm** plate with four **6.6 mm** holes and a **30 mm** bore built to `part_id` **0ce937b01747e4d2bb2e57f5**, **31.65 cm³** of volume, **11** faces, `warnings: []`; **aluminum-6061** at quantity **1** priced **USD 46.22** as setup **36** plus machining **9.43** plus material **0.79** on **18** setup minutes, **4.7** cycle minutes at a **$120** rate, **10** business days; quantity **10** fell to **$13.82** a unit and **$138.23** total, which is 36 + 10 x (9.43 + 0.79) = **138.20** against the reported **138.23**; stainless **304** at **$64.96** with the cycle at **13.4** minutes. `view_part` and `request_order` were listed and not called.

**[SEPA Validator MCP - Catch the File Before the Bank](/hermes/mcp/servers/external/sepa-validator-mcp/)** validates credit transfers and bank statements against the ISO 20022 schemas in **3** keyless tools, free at **30** calls an hour and **200** a day per IP. Measured: a hand-written `pain.001.001.03` of **EUR 1,250.00** returned `valid: true` with no errors and no warnings; the same file with one IBAN digit and the control sum changed returned **EPC-CTRLSUM** (*999.00 against 1,250.00*, line **5**) and **EPC-IBAN** (checksum, line **18**), each with its XPath; a `camt.053.001.02` validated clean; and `camt_convert` returned the balances **10,000.00** and **11,250.00** with the entry's counterparty, remittance information and end-to-end id.

## Held, with the shelf named

- **XRechnung Validator** (`#9529`, `checkxrechnung.com`): **3** keyless tools, **50** checks a day, measured at **6** errors on an invoice missing the seller legal name, both PEPPOL endpoint ids and **BR-DE-15** Buyer reference, over KoSIT **1.6.3** and XRechnung **3.0.2**. Held as class-covered twice over: [XRechnung Pro](/hermes/mcp/servers/external/xrechnung-pro-mcp/) already builds and validates the same files keylessly, and [FacturNorm](/hermes/mcp/servers/external/facturnorm-en16931-mcp/) covers the EN 16931 rule surface. A guide would repeat a job the tree already carries.
- **EDmed Prices** (`#9533`, US medication cash prices): the most interesting unmeasured candidate in the window and the one that would not answer. `initialize` returned **429** with `{"code": "challenge"}` on **two** separate probes, so a challenge edge stands between the probe and the pricing; recorded as a client requirement, not a gate, and due a browser-path test.
- **SafeToCall** (`#9554`, `safetocall.xyz`): one keyless tool, contract risk verdicts on six EVM chains, with its own honest caveat that `no_flags_found` is not a safety guarantee. Held on the crypto shelf beside the x402 and contract-checking precedents.
- **Quite a Few** (`#9540`): **401** at `initialize` with a bare `unauthorized` body and no discovery pointer, which is the weakest refusal class in this catalog.
- **Castor CRM**, **Fluxia CRM**, **Louez**, **Keryx Marketing**, **Aumi**, **Paper**, **TripMemo**, **siliXon**, **Soho Houses Map**, **SMVguide**, **Horus**, **AutoAgency**: hosted surfaces whose bodies name OAuth or an account, on the CRM, rental, marketing and property shelves already carried.
- **Global Quran** and **MuslimSalat** (`#9553`, `#9552`): prayer times and scripture lookups, out of the business-data scope this catalog holds.
- **AgentShield and QuantMCP** (`#9551`), **China Social MCP** (`#9531`), **Ciny** (`#9546`), **BridgeBell** (`#9528`), **ToolRecipe** (`#9527`), **AIDriveLab AI News** (`#9534`), **Vibe App Scanner** (`#9550`), **ARC Report Card** (`#9548`): agent security, social-data scraping, quarantine-protocol, recipe, news and report-card surfaces on their recorded verticals, none driven.

## Listings, re-measured in this pass

| Surface | Probe | Result |
|---|---|---|
| mcpservers.org | both slugs in the fresh canonical | `/servers/corpusiq-io` and `/servers/corpusiq/corpusiq-docs` present in `sitemaps/servers/5.xml`; the detail route answers **403** at **5,159 bytes**, the standing Cloudflare edge policy, last direct **200** on 2026-12-07 |
| mcp.so | `/servers/corpusiq-docs` | **200** at **858,387 bytes**, 9 name hits; filing **#3537** still open since 2026-08-12, nothing refiled |
| Glama connector | `/mcp/connectors/io.corpusiq/multi-source-mcp` | **200** at **549,531 bytes** |
| Glama repository page | `/mcp/servers/CorpusIQ/corpusiq-docs` | **200** at **189,812 bytes**, 13 name hits |
| Smithery | `registry.smithery.ai/servers/<publisher>/Cprusiq` | registry record **200** at **214,127 bytes**; the search API answered **500** at a 40-byte body; the public pages have been gone since the 2026-10-31 replatform |
| Official MCP Registry | `io.corpusiq/multi-source-mcp` | **1.0.3** `isLatest: true`, **active**, carrying the **40+** description |
| Anthropic Connectors Directory | `scripts/anthropic_directory_watch.py` | exit **0**, **1,299** pages scanned, **0** hits, `listed=False` |

**New-directory leg: dry for the eighth consecutive measurement.** One unauthenticated GitHub search over MCP directory repositories pushed today returned 30 rows and decomposed into already-tracked surfaces or sub-five-star micro indexes (`neurosymbolic-ai/mcp-and-agent-security`, `OpenRootdev/toolindex`, `Jackalope-Dev/all-mcps`, `siopenany/justmcp`, `shibley/mymcptools`, `wwqking/mcp-radar`), plus a `mambalabsdev` actor fleet of Apify wrappers. No submission was typed into, per the standing micro-index precedent.

## Records note: the night pass left its page and its guides but not its stamps

The December 11 night sweep published four guides and this catalogue's night page through **PR #787** (squash `a7888ccdf5`) and added its entry to the sweeps index, but wrote **no** `.last-sweep` line and **no** `T-DEC11-MCPDIR-0300` gate or task-history row. This pass appends its own stamps and records the gap rather than back-dating the night's.

## Limits recorded

- **The directory reading is one host's view.** The **403** on the mcpservers.org detail route has been the edge policy from this IP since early November; presence rests on the platform's own sitemap, which is the stronger surface.
- **Three ships, not ten.** The other **26** filings were read and dispositioned; a hold with its shelf named is a result, and the queue is not a catalogue quota.
- **One candidate is still unmeasured.** EDmed Prices is recorded as a challenge-edge hold because two probes were refused, not because the server was judged.
- **No stamp is a claim of no change.** The `lastmod` scan covers only the maps that carry stamps at all, and a page edited without a new stamp would not appear here.
- **The PROGRESS counts moved by this pass are measured, not estimated.** Run `scripts/sync_progress_counts.py` before staging, then `scripts/check_progress_counts.py` before the push.
