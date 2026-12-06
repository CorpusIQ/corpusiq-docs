---
title: "MCP Server Discovery - December 6, 2026 (Night)"
description: "Night sweep: a flat directory with one key gone, 69 re-stamps none of them new, two feed arrivals, and two guides for room surfaces."
category: "Research"
added: 2026-12-06
source: "mcpservers.org /sitemap.xml and its fourteen server-bearing maps read 2026-12-06 at 10:00Z, plus priority-servers and remote-mcp-servers; the mcp.so /feed, homepage and /new read the same hour; POST initialize on joinbackrow.com/api/mcp and mcp.playsignage.com; the vendor documents at joinbackrow.com/backrow-for-ai.md and playsignage.com/support/ai-connectors, and both OAuth discovery chains"
tags: [mcp, discovery, sweep, night]
last_updated: "2026-12-06"
---

# MCP Server Discovery - December 6, 2026 (Night)

**The 03:00 MST tick, about six hours after the evening pass closed its capture at 04:00Z. The directory was flat: no product entered, one key left, and all 69 stamped entries above the cutoff are updates to listings that were already in the union. The two arrivals were in the feed, and both are tools a room runs on - one fills the room with slides and questions, the other fills a screen on the wall.**

```
Window:        2026-12-06T03:04:06Z to 10:00Z, about seven hours
Canonical:     18 maps named, 14 server maps read plus priority and remote, all 200
Shards:        41,635 raw <loc> across the fourteen numbered maps
Priority:      240 raw over 34 keys;  remote: 15 raw over 1 key
Union:         27,169 to 27,168, 0 additions and 1 removal
Stamps:        16,810 distinct lastmod stamps, 69 entries at or after the cutoff over 46 keys
New keys:      0 of those 46 is absent from the baseline
Feed:          200 at 159,221 bytes, 37 anchors, 37 distinct slugs, 30 stamps
Turnover:      2 slugs in, 2 slugs out
Shipped:       2 servers with guides
```

## A flat directory, and the one removal is absence rather than a delisting

Every one of the fourteen numbered shards answered **200** and returned **41,635** raw `<loc>` entries against **41,456** at the evening read, a rise of **179** that is composition rather than publication: shard `servers/3` served **46** more entries and `servers/9` **150** more over unchanged key sets, while `servers/4` fell **13** and `servers/8` **18**, and the per-map counts are `4,132 / 2,510 / 2,993 / 3,166 / 3,300 / 2,879 / 5,837 / 2,785 / 2,699 / 2,601 / 2,521 / 2,435 / 2,392 / 1,385`. The locale-stripped key set moved **27,169 to 27,168**: **zero additions and exactly one removal**.

The removal is `/servers/salesmartmabros/sinapsi-mcp`. It is in the evening baseline and in none of the fourteen maps on this read; its detail route answers **403** under the edge policy that has refused every mcpservers.org detail page since November 4, and mcp.so answers **404** for the slug. Nothing here distinguishes a publisher delisting from an index change, so it is recorded as absent from the index, not as removed by its author.

**69** loc entries carry a `lastmod` at or after the **2026-12-06T03:04:06Z** cutoff and collapse to **46** distinct keys, and not one of the 46 is missing from the baseline: this window published no product at all, it re-stamped 46 listings it already served. Two of the 46 carry a guide here - [`schemagate`](/hermes/mcp/servers/external/schemagate-mcp/) and [`openhire`](/hermes/mcp/servers/external/openhire-mcp/) - and the rest are updates to listings the union already held, a third of them documentation shapes rather than servers (`github-com-...-blob-main-...-docs-mcp-md`, `github-com-...-tree-main-mcp-yaml`, `openplacerules.github.io`) and a handful recognizable as products this catalog knows by name: `heygen-com/hyperframes`, `nhost/nhost`, `oomol-lab/open-connector`, `slatebox/slatebox`, `m-pineapple/hubspot-auditor` and `dreamworkhq/mcp`. The newest stamp on the whole surface is **2026-12-06T08:22:34Z**, ninety-seven minutes before this read, so the sitemap is live rather than stale.

## The feed moved two cards, and both are room surfaces

The feed answered **200 at 159,221 bytes** with **37** anchors over **37** distinct slugs and **30** stamped cards. Two slugs arrived - **Backrow**, created **2026-12-06T07:28:28Z**, and **Play Digital Signage**, created **2026-12-06T07:35:57Z** - and two left the rotating window: **Mastros**, which the December 5 midday pass shipped, and **slim-works**, which that pass held. A card leaving the window is not a delisting and neither is recorded as one.

