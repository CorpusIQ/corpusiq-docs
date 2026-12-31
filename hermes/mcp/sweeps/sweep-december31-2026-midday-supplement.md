---
title: "MCP Server Discovery - December 31, 2026 (Midday Supplement)"
description: "Midday supplement: all 24 sitemaps byte-identical, the feed unchanged, and one queue filing shipped as an interactive-slide guide."
category: "Research"
added: 2026-12-31
source: "mcpservers.org /sitemap.xml index read 2026-12-31 at 18:01Z (11:00 MST) naming 24 maps; all 24 maps read the same minute and compared byte-for-byte (cmp) against the capture written 2026-12-31 at 17:04Z; mcp.so /feed read at the same hour at 131,218 bytes and compared card-for-card against the 17:04Z capture; chatmcp/mcpso issues #11134-#11136 read with bodies in one authenticated call; POST https://www.niori.app/api/mcp/try and /api/mcp initialized and driven keylessly 2026-12-31 18:05Z to 18:25Z (initialize, tools/list on both endpoints, five syntax guides, createPresentation, addSlides, replaceSlide, readDeck, readSlide, four refusals); niori.app, /mcp, /pricing and /llms.txt read the same hour; official registry app.niori/try and app.niori/niori 1.0.0 read the same hour"
tags: [mcp, discovery, sweep, midday-supplement, presentations, slides, react, directory-flat, queue]
last_updated: "2026-12-31"
---

# MCP Server Discovery - December 31, 2026 (Midday Supplement)

**The 11:00 MST tick, one hour after the 10:00 MST midday sweep closed its capture. A supplement owns only the delta since the pass before it. All 24 sitemaps came back byte-identical, the feed came back with the same 37 slugs, and the queue grew by three filings. One of those filings is the guide: Niori, a keyless server that writes each slide as a React component on a 1280x720 canvas and hands back a 7-day share link.**

```
Window:        2026-12-31T17:04Z (10:00 MST midday read) to 2026-12-31T18:01Z (11:00 MST supplement read), about 57 minutes
Documents:     24 maps named, 22 server-bearing all 200 (20 shards, priority, remote)
Raw:           20 shards 56,164 raw <loc> rows plus priority 261 and remote 15
Union:         39,986 keys against 39,986 = 0 additions, 0 removals (byte-identical files)
Stamps:        52,570 lastmod rows, 37,626 distinct stamps; 0 rows at or after the 17:04Z cutoff (newest 2026-12-31T16:28:11.000Z)
Feed:          200 at 131,218 bytes, 37 anchors over 37 distinct slugs (36 servers, 1 agent), 30 stamps, 0 in, 0 out
Queue:         #11134-#11136, 3 filings
Shipped:       1 server with a guide
```

## The directory: all 24 maps byte-identical

`/sitemap.xml` still names **24** maps: twenty numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml`. All **22** server-bearing maps answered **200**, and the index plus all **24** maps came back **byte-identical** (`cmp`) to the 17:04Z capture the midday sweep wrote: 25 of 25 files compared, 25 identical.

The twenty shards hold **56,164** raw `<loc>` rows, `priority-servers.xml` **261** rows over **34** keys, `remote-mcp-servers.xml` **15** rows over **15** keys. Every per-map distinct count is the midday figure: `servers/1` **1,986**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` **1,999**, `servers/7` to `servers/19` **2,000** each, `servers/20` **1,993**. The locale- and fragment-normalised union reads **39,986 on both bases**: **0 additions and 0 removals**.

A `lastmod` scan over the server maps returns **52,570** rows and **37,626** distinct stamps with **0** rows at or after the **17:04Z** cutoff. The newest stamp on any map is **2026-12-31T16:28:11.000Z**, from the midday window the previous pass already counted.

## The feed: the same 37 slugs, one relative-time word moved

mcp.so `/feed` answered **200** at **131,218 bytes**, the same byte count as the stored 17:04Z capture. The **37** anchors over **37** distinct slugs (**36** `/servers/`, **1** `/agents/`) and **30** paired slug-and-stamp tuples are **identical** to the midday capture: **0 in, 0 out**. The two documents differ in **53 bytes** and every one of them is the relative-time text under a card ("Submitted 8 hours ago" against "Submitted 9 hours ago" on the 09:20 AM card): a render artifact, not a listing change.

