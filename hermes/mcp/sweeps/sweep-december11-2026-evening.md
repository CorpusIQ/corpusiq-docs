---
title: "MCP Server Discovery - December 11, 2026 (Evening)"
description: "Seventeen feed cards rotated through, thirty queue filings, and four servers catalogued: a 120-tool cross-agency public-records engine, 26 exact text tools, a priced appliance catalogue and the clearest pay-per-call contract in the tree."
category: "Research"
added: 2026-12-11
source: "mcpservers.org /sitemap.xml and its fifteen server-bearing shards plus priority-servers.xml and remote-mcp-servers.xml read 2026-12-11 at 23:15Z and diffed against the 28,776-key canonical written at 10:04Z; mcp.so /feed read at 23:18Z at 154,782 bytes and diffed against the 03:00 MST capture; chatmcp/mcpso issues #9569-#9598 listed at 23:30Z with ten bodies read; POST initialize, tools/list and twenty-one tools/call requests against https://meridian.mountainwave.ai/mcp, https://textkit.tech/mcp, https://compare.ac/api/mcp and https://vanbornlabs.com/mcp"
tags: [mcp, discovery, sweep, evening, public-data, entity-resolution, text-tools, commerce, pay-per-call, keyless]
last_updated: "2026-12-11"
---

# MCP Server Discovery - December 11, 2026 (Evening)

**The directory did not move and the feed did, and the value came from one idea: who a record belongs to. A 120-tool engine that stitches seventeen federal agencies onto one entity key, a text server that returns the count a model cannot, an appliance catalogue where every price carries its store and its date, and a pay-per-call surface whose refusal is a machine-readable invoice.**

```text
Window:     2026-12-11T18:05Z to 2026-12-12T04:00Z, about ten hours
Documents:  17 server-bearing, all 200 (15 numbered shards, priority, remote)
Raw:        43,230 <loc> (42,975 shards + 240 priority + 15 remote)
Union:      28,776 locale- and fragment-normalised keys, the same on both bases
            0 additions, 0 removals
Stamps:     27,052 of 42,975 shard rows carry a lastmod; 0 at or after the cutoff
Feed:       200 at 154,782 bytes, 37 anchors over 37 distinct slugs, 17 in / 17 out
Queue:      #9569-#9598, 30 filings
Shipped:    4 servers with guides
```

## The directory: flat to the key

All fifteen numbered shards plus `priority-servers.xml` and `remote-mcp-servers.xml` answered **200**. The shards hold **42,975** raw rows, priority holds **240** and remote holds **15**, for **43,230** across seventeen documents, the same total the midday capture read. The locale- and fragment-normalised key set came back at **28,776 on both sides**: **0 additions and 0 removals**.

The `lastmod` scan is the honest part of a flat pass. **27,052** of **42,975** shard rows carry a stamp, **62.9%** of the directory, and **none** of them is at or after the **18:05Z** cutoff. The newest stamp anywhere in the seventeen documents is **2026-12-11T16:57:25Z**, which the midday supplement already recorded as a re-stamp wave on pages we hold. No page recorded an edit inside this window.

This is the seventh consecutive pass with no new product in the directory. The movement that continues is structural: shard rows drift as the platform re-serves duplicates, and the key set holds.

## The feed: seventeen in, seventeen out

`/feed` answered **200** at **154,782 bytes** with **37** anchors over **37** distinct slugs and **30** timestamps. Against the 03:00 MST capture on disk, the slug set rotated completely inside the day: **17** cards left the rotation, among them `bujasaju-mcp-ae2530`, `commerce-spine`, `deposio`, `google-ads-by-loopthink`, `lazybooks`, `shiphero-mcp`, `socialprofiler` and `unblocked`, and **17** arrived:

| Card | Fate |
|---|---|
| `suitedash-official` | held, OAuth, 400+ tools |
| `aeropartsbridge-com`, `affectionplus-com` | held, one `capit.net` fleet, 401 |
| `notra` | held, 401 `invalid_token` |
| `pqc-posture-mcp` | held, local `fastmcp`, no hosted endpoint |
| `hotato` | held, local MIT voice-agent test suite |
| `textkit` | shipped |
| `synup-mcp` | held, hosted OAuth local-marketing |
| `jet` | keyless, 9 tools, held on consumer transport |
| `nodewright-mcp-registry` | keyless, 4 tools, held as a registry-over-a-registry |
| `get-shouting` | keyless, 4 tools, unprobed beyond discovery |
| `typescript`, `probe-x2` | junk and test listings, one on a raw IP |
| `rankrush-remote` | held, 401 on both paths |
| `ghost-writer-4522a1` | held, local instructions, no endpoint |
| `esignly` | held, OAuth e-signature, 59 tools |
| `pluck-...` | held, x402 lane now carried by the Van Born guide |

The midday supplement recorded the feed byte-identical at 18:00Z, so the whole rotation happened during the day and not in this window. That is worth writing down because it makes the sixteen other passes that saw nothing look like what they were: quiet, not broken.

## The queue: thirty filings, four worth a probe

Issues **#9569** through **#9598** were filed inside the window. Ten bodies were read.