Both arrivals are verified and featured in the listing's own flags, both are remote (`isRemote: true`), and both answered a keyless `initialize` with an OAuth challenge rather than a tool list, so both guides below rest on the vendor's own documentation plus the measured handshake.

## The two guides

- [Backrow - Live Presentations With Polls, Quizzes and Results](/hermes/mcp/servers/external/backrow-mcp/) - **the first presentation surface here that is also the room: 126 documented tools that write 1920x1080 HTML slides in the organization's house style, build the polls, word clouds, quizzes and sign-up forms, preview them with sample results, prepare the session with its join link and QR code, drive the talk, and then read the results back per session, across sessions and as an export.** Measured: `POST https://joinbackrow.com/api/mcp` answered **401** with `WWW-Authenticate: Bearer resource_metadata="https://joinbackrow.com/.well-known/oauth-protected-resource"`, `error="invalid_token"` and a body reading `Sign in to Backrow first`; the connector's own agent-facing document at `backrow-for-ai.md` answered **200** at 231,100 bytes and carries all **126** tools with parameter schemas, defaults and a `changes data` marker, which is why the tool list is claimed where the schemas are not for the other arrival. Pricing is the publisher's: 3 free credits once per organization, then 1 credit per live session up to 200 phones, 3 up to 1,000 and 20 up to 5,000, packs at **€7 / €60 / €250**, and a per-user subscription at **€20 a month billed yearly or €35 month to month**. Limits recorded: nothing was authenticated or driven, sign-in is Google (SAML SSO stated as not available yet), Backrow sends no email of its own, and a real session costs a credit whether three phones or two hundred answer.
- [Play Digital Signage MCP - Screens, Playlists and Publishing](/hermes/mcp/servers/external/play-digital-signage-mcp/) - **the first digital-signage surface in this catalog, and the first entry whose subject is a physical screen: read every screen's online state, take a screenshot of what one is showing now or up to 10 in a group, read its player log, reboot or restart it or turn the display off, pair a new screen by its 6-character code, build playlists and slides, schedule them by day and date, and publish to a screen or a group after a preview and an explicit confirmation.** Measured: `initialize` on `https://mcp.playsignage.com` answered **401** with a challenge naming `resource_metadata="https://mcp.playsignage.com/.well-known/oauth-protected-resource"` and the scopes `mcp:read mcp:write mcp:publish mcp:billing`; the protected-resource document answered **200** naming `login.playsignage.com` as the authorization server, and that server's document answered **200** with authorization code and refresh grants, PKCE `S256` only, dynamic registration, `token_endpoint_auth_methods_supported: ["none"]` and `offline_access`, so the whole flow is buildable from the two documents. The capability table is the vendor's support page: a role-bounded portal in chat, four consent switches (see, draft, publish, billing) ticked by default, one team per connection and a sign-in kept for 90 days. Limits recorded: no tool schema is published (the listing's `tools` array is empty and the endpoint refuses enumeration without a token), nothing was authenticated, and no connector price beyond "works on every plan" was stated.

## Held, named

Neither arrival needed a hold decision - both are new classes with a document behind them. The holds worth recording are inside the re-stamp set, and they are not holds on arrivals: the 44 uncatalogued keys above the cutoff are updates to listings the union already carried, so the pass makes no new class decision about any of them. The documentation-shape slugs (`github-com-...-blob-main-...` and `-tree-main-...` paths indexed as servers) are pages about products rather than tool surfaces, which is why they were not entered when they first appeared and are not entered now.

## Listing surfaces

The homepage answered **200 at 308,224 bytes** with no slug cards in the served HTML, and `/new` answered **404** as it has since early December. The mcpservers.org sitemaps answered **200** throughout and its detail pages remain behind the **403** edge policy, so the guide content above comes from the vendors' own endpoints and documents rather than from detail pages.

## Limits recorded

- **The two guides' publishers' numbers are labelled.** Backrow's tool list, prices and the SAML and email statements are the vendor's agent document; Play's capability table, consent switches and 90-day sign-in are the vendor's support page.
- **Nothing was authenticated.** Both endpoints refuse `initialize` with OAuth, and no vendor account was created, so the measured facts are the 401s and the two discovery chains, not a driven call.
- **Nothing was installed.** Neither arrival needs a local install; both are hosted remote servers.
- **The re-stamp window carried no product.** 69 stamped entries over 46 keys with zero new to the baseline is the arithmetic, and a count of additions without that set difference would have read the same window as 46 arrivals.
