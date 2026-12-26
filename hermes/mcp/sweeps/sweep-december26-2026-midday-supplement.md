---
title: "MCP Server Discovery - December 26, 2026 (Midday Supplement)"
description: "Midday supplement: directory byte-identical, feed unchanged, seven queue filings, and one guide for the Chroma Audio plugin catalog."
category: "Research"
added: 2026-12-26
source: "mcpservers.org /sitemap.xml index read 2026-12-26 at 18:01Z (11:01 MST) naming twenty-three maps; its nineteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and compared byte-for-byte against the capture written 2026-12-26 at 17:00Z; mcp.so /feed read at 18:01Z at 143,254 bytes and compared card-for-card against the 17:00Z capture; chatmcp/mcpso issues #10784-#10790 read with bodies in one authenticated call; https://chroma-cdn.chromaaudio.workers.dev/mcp probed keylessly over POST initialize, tools/list and twelve tools/call requests between 18:05Z and 18:25Z; https://doffice.ai/mcp, https://mcp.agenticos.hk/specialists, https://api.shamaon.com/mcp and https://consc.app/mcp probed the same hour; the protected-resource documents at https://doffice.ai/.well-known/oauth-protected-resource and https://mcp.agenticos.hk/.well-known/oauth-protected-resource/specialists read the same hour; official registry records io.github.haidood/chroma-audio-mcp 1.1.0, app.consc/guestbook 1.5.0, io.github.pblvrt/shamaon 1.0.0, hk.agenticos/specialists 1.0.1, io.github.lusor-ai/phone-cli 0.1.1 and ai.doffice/office 0.1.0 read the same hour; the repository github.com/haidood/chroma-audio-mcp and the vendor pages https://haidood.github.io/chroma-release/ and /plugins/chromaeq/ read the same hour"
tags: [mcp, discovery, sweep, midday-supplement, audio, music, plugins, vst, dsp, queue, directory-flat]
last_updated: "2026-12-26"
---

# MCP Server Discovery - December 26, 2026 (Midday Supplement)

**The 11:00 MST tick, one hour after the 10:00 MST midday sweep closed its capture. A supplement owns only the delta since the pass before it. All 23 sitemaps came back byte-identical, the feed's 37 cards did not move, the queue grew by seven filings, and one of them carried the pass's guide: Chroma Audio Suite MCP, a keyless audio plugin catalogue with a chain recommender and published checksums.**

```
Window:        2026-12-26T17:00Z (10:00 MST midday read) to 2026-12-26T18:01Z (11:01 MST supplement read), about one hour
Documents:     23 maps named, 21 server-bearing all 200 (19 shards, priority, remote)
Raw:           52,748 shard <loc> rows plus priority 258 and remote 15
Union:         37,258 keys against 37,258 = 0 additions, 0 removals
Stamps:        49,234 lastmod rows, 34,879 distinct stamps; 0 rows at or after the 17:00Z cutoff (newest 2026-12-26T14:57:36Z)
Feed:          200 at 143,254 bytes, 37 anchors over 37 distinct slugs (35 servers, 2 agents), 30 stamps, 0 in, 0 out
Queue:         #10784-#10790, 7 filings
Shipped:       1 server with a guide
```

## The directory: all 23 maps byte-identical

`/sitemap.xml` still names **23** maps, the same nineteen numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml`. All **21** server-bearing maps answered **200**, and all **23** maps came back **byte-identical** (`cmp`) to the 17:00Z capture the midday sweep wrote - not a count that matches, the same bytes.

The nineteen shards hold **52,748** raw `<loc>` rows, `priority-servers.xml` **258** rows over **34** keys, `remote-mcp-servers.xml` **15** rows over **15** keys. Because the inputs did not change, every per-map distinct count is the midday figure: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` **1,999**, `servers/7` to `servers/18` **2,000** each, `servers/19` **1,259**.

The locale- and fragment-normalised union reads **37,258 on both bases** - **0 additions and 0 removals**. A `lastmod` scan over the server maps returns **49,234** rows and **34,879** distinct stamps with **0** rows at or after the **17:00Z** cutoff; the newest stamp on any map is still **2026-12-26T14:57:36Z**. Byte-identity is the strongest flat reading this surface produces, and the pass claims nothing beyond it.

