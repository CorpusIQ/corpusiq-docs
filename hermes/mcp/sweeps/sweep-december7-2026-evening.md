---
title: "MCP Server Discovery - December 7, 2026 (Evening)"
description: "Evening sweep: the directory flat to the stamp, three window arrivals and three guides from the queue - tracking audit, casino data, email library."
category: "Research"
added: 2026-12-07
source: "mcpservers.org /sitemap.xml and its fourteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read 2026-12-07 at 04:00Z to 04:04Z (Dec 8) and diffed against the 18:00Z capture on disk (27,707 keys); mcp.so /feed read 2026-12-07 at 04:04Z and diffed against the saved 18:00Z feed; the chatmcp/mcpso queue window #9136-#9171 read the same hour; POST initialize and tools/call on https://is-bleeding.com/mcp and https://casino.rip/mcp plus the OAuth discovery documents on https://chat.emaillove.com"
tags: [mcp, discovery, sweep, evening]
last_updated: "2026-12-07"
---

# MCP Server Discovery - December 7, 2026 (Evening)

**The 21:00 MST tick, about ten hours after the midday supplement closed its capture at 18:04Z. The directory did not move by a single key and carried no stamp after 16:39Z; three ships came from the queue and the feed, and each opens a surface this catalog did not carry: a conversion-tracking audit, gambling market data with primary sources, and a library of real marketing emails.**

```text
Window:     2026-12-07T18:04Z to 2026-12-08T04:04Z, about ten hours
Canonical:  14 numbered maps + priority + remote, all 200
Raw:        42,249 <loc> across the fourteen shards, priority 266, remote 15
Union:      27,707 keys against the 27,707 of the 18:00Z capture, 0 additions and 0 removals
Feed:       200 at 157,943 bytes, 35 anchors, 35 distinct slugs, 30 stamps, 10 in and 11 out
Queue:      #9136-#9171, 36 filings
Shipped:    3 servers with guides
```

## A directory flat to the stamp

The sitemap index named **18** maps and the **14** server-bearing numbered shards all answered **200** with per-map raw counts of `4,149 / 2,520 / 2,993 / 3,164 / 3,339 / 2,861 / 5,876 / 2,753 / 2,654 / 2,577 / 2,509 / 2,416 / 2,395 / 2,043`, summing to **42,249** - the same total the midday pass read. `priority-servers.xml` returned **266** raw entries over **34** keys and `remote-mcp-servers.xml` **15** over **1**. The keyed union, normalised for locale prefixes on all three route families, is **27,707** against the **27,707** of the 18:00Z capture on disk: **0 additions and 0 removals**.

The stamp window agrees rather than replaces that measurement: **0** of the **42,249** raw `lastmod` rows carry a stamp at or after the **18:04Z** cutoff, and the newest stamp on the whole surface is **2026-12-07T16:39:40Z**, before the cutoff. Stamps are present on **17,342** locs, and the set diff remains the primary measure on this surface.

The flat result is not a dead read. Every shard answered on the first attempt, the distinct counts are unchanged, and the new baseline was written to disk so the next tick diffs against it.

## Three ships