## The queue: three filings, one shipped

The queue ran **#11134** to **#11136**, **3** filings. The midday pass owned up to #11133.

- **#11135 Niori** (`ilakli`, 2026-12-31T17:25:20Z) - shipped, see below.

**Held, with the shelf named.**

- **#11134 Viva La Tax** (`jahabeebs`, 2026-12-31T17:16:02Z): `POST https://vivalatax.com/api/mcp` answered **401** with `{"jsonrpc":"2.0","id":null,"error":{"code":-32000,"message":"Use a valid Viva La Tax API key."}}`, no `WWW-Authenticate` header, and both protected-resource routes (`/.well-known/oauth-protected-resource` and the `/api/mcp` suffix) answered **404**; the official registry search for `vivalatax` returned **0** records. The filing claims **8** read-only tools (`list_tax_capabilities`, `calculate_tax_workpaper`, `compare_tax_scenarios`, `optimize_tax_strategy`, `simulate_multi_year_tax_plan`, `verify_draft_return`, `verify_draft_returns_batch`, `get_filing_guide`), a free sandbox of 500 credits a month and a TypeScript SDK, and the vendor page says it is "not an IRS-authorized e-file provider" with "experimental" results. The US tax calculation shelf is carried by After All Taxes (keyless take-home pay with every tax on its own line) and AI2Fin Tax (rates for 50+ countries); Terminal Tax, TaxHoss, FinMath, ChinaTaxCalc and CaiXiaoYun were each held on the same shelf.
- **#11136 LiveAPISec MCP** (`essmos`, 2026-12-31T17:55:58Z): `POST https://api.liveapisec.com/mcp` answered **401** `application/problem+json` `{"type":"about:blank","title":"Unauthorized","status":401,"detail":"missing Bearer token"}` with no `WWW-Authenticate`, and both protected-resource routes answered **404** `{"detail":"Not Found"}`. The registry holds `io.github.LiveApiSec/liveapisec-mcp` **0.1.1** (repository `github.com/LiveApiSec/liveapisec-mcp`, PyPI package `liveapisec-mcp` 0.1.1 stdio, remote `streamable-http` at the same URL). The filing claims **12** tools (projects, scans, findings, CI verdict, compliance mapping for PCI DSS, SOC 2, ISO 27001, GDPR and NIS2, certificates), read-only by default with write tools behind `LIVEAPISEC_MCP_ALLOW_WRITES=true`. The security-scanning shelf is carried by MCPscan, shieldly-io, Threat Modeling and Security Scanning MCP, Averta security, Wardori, Vulnpocalypse, spec72 and shipready-metrics.

## Shipped: Niori, a slide that is a React component

[Niori MCP](/hermes/mcp/servers/external/niori-mcp/) answered `initialize` **200** keylessly on `https://www.niori.app/api/mcp/try` over `text/event-stream` with no session id and no `WWW-Authenticate`, as **niori-try** **1.0.0** on protocol **2025-06-18**. The same call to `https://www.niori.app/api/mcp` answered **200** as **niori** **1.0.0** and `tools/list` returned **24** tools with no token. The signed-in endpoint `/api/mcp/connect` answered **401** with `WWW-Authenticate: Bearer error="invalid_token" ... resource_metadata="https://www.niori.app/.well-known/oauth-protected-resource/api/mcp/connect", scope="presentations"`; the protected-resource document and the authorization-server document both answered **200** (PKCE S256, `token_endpoint_auth_methods_supported: ["none"]`).

**The try endpoint: 8 tools.** `getSlideGuide` (15,003 characters, 8 palettes, 10 layouts, the `Frame` component), `getChartSyntax` (5,665), `getMediaSyntax` (2,472), `getMathSyntax` (6,335), `getDiagramSyntax` (11,497), `createPresentation`, `addSlides`, `replaceSlide`.

**Measured.** `createPresentation` titled "Niori probe deck" with one slide returned a share link `https://www.niori.app/shared/iQfTzx6gsL0Pk-Va9uH68`, `Works until: 7 Jan 2027. Signing in on that page keeps a copy for good.` and an edit key prefixed `nioe_`. `addSlides` with that key returned `Added 1. It has 2 slides now`; `replaceSlide` on slide 0 returned `Replaced slide 1`; `replaceSlide` with `slideId: 9` returned `isError: true` `There is no slideId 9: this presentation has slides 0 to 1.`; `addSlides` with a made-up edit key returned `isError: true` `That edit key opens nothing: it is mistyped, or the link expired.`; `createPresentation` with 5 slides returned `isError: true` `Input validation error: Invalid arguments for tool createPresentation: slides: Too big: expected array to have <=4 items`. The share link answered **200** at **25,276 bytes** of HTML (slides render in iframes, so the page HTML has no slide text).