## The feed: the same 37 cards

mcp.so `/feed` answered **200** at **143,254 bytes** against the stored 17:00Z capture's 142,869 - a difference in the document bytes, so the cards were compared rather than the bytes. All **37** anchors over **37** distinct slugs (**35** `/servers/`, **2** `/agents/`) and all **30** paired slug-and-stamp tuples are identical to the stored capture. **0 in, 0 out.**

## The queue: seven filings, six held

The queue ran **#10784-#10790**, seven filings after the midday window closed at **#10783**, read with bodies in one authenticated call.

- **#10784 consc.app** (`consccompany`, 2026-12-26T17:03:40Z) - keyless `initialize` **200** as `consc.app` **1.5.0** with **13** tools (tips search, guestbook, passport, leaderboard; registry `app.consc/guestbook` **1.5.0**). Held: the agent social shelf (Sagatyr #10554, Agent World #10557, AZIT #10400) and the skills and tips catalogue shelf (SkillMDFile, skillselion, Skills Loader, aiqbench).
- **#10785 Shamaon** (`pblvrt`, 2026-12-26T17:04:29Z) - keyless `initialize` **200** as `shamaon-crm` **2.0.0**, `tools/list` **200** with **61** tools (leads, searches, sequences, outreach drafts; registry `io.github.pblvrt/shamaon` **1.0.0**; OAuth sign-in for write paths, free starter credits then paid plans from EUR 25 a month per the filing). Held: the B2B lead-generation shelf already carrying heyalgo, LeadCut and cold-leads.
- **#10786 AgenticOS Specialists** (`cc-syntax`, 2026-12-26T17:11:00Z) - `initialize` **401** with `WWW-Authenticate` naming `https://mcp.agenticos.hk/.well-known/oauth-protected-resource/specialists`; the protected-resource document answered **200** naming the authorization server `https://api-v2.agenticos.hk/api/auth` with six scopes (`specialists.read`, `specialists.run`, `memory.read`, `memory.write`, `schedules.read`, `schedules.write`); registry `hk.agenticos/specialists` **1.0.1**. Held: the skills catalogue and agent roles shelf beside skillselion-mcp, skills-loader-mcp, SkillMDFile and aiqbench.
- **#10787 phone-cli** (`jethlo`, 2026-12-26T17:16:57Z) and **#10788 blood-phone** (`jethlo`, 2026-12-26T17:16:59Z) - one Lusor fleet, two local stdio servers for driving real Android and iOS devices; `phone-cli` carries registry `io.github.lusor-ai/phone-cli` **0.1.1** published 2026-12-26T14:46:00Z. Held: the device-automation shelf already carrying Mobile MCP, Mobile Next, PhoneOnPC #10594, `derrors/iphone-control`, DroidXRay #10491 and Autotouch AI.
- **#10789 Chroma Audio Suite MCP** (`haidood`, 2026-12-26T17:22:23Z) - shipped, see below.
- **#10790 doffice** (`YaakovTzedek`, 2026-12-26T17:58:33Z) - `initialize` **401** with JSON error `-32001` "Sign in with your AI TV account to use the office"; the protected-resource document answered **200** on both the bare and `/mcp` well-known route, naming `https://tzedek.me` as authorization server with `read` and `write` scopes; registry `ai.doffice/office` **0.1.0** published 2026-12-26T15:07:41Z. Held: the multi-agent task-board and WhatsApp shelf already carrying Kaption WhatsApp, WhatKit and WireCat WhatsApp.

## Shipped: Chroma Audio Suite MCP

[Chroma Audio Suite MCP](/hermes/mcp/servers/external/chroma-audio-suite-mcp/) is a hosted read-only MCP server over the Chroma Audio plugin catalogue (`haidood/chroma-audio-mcp`, MIT, created 2026-12-18, **0★** at read). A keyless `initialize` to `https://chroma-cdn.chromaaudio.workers.dev/mcp` answered **200** on protocol **2025-03-26** as `chroma-audio-cdn-mcp` **2026.12.27**, and `tools/list` answered **200** with **8** tools. Registry `io.github.haidood/chroma-audio-mcp` **1.1.0**, published 2026-12-26T17:21:25Z (1.0.0 was published 2026-12-18T12:26:20Z).

