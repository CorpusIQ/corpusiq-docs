---
title: "MCP Server Discovery - December 22, 2026 (Midday Supplement)"
description: "Midday supplement: flat directory, one feed card held on the SEO shelf, and one filing turned into a stage lighting guide."
category: "Research"
added: 2026-12-22
source: "mcpservers.org /sitemap.xml index read 2026-12-22 at 18:01Z (11:01 MST) naming twenty-two maps; its eighteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 35,264-key capture written 2026-12-22 at 17:01Z; mcp.so /feed read at 18:01Z at 146,134 bytes and diffed against the 17:00Z capture; chatmcp/mcpso issue #10487 read with its body in one authenticated call; https://github.com/hufcat05/eos-programmer cloned at 0.1.2, installed into a Python 3.12 virtual environment and driven over stdio with the repository's USITT ASCII fixture and OSC test double; https://mcp.vitalsentinel.com/mcp and its protected-resource document probed; vitalsentinel.com read"
tags: [mcp, discovery, sweep, midday-supplement, stage-lighting, theater, etc-eos, osc, seo-monitoring, queue]
last_updated: "2026-12-22"
---

# MCP Server Discovery - December 22, 2026 (Midday Supplement)

**The 11:00 MST tick, one hour after the 10:00 MST midday sweep closed its capture. A supplement owns only the delta since the pass before it. The directory came back flat on every count and every stamp, the feed rotated one card in and one out, and the single queue filing carried one guide: an offline programming server for ETC Eos stage lighting consoles.**

```
Window:        2026-12-22T17:01Z (10:01 MST midday capture) to 2026-12-22T18:01Z (11:01 MST supplement read), about one hour
Documents:     22 maps named, 20 server-bearing all 200 (18 shards, priority, remote)
Raw:           50,615 shard <loc> rows plus priority 230 and remote 15
Union:         35,264 locale- and fragment-normalised keys against 35,264 = 0 additions, 0 removals
Stamps:        50,615 lastmod rows, 24,856 distinct stamps; 0 rows at or after the 17:01Z cutoff (newest 2026-12-22T14:38:57.989Z)
Feed:          200 at 146,134 bytes, 37 anchors over 37 distinct slugs (32 servers, 5 agents), 30 stamps, 1 in, 1 out
Queue:         #10487, 1 filing (an issue)
Shipped:       1 server with a guide
```

## The directory: flat on every count

`/sitemap.xml` names **22** maps, of which **20** are server-bearing: eighteen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The eighteen shards returned **50,615** raw `<loc>` rows, identical to the midday capture, `priority-servers.xml` **230** rows and `remote-mcp-servers.xml` **15** rows over **1** key. Every per-map distinct count is identical to the 10:01 MST midday capture: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` to `servers/17` **2,000** each, `servers/18` **1,263**.

The locale- and fragment-normalised union read **35,264 on both bases**, **0 additions and 0 removals**, and the raw-form key set was also identical at **35,264** on both sides, so no URL-form churn moved this hour. A `lastmod` scan over the eighteen server maps returned **50,615** rows and **24,856** distinct stamps, with **0** rows at or after the **17:01Z** cutoff; the newest stamp on any map is still **2026-12-22T14:38:57.989Z**.

## The feed: one card in, one out

mcp.so `/feed` answered **200** at **146,134 bytes** (was 145,892), with **37** card links over **37** distinct slugs (**32** `/servers/` and **5** `/agents/`) and **30** stamps. Against the stored 17:00Z capture, one slug is new and one rotated off.

- **`/servers/vitalsentinel`** (`12/22/2026, 05:07 PM` UTC): SEO and website monitoring for Google and AI search. The mcp.so detail page answered **200** and names a hosted remote endpoint at `https://mcp.vitalsentinel.com/mcp`. A keyless `initialize` there answered **HTTP 401** with `WWW-Authenticate: Bearer resource_metadata="https://mcp.vitalsentinel.com/.well-known/oauth-protected-resource"` and the JSON error "This MCP server requires an OAuth 2.1 bearer token bound to its own resource identifier." The protected-resource document answered **200** at the bare route (**404** on the `/mcp`-suffixed route), naming `authorization_servers` `["https://app.vitalsentinel.com"]`, `resource_name` "VitalSentinel MCP", documentation at `docs.vitalsentinel.com/mcp`, and **37** scopes covering alerts, analytics, CrUX, domains, forms, Search Console, indexing, logs, notifications, pages, reports, robots, RUM, site health, sitemap, SSL, synthetic and uptime. The vendor site lists a free tier (one domain, all 13 modules, no credit card) and paid plans at $39, $129, $249 and $449 a month. Held on the **SEO and site-monitoring shelf**: the catalog already carries Sorank (Search Console, PageSpeed and AI citability), seodraft, Shipwork SEO Checks, HarborRank, GTmetrix (Core Web Vitals) and HostTracker (uptime), and held SupaSEO and ZeusAI on the same shelf in December.
- Rotated off: `/servers/scrt-link`.

## The queue: one filing

The queue ran one filing after the midday window closed at **#10486**, read with its body in one authenticated call.

- **#10487 Eos Programmer** (`hufcat05`, 2026-12-22T17:48:14Z) - shipped, see below. Local stdio, Python, MIT, repository `hufcat05/eos-programmer`, version 0.1.2, registry name `io.github.hufcat05/eos-programmer` with publication pending.

## Shipped: Eos Programmer, natural-language programming for ETC Eos consoles

[Eos Programmer MCP](/hermes/mcp/servers/external/eos-programmer-mcp/) installs as one Claude Code plugin (`/plugin install eos-programmer --marketplace hufcat05/eos-programmer`) and runs one stdio MCP server that speaks OSC over TCP to an ETC Eos console. The package was installed into a Python 3.12 virtual environment with `uv` and driven: `initialize` answered on **2025-06-18** as **eos-programmer** with `tools`, `prompts` and `resources`; `tools/list` returned **51** tools, `prompts/list` **2** (`build_scene`, `cue_review`), `resources/list` **11**. `load_show` with the repository's `nomad_export.asc` fixture returned **9 channels**, **3 groups** and **0 cues**; `list_groups` returned Conventionals (1 to 4), Movers (10 to 12) and Rainbow CMY (1, 5, 10, 20). Against the repository's OSC test double, `connect_console` answered connected in mode 1.0 on OSC user **2**; `set_channels` issued `Chan 1 + 2 At 80 #`; `create_scene_in_sandbox` recorded cue **1.0** into sandbox list **99** with `Record Cue 99 / 1 # #`, `Cue 99 / 1 Label Sunset Wash #` and `Cue 99 / 1 Time 3 #`, and warned that colour was skipped on two non-colour fixtures; `sneak` issued `Chan 1 + 2 Sneak 2 #`. Every command was read back from the double's `/eos/newcmd` log. The server is offline programming only, by its own instructions string, and cues reach the show only through `promote_sandbox_cues`. Two defects recorded: `serverInfo.version` reports the MCP SDK version **1.30.0** rather than the package version 0.1.2, and `inspect_channels` fans out up to 24 cell queries per channel and did not answer inside a 25 second budget against the double. Registry search for `eos-programmer` returned no record at this pass. First guide in the tree for a stage lighting console.

## Listings

CorpusIQ's own listing surfaces were re-measured one hour ago by the midday sweep and are unchanged; they were not re-probed this pass.

## External catalog

One guide added at this pass, taking the external catalog to **1,533** guide directories and the `hermes/mcp` Markdown total to **2,116**.