- **Meridian by Mountain Wave** (`#9581`) and **Van Born Labs Data Tools** (`#9578`) and **compare.ac** (`#9586`) shipped, see below.
- **DocFlow** (`#9569`) is a private e-signature for agents at `https://getdocflow.eu/mcp`, OAuth 2.1 plus a bearer key, nine tools, ten free signed documents a month. Held on the e-signature shelf beside eSignly, both account-bound.
- **tgcn Telegram Search** (`#9570`) answers keylessly as `you.tgcn/search` 1.1.1 with one tool. Held on the consumer messaging shelf: a search over Telegram channels has no business-system data behind it.
- **cochain** (`#9571`) answers keylessly as `cochain` 0.1.0 with **14** tools over chain state. Held on the crypto shelf that now has three residents.
- **Ledgorithm** (`#9572`) is a double-entry bookkeeping surface for small businesses and landlords, OAuth 2.1 with a 14-day trial and an API-key endpoint. Business-relevant and account-bound; held with the OAuth path named.
- **PacketExchange** (`#9590`) returns **401** at its directory route while its filing claims keyless route and price search. Held on the measured 401.
- **FormGPT** (`#9594`) is Google Forms over OAuth and held on the productivity shelf. **The Peru trio** (`#9595`-`#9597`, SUNAT tax, Olva shipping, Shalom courier) is one vendor shipping three API-key surfaces for tax, shipping and courier records, held on the API-key fleet class.
- Out of scope: **Drawline** (GLP-1 calculator), **GoFaceless**, **Refy** (design), the **unit** and **uptime** agent games, **AudioSmith** and **Refto** (local), **Battle Training** (closed), **Piloto do Afiliado** (affiliate).

## Ships

**[Meridian by Mountain Wave MCP - One Company, Seventeen Agencies](/hermes/mcp/servers/external/meridian-mountain-wave-mcp/)** is the pass. **120** tools over **574M** public records, keyless, each answer carrying `commercial_tier`, `resale_permitted` and its federal-public-domain provenance. Measured: `initialize` **200** as **meridian-by-mountain-wave 1.8.0**; the Apple dossier returned **84,793 bytes** in **245 ms** of tool time, **12** domains matched, **15** agency systems, **34** bridges, composite **88.83**, with compliance hygiene at **72.7** against a peer median of **93.4** and a predicted 12-month recall probability of **1.67%**; Booz Allen screened to **USD 87,588,559,422.52** across **126,914** awards and **39** agencies at HHI **3189**, with a second legal entity in New Jersey at HHI **10000**; **10,601** public companies ranked on XBRL revenue; **84** OFAC matches on one name out of **12,329** corporate, vessel and aircraft records; and Maricopa County returned at **4,689,558** people, **3.8%** unemployment and **USD 1,839** fair market rent. Three defects recorded, including two tools disagreeing on Apple's patent count and its home state.

**[TextKit MCP - Counting What a Language Model Only Guesses](/hermes/mcp/servers/external/textkit-mcp/)** is **26** read-only text tools with no account and no key. Measured: `count_tokens` returned exactly **7** tokens and **4.71** characters per token; `count_text` returned X **98 of 280** with **182** left, SMS **98 of 160** with **62** left and LinkedIn **98 of 3000** for the same string; `token_budget` spread **15** o200k tokens across **11** models from a **1,050,000**-token window to **1,048,576**; `remove_em_dashes` changed **2** of **2**; `find_invisible_characters` caught **4** hidden code points including **U+202F**; `check_ai_words` flagged **5 of 16** words against a **315**-word Kobak et al. list at **312.5 per 1,000**; and `check_spam` counted **7** exclamation marks and **25%** capitals in one deliberately bad email.

**[compare.ac MCP - Retail Prices That Carry the Day They Were Read](/hermes/mcp/servers/external/compare-ac-mcp/)** is **13** keyless tools over US household climate appliances where every price names its store and its check date. Measured: a **350 sq ft** room sized to **8,000 BTU** with **164** matching units, led by a TCL unit at **USD 199.97** from Electronic Express, `price_checked: "2026-12-11"`; a heat pump search returning **95** matches at **USD 599.99** and **USD 664.00**; the 25C credit refused honestly on an **USD 8,000** 2026 install, citing Public Law **119-21** and the **December 31, 2025** termination while pricing a **USD 500** state rebate; and a model lookup that returned `found: false` with two next steps rather than a nearest match.

**[Van Born Labs Data Tools MCP - 51 Tools Priced Per Call](/hermes/mcp/servers/external/vanbornlabs-data-tools-mcp/)** is the pay-per-call lane measured end to end. `initialize` answered **200** keylessly and `tools/list` returned **52** tools; the free `list_prices` call returned **51** priced rows from **$0.003** for a redirect chain to **$0.15** for a ten-token deep scan; and every data call returned the same x402 v2 envelope inside an HTTP **200** tool result, naming **10000** units of USDC on Base and **5000** on Solana with the asset contract and receiving address printed. No data tool was paid for, so nothing here is a measurement of output quality, and the guide says so.

## Listings

CorpusIQ's own presence is unchanged: both slugs, `/servers/corpusiq-io` and `/servers/corpusiq/corpusiq-docs`, are still in the fresh 28,776-key canonical, and the official MCP Registry answers **200** for `io.corpusiq/multi-source-mcp` at `https://mcp2.corpusiq.io/mcp`, status `active`.

## Held, with the shelf named

Seventeen feed cards and thirty queue filings were triaged and eleven shelves named: hosted-OAuth business systems (SuiteDash, Synup, Ledgorithm, DocFlow, eSignly, FormGPT), the `capit.net` per-domain fleet, measured 401s (Notra, RankRush, PacketExchange), local-only builds (pqc-posture, hotato, ghost-writer, AudioSmith, Refto), crypto (cochain and CAPO, beside the token-safety tools inside Van Born's price list), consumer messaging (tgcn), consumer transport (JET), affiliate (Piloto do Afiliado), health calculators (Drawline), and junk or test listings (typescript, probe-x2). No hold in this pass was reversed.