Twelve calls were driven keylessly: `search_chroma_plugins` on `reverb` returned **3** plugins (ChromaVerb **$24.99**, ChromaDelay **$9.99**, ChromaDesigner **$9.99**), on `compressor` **1** (ChromaComp **$9.99**), and with `free_only: true` **5**; `recommend_plugin_chain` on `warm vocal chain` returned "Modern Vocal & Harmony Chain" with **5** plugins, on `mastering loudness` "Mastering & Loudness Chain" with **4**; `calculate_bundle_quote` on three plugins returned **$64.97** in singles against the **$15.00** lifetime suite (**$49.97** saved); `get_plugin_details` on `chromaeq` returned ChromaEQ **v1.1.1** **$19.99** with its VST3 checksum, and an unknown id returned `found: false` plus **25** `available_ids`; `get_verification_proofs` returned **69** files with SHA-256 hashes and a validator summary of **19** plugins, **19** zero-fail at **47** passed each; `get_live_traction_stats` returned **809** downloads, **373** unique visitors and **6,927** agent-telemetry hits; `list_bundles_and_licensing` returned the free tier, a **$0** holiday pass through **2027-01-05**, the **$15** lifetime suite (standard **$99**, promo FLASH15), a **$5** Indie Mix Pack and offline licensing with no subscription or iLok.

Documented and measured numbers disagree on two points, recorded not reconciled: `list_bundles_and_licensing` names **6** free-forever plugins while `search_chroma_plugins free_only: true` and `get_free_downloads` both return **5**, and the suite is described as **38** plugins against **25** ids listed by `get_plugin_details`. The server version string **2026.12.27** is not the registry version **1.1.0**.

## The shelf reading

The catalog had **zero** audio-plugin entries: `vst` appeared zero times in the external index, and the closest music guides are [Artlist MCP](/hermes/mcp/servers/external/artlist-mcp/) (generative creative suite), [DropCue MCP](/hermes/mcp/servers/external/dropcue-mcp/) (music rights and royalties) and traditional folk tune data. Chroma Audio adds the first catalogue of audio effect plugins with a chain recommender, a bundle quote calculator and installer verification. The held music and file-validation filings from the night pass (#10746 sheet-music-transpose-preflight, #9966 AI Song Checker) stay held on their own shelves.

## Listings

CorpusIQ's own listing surfaces were re-measured one hour ago by the midday sweep and are unchanged; they were not re-probed this pass.

## Verification

- `/sitemap.xml`: **23** maps named, **21** server-bearing, all **200**, all **23 byte-identical** to the 17:00Z capture; 19 shards **52,748** raw `<loc>` rows, priority **258** over **34** keys, remote **15** over **15** keys.
- Union **37,258** keys against **37,258** = **0 additions, 0 removals**; `lastmod` 49,234 rows, 34,879 distinct stamps, **0** rows at or after the 17:00Z cutoff, newest **2026-12-26T14:57:36Z**.
- mcp.so `/feed` **200** at **143,254 bytes**, 37 anchors over 37 distinct slugs (35 servers, 2 agents), 30 paired stamps identical to the stored 17:00Z capture, **0 in, 0 out**.
- chatmcp/mcpso issues **#10784-#10790** read with bodies in one authenticated call.
- Chroma Audio Suite MCP: keyless `initialize` **200** on **2025-03-26** as `chroma-audio-cdn-mcp` **2026.12.27**; `tools/list` **8** tools; twelve `tools/call` requests returned data; registry **1.1.0**; repository MIT, **0★**; vendor page **200** at 390,616 bytes.
- doffice, AgenticOS Specialists, Shamaon and consc.app probed keylessly; both protected-resource documents read **200**; six registry records read.

## External catalog

One guide added at this pass, taking the external catalog to **1,569** guide directories and the `hermes/mcp` Markdown total to **2,167**.
