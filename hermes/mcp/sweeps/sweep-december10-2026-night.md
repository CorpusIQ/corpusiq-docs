---
title: "MCP Server Discovery - December 10, 2026 (Night)"
description: "A directory flat by key for six hours, thirty feed cards rotating three in and three out, and three keyless tools worth a guide."
category: "Research"
added: 2026-12-10
source: "mcpservers.org /sitemap.xml and its seventeen server-bearing maps read 2026-12-10 at 10:05Z and diffed against the 28,777-key canonical on disk written at 04:06Z; mcp.so /feed read 2026-12-10 at 10:05Z at 157,133 bytes and parsed with the same card extractor as the stored 04:06Z copy; chatmcp/mcpso issues #9358-#9420 read 2026-12-10 at 10:09Z with fifteen bodies; POST initialize, tools/list and tools/call on https://api.tokentide.app/mcp, https://postquantumready.dev/mcp and https://worldinlayers.com/mcp, plus a keyless tools/call refusal on https://app.cannonballdata.com/api/mcp"
tags: [mcp, discovery, sweep, night, ai-inference, pricing, security, tls, post-quantum, geospatial, weather, keyless, directory-flat]
last_updated: "2026-12-10"
---

# MCP Server Discovery - December 10, 2026 (Night)

**The directory did not move by a single key in six hours, and the value arrived from the filing queue instead: three servers that answer a price, a grade and a coordinate without an account.**

```text
Window:     2026-12-10T04:02Z to 2026-12-10T10:05Z, six hours
Canonical:  17 server-bearing maps, all 200
Raw:        43,490 <loc> across the seventeen against 43,489, +1
Union:      28,777 keys on both sides, 0 additions and 0 removals
Stamps:     1 row at or after the cutoff, newest 2026-12-10T05:12:55Z
Feed:       200 at 157,133 bytes, 30 cards over 30 distinct slugs, 3 in and 3 out
Queue:      #9358-#9420, 63 filings, 15 bodies read
Shipped:    3 servers with guides
```

## The directory: one raw row of movement, zero keys

All seventeen server-bearing documents named by `/sitemap.xml` answered **200**: the fifteen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. The raw count across them reads **43,490** - the shards summing to **43,217**, priority **258** and remote **15** - against **43,489** at the **04:02Z** evening capture, so one row appeared somewhere in six hours and no membership changed. The locale-stripped key set is **28,777** on both sides: **0 additions and 0 removals**, which is the third consecutive pass to report a flat directory.

| Map | Raw | Distinct (locale-stripped) |
|---|---|---|
| servers/1 | 4,186 | 2,468 |
| servers/2 | 2,512 | 2,102 |
| servers/3 | 2,956 | 2,201 |
| servers/4 | 3,170 | 2,254 |
| servers/5 | 3,342 | 2,293 |
| servers/6 | 2,877 | 2,197 |
| servers/7 | 5,851 | 2,830 |
| servers/8 | 2,669 | 2,146 |
| servers/9 | 2,578 | 2,128 |
| servers/10 | 2,578 | 2,128 |
| servers/11 | 2,515 | 2,111 |
| servers/12 | 2,364 | 2,081 |
| servers/13 | 2,407 | 2,089 |
| servers/14 | 2,435 | 2,093 |
| servers/15 | 777 | 777 |
| priority-servers | 258 | 84 |
| remote-mcp-servers | 15 | 0 on the `/servers/` prefix |

The quality of the flatness is worth stating precisely, because a count is not a diff and this pass did not keep the map bytes to hash. What binds here is the key set: the capture written at **04:06Z** holds **28,777** keys and this read returns the same **28,777** after inline locale prefixes are stripped and `%23` is normalised, computed by the same normaliser on both sides. The raw rise of one row is therefore a locale form or a re-shard artefact, not a product.

The `lastmod` scan agrees. Exactly **one** row anywhere in the seventeen maps carries a stamp at or after **04:00Z**: `2026-12-10T05:12:55Z` on `/servers/akzar1el/mcp-trendpulse`, a page already catalogued here as [Trendpulse MCP](/hermes/mcp/servers/external/trendpulse-mcp/), so the only recorded activity in the window is an update to an existing entry.

`/sitemap.xml` names **19** documents. Two of them are not server maps and were excluded, as every pass since November has excluded them: `static.xml` at **814** rows and `skills.xml` at **13,124** rows, the second being the agent-skills surface whose paths carry an owner and a skill name rather than a server. Folding either into the union would add tens of thousands of keys that are not products.

## Ships

**[Tokentide MCP - AI Inference Priced by the Daily Tide](/hermes/mcp/servers/external/tokentide-mcp/)** answers "what does this workload cost right now" with the multiplier attached. **18** tools, the pricing surface keyless and the account surface behind OAuth 2.1 with dynamic client registration. Driven: `get_market` at **10:07Z** returned epoch **2026-12-10** open at Standard **0.703804×** (**29.6%** off) and Low Tide **0.492663×** (**50.7%** off), with tomorrow opening at **0.72×** and a published hourly tide table carrying its own hash; `estimate_cost` on **gemini-4-carbon** at **1M** input and **250k** output returned a list price of **$11.25** against **$7.91766** on Standard, **$5.542358** on Low Tide, **$5.67126** at the cheapest remaining moment today and **$8.10** at tomorrow's open; `list_models` returned **138** text models, first **40** shown, with both lanes priced per million. Defect recorded: an invented model id returns `400 invalid_request` with a request id rather than a zero price, and the ids are `gemini-4-carbon`-shaped rather than provider names.

