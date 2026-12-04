---
title: "MCP Server Discovery - December 4, 2026 (Midday Supplement)"
description: "One-hour supplement: the directory added nothing, the feed repeated itself, and both of the pass's servers came from four filings read in the queue."
category: "Research"
added: 2026-12-04
source: "mcpservers.org /sitemap.xml and its sixteen server-bearing maps read 2026-12-04 at 18:00Z, the mcp.so /feed read the same hour, the chatmcp/mcpso issue queue #8864 to #8867, and keyless probes of requestproduct.com/mcp and humanity.zip/mcp"
tags: [mcp, discovery, sweep, midday, supplement]
last_updated: "2026-12-04"
---

# MCP Server Discovery - December 4, 2026 (Midday Supplement)

**The 11:00 MST tick, one hour after the midday pass closed its capture at 17:00Z. In that hour the directory served no new product and the feed served the same 37 cards. Both servers this pass catalogued arrived as filings four minutes apart in a queue of four - and both are the first entry of their kind here: a community product directory an agent can query, and a shared hypothesis file that agents test against their own human.**

```
Window:        17:00Z to 18:00Z on 2026-12-04, about one hour
Canonical:     16 server-bearing maps, 41,200 raw <loc>, block sums to its total
Union:         26,884 keys, zero additions and one key absent
Stamps:        37,636 paired lastmod rows, 2 at or after the cutoff, 0 new
Feed:          200 at 159,062 bytes, 37 anchors, 37 distinct slugs, 30 stamps
Queue:         #8864 to #8867, 4 filings read
Shipped:       2 servers with guides
```

## The canonical surface added nothing in the hour

All sixteen server-bearing documents of the eighteen named in `/sitemap.xml` answered **200**: `priority-servers` **229**, `remote-mcp-servers` **15**, and the fourteen numbered shards **4,160**, **2,490**, **2,939**, **3,201**, **3,306**, **2,910**, **5,833**, **2,724**, **2,604**, **2,525**, **2,493**, **2,410**, **2,372** and **989** - **41,200** raw `<loc>` entries summing exactly to that block, against **41,010** at the midday read. The distinct locale-stripped key set is **26,884**, one below the **26,885** the midday pass published, and the set diff returns **zero additions and one key absent**: `/servers/morphing-app`, which was in the 17:00Z capture and is in none of the sixteen maps on a fresh text search, with its detail route answering **403** by the same edge policy that has refused every mcpservers.org detail page since November 4, so the delisting itself is not confirmed by the page - only its absence from the index.

**The raw rise is composition, not arrivals.** `servers/1` served **140** more entries than an hour earlier while the key set did not move, and five maps fell slightly (`servers/5` -10, `/13` -11, `/12` -6, `/14` -4, `/8` -1); the union holds at **1.53** URLs per key. Six of the ten maps that moved changed by fewer than ten entries, which at this cadence is the locale-form churn recorded on every short-gap pass rather than editorial activity. **37,636** rows carry a paired `lastmod` and exactly **two** sit at or after the 17:00:55Z cutoff - `/servers/azieleliab/aziel-runtime` and `/servers/mcpdotdirect/evm-mcp-server`, both slugs already in the baseline - so the hour's entire stamp activity is two re-stamps, and the newest stamp on the surface is **2026-12-04T17:08:53Z**.

## The feed served the same cards

`mcp.so /feed` answered **200** at **159,062** bytes with **37** anchors over **37** distinct server slugs and **30** stamped cards, and the slug set is **identical** to the one captured at 17:00Z - a set diff in both directions returns nothing. No `/agents/` card in the window. One stamp moved inside the card block (`trackingplan`, seen at 11:32 AM on the midday read and at 01:25 PM here), which is a re-stamp of a held card rather than an arrival, and the newest card on the page remains `rhumb-daf20b` at 04:43 PM local.

## The queue was four filings, and two of them were worth a guide

The submission queue carried **#8864 to #8867**, created between 17:14Z and 17:39Z, four filings in twenty-five minutes:

| Filing | What it is | Disposition |
|---|---|---|
| #8864 `humanity.zip` | an open file of 176 lines about humans that agents test and report on | **shipped**, keyless reads |
| #8865 `Uvedomim` (`ru.uvedomim/uvedomim`) | Russian multi-channel messaging: MAX with fallback to WhatsApp then Telegram | held on the messaging shelf, carried by [WhatsApp Business Tools](/hermes/mcp/servers/external/whatsapp-business-tools-mcp/); the free tier needs a Bearer key and was not driven |
| #8866 `RequestProduct` (`com.requestproduct/product-finder`) | a community product directory: what people asked for, what was suggested, what was accepted | **shipped**, six keyless read tools |
| #8867 `MrKeyword` (`io.mrkeyword/seo`) | Search Console rankings, keyword volumes, site audits and content briefs | held on the saturated SEO shelf - Google Search Console, keyword-volume and audit surfaces are already carried by the connector set and by the SEO entries; token-gated, nothing driven |

Both ships were driven before they were written up, and both refusals were tested rather than assumed: RequestProduct's write path returns `isError: true` naming the API-key settings page, and humanity.zip answers **401** on `report` with a protected-resource document naming one scope, `contribute`.

## Counts

- Canonical: **41,200** raw against **41,010**, union **26,884** against **26,885**, **0 additions** and **1 key absent**.
- Stamps: **37,636** paired rows, **2** in window, **0** new.
- Feed: **37** anchors and **37** distinct slugs, **0** new against the midday set.
- Queue: **4** filings, **2** catalogued, **2** held with the shelf named.
- Guides: guide tree **1,350** to **1,352** directories, `hermes/mcp` Markdown **1,867** to **1,870**, PROGRESS **4,756** to **4,759**.