- [Conversion Tracking Report - Ad Pixels and Consent](/hermes/mcp/servers/external/is-bleeding-mcp/) - **one keyless server that grades any homepage's ad conversion tracking from outside the site: which networks fire, which are installed and silent, whether a server-side path is visible, and whether tracking waits for consent.** Measured keylessly: `initialize` **200** as `is-bleeding` **1.0.0** on protocol **2025-06-18**, `tools/list` **200** with **3** tools (`scan_site`, `get_report`, `get_fix_prompt`, one `domain` argument), `scan_site` on `glossier.com` returning **55/100 (grade D)** with a **30-63** range, five networks with their ids (Meta **391121354387940**, Google **AW-960173363** and **G-J11MBLGD5V**, TikTok **CCQ52JRC77UEQ07IGPRG**, Pinterest **2615292789345**, Microsoft), Snapchat and Reddit **installed but not firing** even after the OneTrust banner was accepted, pixels firing before consent and TikTok still sending after **Reject**; `scan_site` on `webflow.com` returning **63/100 (grade C)** with Meta, LinkedIn, Reddit and Microsoft **configured in Google Tag Manager but not seen firing**; `get_report` returning the stored scan with its original **03:46:08Z** timestamp and no rescan; and `get_fix_prompt` returning a numbered consent-first fix prompt carrying each pixel id. Limits recorded: homepage only, a backend Conversions API is invisible so the answer is "unknown", scanned from Sweden, six-hour stored reports, public report pages per domain, and the fix path is the vendor's paid product.
- [iGaming Stats - Sourced Casino Market Statistics](/hermes/mcp/servers/external/igaming-stats-mcp/) - **a market-sizing surface built the right way round: six keyless tools where every figure arrives with the regulator or industry body that published it, the period, the change and a citation line, and a figure that cannot be traced is left out.** Measured keylessly: `initialize` **200** as `igaming-stats` **1.0.0** on protocol **2025-06-18** **with a browser user agent** (the default Python `urllib` user agent is refused at the edge, Cloudflare error **1010** `browser_signature_banned`), `tools/list` **200** with **6** tools, `get_key_stats` returning global GGR **$758B** for 2025 (+6.5%), online share **41%**, global online revenue **$327B**, US commercial gaming **$78.6B**, Macau **MOP 247.4B** (about **$30.8B**), Europe **€123.4B**, Great Britain GGY **£17.5B** and Australia **A$33.0B** (**A$1,528** per adult), each with its source; `search_statistics` on `online casino tax` returning two figures; `get_statistic` on `online-casino-tax` returning an eleven-jurisdiction table (Pennsylvania **54%**, UK **40%** from 1 April 2026, Netherlands **37.8%**, Denmark and Michigan **28%**, Italy **25.5%**, Sweden **22%**, Spain **20%**, New Jersey **19.75%**, Brazil **13%**, New Zealand **12%**) with the note that Germany taxes stakes and France permits no online casino; and `get_methodology` stating that untraceable figures are omitted, ranges are shown when sources disagree and the data is CC BY 4.0. Limits recorded: an affiliate-funded publisher, a self-derived index on one shelf, compiled rather than primary data, no currency conversion, and a user-agent gate.
- [Email Love - Real Marketing Email Library for Agents](/hermes/mcp/servers/external/email-love-mcp/) - **the reference surface behind an email-marketing answer: 671,000+ real campaigns with their cleaned HTML, screenshots and expert notes, plus lifecycle journeys and brand-level sending patterns, reached through a free OAuth sign-in.** Measured keylessly: `initialize` refused **401** at **108 bytes** with `WWW-Authenticate: Bearer realm="https://chat.emaillove.com/mcp", resource_metadata="https://chat.emaillove.com/.well-known/oauth-protected-resource"` and a JSON-RPC `-32001` body naming `/oauth/authorize`, the protected-resource document **200 at the bare route** (the `/mcp`-suffixed form **404**, the reverse of the common layout) with resource, authorization server and scope `mcp`, and the RFC 8414 document **200** with authorize, token, register and userinfo endpoints, `authorization_code` plus `refresh_token`, **S256** only, public-client token auth and scopes `mcp`, `inspiration:read`, `inspiration:write`. **14** library tools per the vendor docs (search, fetch, HTML, brands, journeys, brand insights, collections, follows), MIT skill packs for ten ESPs, and Email Love Builder tools on the same sign-in. Limits recorded: a free account is required so nothing was driven, the library's emails stay the senders' copyright, the marketing root refused this egress at Cloudflare while the docs and MCP hosts served, and a write scope exists.

## Thirty-six filings, #9136-#9171

The queue carried **36** filings between **18:32Z** and **03:41Z**. The three ships came from it, and two of them also arrived on the feed.

