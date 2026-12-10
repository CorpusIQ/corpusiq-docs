---
title: "MCP Server Discovery - December 10, 2026 (Midday Supplement)"
description: "A directory flat by key for eight hours, two feed cards rotating in, and two keyless tools from the filing queue worth a guide."
category: "Research"
added: 2026-12-10
source: "mcpservers.org /sitemap.xml and its seventeen server-bearing maps read 2026-12-10 at 17:57Z and diffed against the 28,777-key canonical on disk written at 10:05Z; mcp.so /feed read 2026-12-10 at 17:58Z at 157,105 bytes and parsed against the stored 10:05Z card set; chatmcp/mcpso issues #9421-#9452 read 2026-12-10 at 17:59Z; POST initialize, tools/list and eleven tools/call requests on https://mcp.basko.app/mcp and https://caibaoct.com/mcp read 2026-12-10 between 17:42Z and 18:12Z"
tags: [mcp, discovery, sweep, midday-supplement, price-comparison, finance, china, a-share, keyless, directory-flat]
last_updated: "2026-12-10"
---

# MCP Server Discovery - December 10, 2026 (Midday Supplement)

**The directory did not add a single key in eight hours, and the value again came from the filing queue: a five-country grocery price database and a zero-auth screen for China A-share filings.**

```text
Window:     2026-12-10T10:05Z to 2026-12-10T18:00Z, about eight hours
Canonical:  17 server-bearing maps, all 200
Raw:        43,351 <loc> across the seventeen against 43,490, -139
Union:      28,777 keys on both sides, 0 additions and 0 removals
Rename:     one slug form change (www-roo-bz-mcp to roo)
Stamps:     177 distinct keys restamped at or after the cutoff, all held
Feed:       200 at 157,105 bytes, 37 server slugs, 30 stamps, 2 above the cutoff
Queue:      #9421-#9452, 31 filings
Shipped:    2 servers with guides
```

This pass fired on the **11:00 MST** tick as the midday supplement. The **10:00 MST** mcp-directory-check left no canonical capture on disk, so this supplement owns the whole delta since the **10:05Z** night capture rather than a one-hour slice.

## The directory: zero keys in eight hours

All **17** server-bearing documents named by `/sitemap.xml` answered **200**: the fifteen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. The raw count across them read **43,351** on the first capture, against **43,490** at the **10:05Z** night capture, a fall of **139** rows, and a second read a minute later returned **43,348**, so the shards are churning raw rows between reads without changing membership. The locale-stripped key set is **28,777** on both sides: **0 genuine additions and 0 removals**, the fourth consecutive flat pass.

| Map | Raw | Distinct (locale-stripped) |
|---|---|---|
| servers/1 | 4,168 | 1,987 |
| servers/2 | 2,464 | 1,990 |
| servers/3 | 2,929 | 1,994 |
| servers/4 | 3,167 | 1,999 |
| servers/5 | 3,317 | 1,996 |
| servers/6 | 2,890 | 2,000 |
| servers/7 | 5,848 | 2,000 |
| servers/8 | 2,653 | 2,000 |
| servers/9 | 2,574 | 2,000 |
| servers/10 | 2,557 | 2,000 |
| servers/11 | 2,538 | 2,000 |
| servers/12 | 2,372 | 2,000 |
| servers/13 | 2,399 | 2,000 |
| servers/14 | 2,425 | 2,000 |
| servers/15 | 777 | 777 |
| priority-servers.xml | 255 | 34 |
| remote-mcp-servers.xml | 15 | 1 |

The two set differences that do exist are artifacts, proved rather than asserted. A raw diff returns **5** additions and **5** removals. Four are the same page under two URL forms, `%23` against a literal `#` on `/servers/ahmedkhaleel2004/gitdiagram%23use-gitdiagram-from-ai-agents`, `/servers/ai-shopping-feeds/ai-shopping-feeds-mcp%23readme`, `/servers/orcasecurity/orca-skills%23mcp-configuration` and `/servers/podop29/shotpipe-mcp%23shotpipe-mcp`, which normalise to identity. The fifth is one slug changing shape, `/servers/www-roo-bz-mcp` to `/servers/roo`, the same local-business product under a shorter vendor slug. After `%23` normalisation the union reads **28,777** against **28,777** and the only delta is that rename, so the directory contributed **zero new products**, which is why the queue carried the window.

**Restamps are not arrivals.** **177** distinct keys carry a `lastmod` at or after the cutoff of **2026-12-10T10:05:17Z**, the newest at **2026-12-10T11:43:22Z**, and every one is a key already in the catalogue's union. The cluster of stamps in the **11:20-** to **11:44Z** window on established servers such as `modelcontextprotocol/*`, `github-mcp-server`, `netlify/netlify-mcp`, `neo4j/mcp` and `heygen-com/hyperframes` is a re-serving pass, not a wave of launches.

## The feed: two cards above the cutoff