**[Post-Quantum Ready MCP - TLS Grading for the 2027 Deadline](/hermes/mcp/servers/external/post-quantum-ready-mcp/)** performs a real TLS 1.3 handshake and scores what comes back. **6** tools, all keyless, MIT. Driven: `check_domain` on **corpusiq.io** returned **90/100 (A)** in a **1,369 ms** live probe - key exchange **X25519MLKEM768 (0x11ec)** on **TLSv1.3**, forward secrecy on, static RSA rejected, traffic **60/60** - with certificates at **30/40** because the leaf is **RSA-2048**; chain of **4** to **ISRG Root X1**, **90-day** validity with **47 days** remaining, CAA restricted to three CAs, **DNSSEC not signed**, resolved to **216.150.16.193** on **Vercel**. `get_pq_deadlines` returned nine dated milestones with sources, from Apple's P-256 subordinate-CA ban dated today through the **2027-03-15** browser distrust of P-256 chains and the **2027-07-01** Merkle Tree Certificate target. Five of six tools were listed and not driven.

**[World in Layers Atlas MCP - Any Place, Forty Layers](/hermes/mcp/servers/external/world-in-layers-atlas-mcp/)** puts a cited environmental value at coordinates. **10** tools, keyless to **300** units a day, every response restating the units charged. Driven: `atlas_status` returned **15** upstreams with NOAA GFS `ready` on a **2026-12-10T00:00:00Z** run and FMI SILAM air quality `stale` on a **2026-12-07** run; `atlas_find_place` resolved **Scottsdale** to `geonames:5313457` at **33.5092, -111.899** with population **236,839** and offered the postcode namesake as a candidate; `atlas_get_point_values` returned two places by four layers at **2026-12-10T12:00:00Z** - Scottsdale **13.4 °C**, **31%**, **6.1 µg/m³** and **5 km/h** against Marseille **13.8 °C**, **64%**, **2.6 µg/m³** and **34 km/h** - each row carrying a citation id, provider, snapshot version and retention date, with the PM2.5 citation flagged stale. A wrong argument key was refused by name rather than ignored.

## Also identified this pass (not catalogued)

**Feed arrivals, three, all held on a named shelf.** **OpenClips** (`openclips`, `https://openclips.ai/mcp/`) is brand-consistent video ads, reels and carousels with **14** style packs and an exact cost quoted before each render - the strongest of the three, held on the generative-media shelf because the interesting number is a credit cost this pass did not test. **Versus** (`versus`, `https://mcp.tryversus.io/mcp`) is verified sports leaderboards and athlete comparisons across nine sports with **6** tools, held as a sports-data vertical with no business-system data behind it. **Dulypost** (`dulypost`) sends real US mail from a PDF or typed letter with proof of mailing, **5** tools - a genuinely unusual surface for invoices and collections, held pending an endpoint: its mcp.so page names no MCP URL, so nothing could be probed. Rotation out: `sherpa`, `signay` and `snaptrade-trading`, each already disposed on an earlier page.

**Queue, #9358-#9420, 63 filings with fifteen bodies read.** The window opens after the last recorded queue read at **18:01Z** on December 9. The shippable three all filed inside the last six hours: Tokentide (`#9415`), Post-Quantum Ready (`#9411`) and World in Layers Atlas (`#9413`). **Cannonball prices** (`#9416`, `app.cannonballdata.com/api/mcp`) is the near miss and the reason its class stays open: **7** tools over Australian grocery prices with `search_products`, `compare_prices`, `price_history`, `specials` and a beta `cost_basket`, keyless at initialize and tools/list - and `tools/call` answered **401 unauthorized**, so the tier is documented and nothing was driven. Others held by shelf: knowledge bases **Ante** (`#9417`, OAuth 2.1 with CIMD and dynamic registration) and **Fundify** (`#9412`, investment clubs and SACCOs behind OAuth); document generation **Konsilito Ghost** (`#9408`) and **Locus Files** (`#9410`, semantic search over local folders); fitness **Trackup** (`#9407`); AEC tooling **Horizun Civil 3D** (`#9403`) and its four siblings filed in the same minute (`#9399`-#9402, Revit, Power BI, MS Project, Navisworks) as one vendor fleet; cryptography scanning **qshift** (`#9409`) and **pqcheckup** (`#9377`) beside the shipped Post-Quantum Ready; table comparison **Pramaan** (`#9414`) on the local-utility shelf; multimodal gateways **ModelPop** (`#9419`) and **Tokentide**'s neighbour **HappyWan** (`#9381`); agent-social **Fork** (`#9404`); and the remainder on their recorded verticals, among them **SE AI**, **DocuDetect**, **byondr PDF Tools**, **Bill Check**, **Proteus Matrix Gateway**, **FacturFlow**, **AnalyticsTrend**, **Secably**, **CastKit**, **Clerkfield**, **FarsiRouter**, **Oyeh**, **Amorphous**, **Schedurly**, **CrowdWisdom Trading**, **Fizland**, **Dream Neighborhood Data**, **BizBooks Pro**, **Plancia** and **SafeToCall**. One filing in the window is a pull request rather than a submission (`#9367`), and `#9375` is an update request for an existing OpenHire page.

## Method notes for the next pass

- **A flat key set is the claim, not a flat count.** The raw total moved by one row while membership did not move at all, so the page reports both and names which one binds. Hashing the map bytes would be stronger and needs the capture kept in the repository rather than in the profile's data directory.
- **Read the queue early on a night tick.** The directory has been flat for three passes and every ship this window came from a filing made after 08:36Z, so on a quiet night the queue is the sweep.
- **A keyless tool list with a 401 on the first call is a clean hold.** Cannonball's `initialize` and `tools/list` answered and its first `tools/call` refused; recording the tier is more useful than driving an open endpoint of the same class.
- **Paraphrase the argument names before probing.** Two of three servers were driven first time; the third refused `name` where its schema wanted `query`, and the refusal was worth recording because it is what a client will hit.