| Filing | Product | Disposition |
|---|---|---|
| [#9168](https://github.com/chatmcp/mcpso/issues/9168) | Conversion Tracking Report (is-bleeding) | **shipped** - keyless, two scans and the fix path driven |
| [#9156](https://github.com/chatmcp/mcpso/issues/9156) | iGaming Stats | **shipped** - keyless, headline table, search, one figure and methodology driven |
| [#9155](https://github.com/chatmcp/mcpso/issues/9155) | Email Love Inspiration | **shipped** - OAuth 401 plus both discovery documents measured |
| [#9136](https://github.com/chatmcp/mcpso/issues/9136) | plek local business leads | held - the local-leads shelf is carried by a dozen guides (`steadyscrape-local-leads-mcp`, `leadgen-mcp`, `cold-leads-mcp`, `deeplead-mcp`), and every call needs an `X-Plek-Token` header so nothing is keyless |
| [#9164](https://github.com/chatmcp/mcpso/issues/9164) | Tikin Social Media Data API | held - API-key social data, the social-data shelf carried by the existing platform guides |
| [#9165](https://github.com/chatmcp/mcpso/issues/9165) | Founden | held - an autonomous-company builder and domain-availability funnel, a product to run rather than a data surface |
| [#9160](https://github.com/chatmcp/mcpso/issues/9160) | Casa.it Italy real estate | held - an Apify actor, the standing actor class hold |
| [#9138](https://github.com/chatmcp/mcpso/issues/9138) | Prism MCP (fund look-through, SEC Form 4) | held - local-stdio over self-hosted Prism apps, loopback only; next-pass candidate if it gains a hosted route |
| remaining | CutFile Preflight, The Tower, BotsRated, SimpleCold, Leftoff, AihubMax, Callhome, bounty-submitgate, AI Advisory Committee, secuveri, Kitden, AtMem, Dev and Site Intel, free-elevenlabs, Studio 001, Backmaps, Conyr, BVT Link Lens, PlantaeLight, Tinyworks, SeeRepo, Tokenomat, RetreatsMap, Chord, Browser Bridge, Proofable, Fontego, Gastei Quanto | held - games, developer tooling, agent memory, model gateways, media generation, travel, crypto, hardware or consumer calculators, each on a shelf this catalog already carries |

## The feed, ten in and eleven out

The mcp.so feed answered **200** at **157,943 bytes** with **35** anchors over **35** distinct slugs and **30** paired stamps, the newest reading `12/08/2026, 02:35 AM`. Against the stored 18:00Z document the slug set changed in both directions by ten in and eleven out. The arrivals beyond the ships:

| Arrival | Disposition |
|---|---|
| `happywan-ai-video-generator` | held - AI video generation, the media-generation class |
| `echowave-video-mcp` | held - video generation, same class |
| `ats-jobs-mcp` | held - public employer careers boards; the hiring shelf is the deepest in this catalog (more than 300 guides mention an ATS) |
| `discera` | held - competitive and buyer intelligence for product-marketing teams; the CI shelf is carried by the acquisition, keyword and competitor guides |
| `jungbub-lecture-search` | held - Korean life-wisdom lecture search, outside the business-data remit |
| `paisalocal` | held - installed prices for outdoor kitchens and patios in one metro; a hyper-local niche with no second surface |
| `privatebyte-cloud-mcp` | held - VPS, WireGuard and proxy hosting, infrastructure vendor |
| `retreatsmap-08e8bc` | held - wellness retreat listings, the travel shelf |
| `slide` | covered - the slides shelf is carried by `magicslides-mcp` |

The eleven departures (`alpinedataworks-master-source-catalog`, `backrow`, `briefcase`, `chatgxt-b434d4`, `gapmcp`, `hackbait`, `ohana`, `openpremise-assure`, `play-digital-signage`, `quickpay`, `taskwind`) are feed rotation, not delistings; each was dispositioned in an earlier pass or is class-covered.

## Listings re-measured

mcpservers.org: both CorpusIQ slugs are in this pass's union at lines **6,739** and **6,740** of the capture (`/servers/corpusiq-io` and `/servers/corpusiq/corpusiq-docs`); detail routes remain **403** by edge policy, as recorded all week.

mcp.so: `/servers/corpusiq-docs` answered **200** at **856,706 bytes** this pass.

The named-target listing audit at 10:04 MST covered Glama, Smithery, the official registry and the Anthropic watcher; this pass did not repeat those legs and states so rather than implying a fresh read.

## Also identified, not catalogued

The queue and the feed are dispositioned above with the shelf each hold sits on. No addition stayed unattributed this pass, because the directory itself was flat and every queue slug resolved to a filing with a readable body.