The mcp.so feed answered **200** at **157,105 bytes** with **37** server anchors over **37** distinct slugs and **30** paired stamps. Two cards are newer than the **10:05Z** capture: **liquor-license-feed** at **12:33 PM** UTC and **tables** at **11:55 AM** UTC. Both are recorded as arrivals and neither is catalogued here, because the feed HTML carries no description and the detail route was not read in this pass, so the guide does not describe a product from a slug alone. The rest of the visible rotation (openclips, versus, dulypost at 06:54, 05:27 and 04:48 AM UTC) sits below the cutoff and was already dispositioned by the night pass.

## The queue: 31 filings, two catalogued

The submission queue ran **#9421-#9452** in one authenticated read, **31** filings with **#9446** absent between #9445 and #9447. Two were driven keyless and shipped with guides:

### Basko: a five-country grocery, pharmacy and household price database

Filed at **#9426**. `https://mcp.basko.app/mcp` answered **initialize 200** as **app.basko/basko 1.1.0** on protocol **2025-06-18**, issued a session id, and listed **6** read-only tools over Uzbekistan, Kazakhstan, Russia, the US and Great Britain. Driven: `search_products` for olive oil in the US returned Patio De Viana Extra Virgin Olive Oil at **$27.99** at Whole Foods, credited to **Open Prices by Open Food Facts (ODbL)** with `priceFrom` `priceTag` and `seenOn` **2026-11-18**; `compare_basket` in Uzbekistan for **2** litres of milk and **10** eggs priced **Yandex Lavka** at **209,880 so'm** for **2 of 2** items (milk 1% Musaffo Sut 1L at **16,990 so'm** each, eggs at **175,900 so'm**, delivery **0 so'm**); `get_deals` in Uzbekistan returned a TZMO S.A. soap at **10,000 so'm** at GoPharm with `priceFrom` `website`; and `find_swaps` returned an empty set for a litre of milk, recording thin swap coverage rather than inventing a match. The guide records that US prices are community-recorded from Open Prices while Uzbekistan deals come from store websites, so freshness differs by country.

### CaibaoCT: a zero-auth red-flag screen for China A-share filings

Filed at **#9434**. `https://caibaoct.com/mcp` answered **initialize 200** as **caibaoct-ashare-mcp 9.0.0** on protocol **2025-06-18** with zero auth and listed **3** read-only tools over a stated universe of **5,500+** China A-share companies. Driven: `get_stock_ct` on **600519** returned **[robust] Kweichow Moutai, health score 91/100** on a standard unqualified opinion with no red line triggered, and **002594** returned **[robust] BYD, 88/100**, showing the score is per company; `screen_stocks` in the `redline` pool returned **154** matching companies in anonymous mode (the total, not the roster); and `get_sector_commodity_radar` on steel returned a futures rolling update dated **2026-12-09** with the per-ton steel gross-margin spread *stable*, quarter cumulative **+2.3%** quarter on quarter, a 20-day spot move of **-0.6%** and the sector's **44** companies averaging a **65** non-high-risk score. The guide records that the output is Chinese, that anonymous mode returns counts rather than lists, and that the server states it is not investment advice.

## Held from the queue, with the reason named

**Mobile MCP (#9421) and Mobile Next (#9422)** on the mobile-automation class, the second also OAuth. **MCTL Academy (#9423)** an education catalogue. **Diwan (#9424)** a local stdio directory of MENA AI resources. **Supercedric (#9425)** OAuth and unmeasured. **Slay Predict (#9427)** the prediction-market and trading class. **Typeshare (#9428)** the social and content-repurposing class, OAuth. **MCP Server Readiness Scanner (#9429) and npm Package Health (#9430)** Apify actors behind an Apify token, the standing actor class. **COMPARINGER (#9431)** OAuth and the jobs class. **Kling AI Official (#9432)** the media-generation class, OAuth, official vendor noted. **MorseKit (#9433)** a Morse-code novelty. **#9435** withdrawn. **PrithVisor Weather (#9436)** the weather class plus a key issued by email. **Ampsu (#9437)** a calorie tracker, consumer health and OAuth. **HACK:ON (#9438)** an events vertical. **Snavigo (#9439)** a vendor product agent rather than a data surface. **HausCraft (#9440)** a design calculator, account tools behind OAuth. **BizNameChecker (#9441)** the strong hold of the batch, a keyless seven-tool LLC, trademark, domain and state-naming checker held on the narrow business-registration utility class rather than evidence. **Jobs Data (#9442) and App Intelligence (#9443)** Apify token, the actor class. **Mokt (#9444)** a local browser-capture dev tool. **Crewdeck (#9445)** the project-management class, OAuth. **Proofmarks (#9447)** a local website proofreader. **Lusto (#9448)** the app-screenshot design class, OAuth. **SearchCon (#9449)** the SEO and Search Console class this catalogue already owns. **Zentinel Security (#9450)** the security and pentest class. **PzzaCode (#9451)** a local macOS terminal app. **WHOOP (#9452)** consumer health from a wearable.

## Why a flat pass still ships

A flat canonical dates the window and nothing more. The two products worth a guide were both in the queue and both answer without a key: one turns a shopping list into a per-store total across five countries, the other reads a statutory filing for the accounting that precedes trouble. Neither would have been found by diffing the sitemaps, which is the standing lesson of every flat pass this week.