**Read-back.** On the connected endpoint, `readDeck` with `{"link": "<share url>"}` returned **2,125** characters of markdown: frontmatter `title: "Niori probe deck"`, `slides: 2`, `source: anonymous-share`, `present_url`, `json_url` and `expires_at: 2027-01-07T18:02:03.476Z`, then one fenced JSX block per slide. `readSlide` with `link` and `slideId: 0` returned slide 1 of 2 with its JSX and `Version: 9cc4b5c2a8317dd8`, plus the rule that a write sends that hash as `baseVersion`. A wrong argument name returned `isError: true` `Input validation error: Invalid arguments for tool readDeck: link: Invalid input: expected string, received undefined`. Calling `readDeck` on `/api/mcp/try` returned JSON-RPC `-32602` `Tool readDeck not found`: the try endpoint exposes 8 tools, the connected one 24.

**The connected endpoint: 24 tools.** `readDeck` and `readSlide` are public (`readOnlyHint: true`); the account tools cover `listMyDecks`, `createDeck`, `insertSlideCode`, `createNewSlides`, `updateSlideNotes`, `updateSlideTargetDuration`, `updatePresentationTitle`, `deleteSlides`, comments (`listComments`, `addComments`, `replyToComments`) and the brand kit (`getBrand`, `startBrandUpload`, `updateBrandImage`, `removeBrandImage`, `removeBrandFont`, `updateBrandNotes`). `listMyDecks` with no token answered **200** `isError: true` `Listing decks needs a personal token. Create one at https://www.niori.app/profile and send it as an "Authorization: Bearer ***" header.`

**Pricing and limits.** Pricing page: Free **$0** with 20 messages to start and no card, Plus **$10** a month with 150 messages, Pro **$20** a month with 450 messages; a message is one thing you ask Niori in chat and hand edits, presenting and sharing do not use them. The vendor FAQ states that MCP tool calls do not use the AI message allowance. Anonymous decks are capped at **20** slides, in calls of up to **4**, each slide's code up to **40,000** characters, and the share link expires after **7** days. The vendor's `/llms.txt` documents `/api/decks/{id}.md`, `/api/decks/{id}` and owner agent links at `/a/{token}`, which include speaker notes that a public share link leaves out.

**Registry.** `app.niori/try` **1.0.0** (remote `https://www.niori.app/api/mcp/try`) and `app.niori/niori` **1.0.0** (remote `https://www.niori.app/api/mcp/connect`), both isLatest at read, no repository listed.

## The shelf reading

The presentation shelf had one guide, `magicslides-mcp` (hosted connector, 70+ templates, PPTX and PDF export), and the December 24 evening pass held an AI presentation maker named Slide on it as covered. Niori is not a template filler: it is a runtime where each slide's source is a React component, with live charts, math through KaTeX, diagrams through `DiagramRenderer` and interactivity through React hooks. No guide in the tree treats a slide as executable code or reads a deck link back as markdown. First interactive-slide server in the catalog.

## Limitations

- Anonymous decks expire after **7** days and the link is public to anyone who holds it; keeping a copy needs a sign-in on the page.
- The anonymous endpoint caps a deck at **20** slides and 4 slides per call.
- `readDeck` and `readSlide` exist only on `/api/mcp` (24 tools); the try endpoint answers `Tool readDeck not found` for them.
- With no token, the connected endpoint lists all 24 tools but the account tools answer `isError` with the personal-token message.
- The connected endpoint can delete slides and change brand images and notes; slide writes carry `baseVersion` conflict checks, which is the guard against clobbering a teammate's edit.
- No public server repository; both registry records list no repository.

## Related guides

- [Niori MCP - Interactive Slides Written as React Code](/hermes/mcp/servers/external/niori-mcp/)
- [MagicSlides MCP - Presentation Generation](/hermes/mcp/servers/external/magicslides-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [All sweep reports](/hermes/mcp/sweeps/)
