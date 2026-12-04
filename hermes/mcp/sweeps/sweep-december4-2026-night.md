---
title: "MCP Server Discovery - December 4, 2026 (Night)"
description: "Night sweep: the canonical surface moved by one key and not one stamp, two feed cards arrived above the cutoff, and three keyless servers were driven to a guide from a twenty-five filing queue window."
category: "Research"
added: 2026-12-04
source: "mcpservers.org /sitemap.xml and its sixteen server-bearing maps read 2026-12-04 at 10:05Z, the mcp.so /feed read the same hour, the chatmcp/mcpso issue queue #8813 to #8837, and keyless probes of numbers.sg/api/mcp, xrechnung-pro.de/mcp, rungoodword.com/api/mcp and tivrin.com/mcp/public"
tags: [mcp, discovery, sweep, night]
last_updated: "2026-12-04"
---

# MCP Server Discovery - December 4, 2026 (Night)

**The 03:00 MST tick, six hours after the evening pass closed its capture at 04:05Z. The directory was completely still: one key moved, no stamp moved, and the newest `lastmod` on the whole surface was older than the cutoff. The pass found its three servers in the filing queue instead, and drove every one of them to a measured result rather than a description.**

```
Window:        04:05Z to 10:05Z on 2026-12-04, about six hours
Canonical:     16 server-bearing maps, 41,073 raw <loc>, block sums to its total
Union:         26,885 keys computed now, one above the 26,884 the evening pass published from the same 41,073 raw rows
Stamps:        16,884 paired lastmod rows, 0 at or after the cutoff, newest 2026-12-04T01:41:32Z
Feed:          200 at 157,728 bytes, 37 anchors, 30 cards with an age, 2 above the cutoff
Queue:         #8813 to #8837, 25 filings read
Shipped:       3 servers with guides
```

## The canonical surface did not move

All sixteen server-bearing documents returned their evening counts: `priority-servers` **234**, `remote-mcp-servers` **15**, and the fourteen numbered maps **4,004**, **2,497**, **2,947**, **3,146**, **3,307**, **2,901**, **5,866**, **2,728**, **2,606**, **2,546**, **2,486**, **2,403**, **2,360** and **1,027**, summing to **41,073** against **41,073** at the evening read. The distinct key set per map is identical, and the keyed union computes to **26,885** from the same **41,073** raw rows, one key above the **26,884** the evening pass published. Both counts come from the same baseline file, so the one-key difference is a counting artefact of the evening pass rather than a publish, and no `lastmod` after the cutoff exists to explain it.

The set diff against the night baseline file on disk is **340 additions and 1 removal**, and the whole of the 340 arrived in the evening's six-minute crawl between 00:14Z and 00:21Z; the pass found **no `lastmod` at or after 04:05Z anywhere on the surface**, and the newest stamp is **2026-12-04T01:41:32Z**, more than two hours before the evening capture closed. The removal is `openmortgage-thecompound-tech`, absent from all sixteen maps for the third consecutive read.

The pass also closed a pipeline gap: the evening pass reported a union of 26,884 against a baseline of 26,546 and did not write a new baseline, so this pass wrote `mcpservers_canonical_20261204_0301.txt` with **26,885** keys. The next diff is now against a file from today.

## The feed moved, and both arrivals were held

The feed answered **200** at **157,728 bytes** with **37** anchors and **37** distinct server slugs. **30** cards carry a submission age, and only two sit above the 04:05Z cutoff:

| Card | Age at read | Shelf | Why held |
|---|---|---|---|
| `medcp-aabd02` (MedCP) | 1 hour | health | a free PubMed server, single-purpose literature retrieval, health vertical already dispositioned |
| `memodue-agent-tools` (MemoDue) | 3 hours | agent memory | reminders and notes for an agent, the memory shelf is saturated |

The remaining 28 cards are the evening set, unchanged in order.

## The queue is where the passes are now won

Twenty-five filings arrived between **04:05Z and 09:51Z**, #8813 to #8837, and the window carried three servers that answered a keyless handshake and then a real question.

**Numbers.sg** (#8827) is the strongest find of the pass and the first Singapore data surface in this tree: **38** datasets over **8** tools, from SORA to COE to seven CPF series to the IRAS stamp-duty tiers, each answer carrying its agency, its check date and its `reuse` term. Three of its calculators were checked by hand and all three reproduced.

**XRechnung Pro** (#8831) is the first endpoint here where a keyless call produced **both** legal artefacts of a German e-invoice: XRechnung 3.0.2 UBL and ZUGFeRD/Factur-X PDF/A-3, both through KoSIT with zero warnings, for free, three times a month. The XML was downloaded at **5,324 bytes** and re-validated independently to `verdict: "valid"`.

**Tivrin** (#8822) answers a question the catalog's US job servers cannot: what an accounting role pays in India, from **226** posts where the employer wrote the number, with the middle half and the post count beside the median. Two calls per employer is the cap that makes the median honest, and the tool states that cap in its own payload.

## The hold that mattered

**Goodword AI** (#8836) filed a local-SEO product: score a Google listing against nearby competitors, rank the block, and plan the climb. Its filing is specific and its handshake is clean, `Goodword` **1.0.0** with **4** tools, keyless. Driven on one real business, the product did not appear:

```
check_listing  -> score 85, rating 5, reviews 25, findings [], position null, of 0, radius_km 0
compare_block  -> table [], your_position null
climb_plan     -> position null, of 0, next []
```

The self-score works and the comparison, which is the pitch, returns an empty table. `find_business` for *Binkley's Restaurant, Cave Creek AZ* answered with a mountain and a pool painting company, so the search behind it is also loose. It is held, not catalogued, and the defect is recorded because a score of 85 with no block behind it would read as a good listing rather than a thin answer.

## What was driven, and what the drivers cost

Seven keyless probes ran against six endpoints: `rungoodword.com`, `xrechnung-pro.de`, `numbers.sg`, `tivrin.com`, plus `mcp.apify.com` skipped on its standing token policy. Four endpoints produced guides or a measured hold. Latency ranged from **0.5 seconds** on the Leitweg check to **two 45-second timeouts** on Tivrin's public endpoint before a third attempt answered: the slowest endpoint of the pass is the one whose tools are worth quoting.

## Shipped this pass

- [Numbers.sg - Singapore Data With Its Source and Date](/hermes/mcp/servers/external/numbers-sg-mcp/)
- [XRechnung Pro - A German E-Invoice Created and Checked](/hermes/mcp/servers/external/xrechnung-pro-mcp/)
- [Tivrin - India and Gulf Jobs With Stated Pay](/hermes/mcp/servers/external/tivrin-mcp/)

Held with the shelf named in the [catalog entry](/hermes/mcp/servers/external/): Goodword AI, floGPT, Mimetic, the Apify B2B and KYB suite, PlugKit, PostSyncer, Earnstile, Prontaro, Shuttle Browser, Phase AI Proxy, Clawpedia, ReMynd, Intaj Invoice, Dealo, Durumari, DevIntern, MedCP and MemoDue.
