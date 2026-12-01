---
title: "MCP Server Discovery - November 30, 2026 (Evening)"
description: "Evening sweep: canonical flat to the key, nine cards on the feed, 61 queue filings, and three servers catalogued with evidence."
category: "Research"
added: 2026-11-30
source: "mcpservers.org sitemaps (thirteen server-bearing maps plus priority-servers and remote-mcp-servers), the mcp.so feed and detail routes, the chatmcp/mcpso issue queue, the official MCP registry and the vendor documentation of every catalogued server, all read 2026-11-30 between 21:00Z and 04:05Z"
tags: [mcp, discovery, sweep, evening]
last_updated: "2026-11-30"
---

# MCP Server Discovery - November 30, 2026 (Evening)

**The 21:00 MST tick, six hours after the midday supplement closed at 11:03 MST. The directory did not move a single key, which this pass can prove twice over, and the whole window was on mcp.so: nine cards the earlier reads had not seen, two of them worth a guide, plus a third promoted from the midday hold. All three are the same shape, a paid business system putting its whole back office behind OAuth, and each one answers the question an operator actually asks, which is what the assistant is allowed to do once it is inside.**

```
Window:        11:03 MST (18:03Z) to 21:00 MST (04:00Z Dec 1), about 6 hours
Canonical:     13 server-bearing maps, 39,682 raw <loc>
Union:         25,594 keys against the 25,594-key midday baseline
Delta:         0 additions, 0 removals
Stamps:        202 rows at or after the cutoff, 158 distinct slugs, 0 of them new
Feed:          30 cards and 7 featured, 30 stamps, 9 above the midday set
Queue:         #8464 to #8524, 61 filings
Shipped:       3 servers with guides
```

## The canonical surface: flat, and flat twice

The thirteen numbered maps returned **39,682** raw `<loc>` entries and a per-map block that sums to its own total: **4,164 / 2,533 / 2,936 / 3,182 / 3,364 / 2,898 / 5,887 / 2,744 / 2,618 / 2,589 / 2,541 / 2,433 / 1,793**. The distinct counts hold to the digit that has not moved all week: **1,987 / 1,990 / 1,994 / 1,999 / 1,996**, then **2,000** on the seven largest maps, with `servers/13` at **1,793 raw and 1,594 distinct**.

The keyed union, built one way across the thirteen numbered maps plus `priority-servers` (**265 raw, 34 distinct**) and `remote-mcp-servers` (**15 raw, 1 distinct**), came back at **25,594 against a 25,594-key baseline**: **0 additions and 0 removals**. With the remote map in the union the total is **25,595**, which is the count the earlier passes quoted on the same basis.

One arithmetic note belongs in the record because it looks like movement and is not. The raw `<loc>` total is **18 lower** than the block the night pass printed (**39,700**) while every distinct count and every key is identical. A raw count that includes repeated rows can fall when the sitemap re-serves duplicates; a directory that removed a server would have moved a distinct count and the union, and neither moved. The union is the number that binds.

The stamps agree by staying still in the same way. **39,682** rows produced **15,224** paired `lastmod` values, and **202** rows sit at or after the **15:07:53Z** cutoff. Those 202 collapse to **158** distinct slugs and **not one of them is new to the baseline**: they are re-publishes of servers already in the catalog, which is the pattern this catalog has recorded on every flat window since November 26. The newest stamp anywhere on the surface is **2026-12-01T02:52:04.000Z**.

## Nine mcp.so cards, two shipped from the window and a third from the hold

The feed answered **200** at **158,682 bytes** with **thirty** card links and **thirty** stamps, plus the standing featured rail of seven (playwright, figma-context, github, pixellab, next-devtools, blockbench, supabase) that has not changed. Nine cards sit above the midday-supplement set:

| Listing | Stamp (UTC) | Disposition |
|---|---|---|
| `selfscale` | **2026-11-30T18:16Z** | held, content and publishing class |
| `splicora` | **2026-11-30T20:08Z** | held, video repurposing class |
| `easyweek-mcp` | **2026-11-30T21:01Z** | **shipped**, 54 tools counted from the vendor resource |
| `fibalo` | **2026-11-30T21:17Z** | held, German receipt-to-DATEV bookkeeping |
| `kubora` | **2026-11-30T21:18Z** | held, `/mcp` answers 403 |
| `mailshake-official-mcp-server` | **2026-11-30T22:05Z** | **shipped**, OAuth chain and safety model read |
| `kwatera24-monteurzimmer` | **2026-11-30T22:32Z** | held, worker accommodation, regional niche |
| `token-disrespector` | **2026-12-01T00:45Z** | held, no resolvable product site |
| `agenticos-ai-workspace` | **2026-12-01T02:39Z** | held, workspace and handoff class, scopes read |

**A tooling note goes with the feed, because a future pass will read zero and think nothing arrived.** The card links on `mcp.so/feed` moved from `/server/<slug>` to `/servers/<slug>`, so the anchor regex the standing sweep script uses returned **0 anchors** against a feed that carried **30**. The midday script recorded the same zero. Future passes must parse `/servers/` or they will publish a flat window that was not flat.

## Three guides

- **[Mailshake MCP - Cold Email That Asks Before It Sends](/hermes/mcp/servers/external/mailshake-mcp/)** - **every documented API operation as a tool, with two gates and one wall in front of the send.** A keyless `initialize` on `https://api.mailshake.com/mcp` answered **401** with `resource_metadata` pointing at the resource-relative protected-resource document, which answers **200** on both routes with **fourteen** scopes; the RFC 8414 document is complete enough to register against (dynamic registration, `code` only, `authorization_code` plus `refresh_token`, **S256** only, `none` and `private_key_jwt` among the token auth methods, PAR, revocation, end-session). The tool surface is the API: *almost every documented API operation is a tool*, named after the operation, with exactly two exclusions so that a webhook signing secret never passes through an assistant (`me` and `push/rotate-secret`). Changes are **two-step**: a preview, then a confirmation token valid **10 minutes** for the exact arguments, team and connection, with calls over **100 recipients** or **25 leads** called out in the preview and a retried confirmed change never done twice. The class that emails people - sending a reply, starting a campaign, editing a running campaign's emails, changing who receives mail - **refuses in-chat approval entirely** and requires a single-use link opened by the signed-in operator within ten minutes, because Mailshake cannot tell whether the person or the app answered the prompt. `replies:send` and `datafinder:spend` are never granted by sign-in unless ticked, and **an API key carries every scope**. Rate limits are budgeted in quota units (`campaigns/list` **10**, `recipients/add` **20 + 1 per recipient**, unlisted **1**) with **25 requests per second** as the burst cap. **The registry finding matters:** there is **no first-party Mailshake record**, while two third-party wrappers (`dev.cotlet/mailshake` **1.0.0-1.0.2**, `io.usefulapi/mailshake` **1.0.0-1.2.1**) are listed.
- **[Altitude MCP - Balances, Cards and Statements in Chat](/hermes/mcp/servers/external/altitude-mcp/)** - **seventeen tools over a business operating account, and no tool can move funds.** Held at midday on the account-level financial class, measured this pass. `https://mcp.altitude.xyz/mcp` answers a keyless `initialize` with **401** and a `resource_metadata` pointer; the protected-resource document names the AuthKit authorization server and **publishes no scopes at all**, which is the design: the grant is the operator's own Altitude permissions plus one **access level** chosen at sign-in, **View data** or **View and make changes**. The tool reference reconciles to **17 in eight groups, 13 read and 4 action** (`create_card`, `update_card_limit`, `set_card_freeze`, `generate_exports`), covering balances, card visibility, inbox tasks waiting on you, transaction search with receipt statuses, bill and receipt forwarding addresses, and PDF or CSV statement exports. The wall is the vendor's own sentence: card actions yes, but **it cannot create, approve or submit payments or move funds**. The limits are worth having verbatim: **50 MCP card-creation requests per issuing admin per UTC day** across workspaces, receipts up to **10 MiB** with access re-checked per download, pages of 1 to 50 with a `next_cursor`, and *an unavailable balance is unknown, not zero*. Card-only members are a different connection with their own narrower tool set. Registry record `xyz.altitude.mcp/mcp` **1.0.0**.
- **[EasyWeek MCP - 54 Booking Tools, 19 of Them Irreversible](/hermes/mcp/servers/external/easyweek-mcp/)** - **a booking business's back office, and the highest destructive share this catalog has recorded.** A keyless `initialize` on `https://mcp.easyweek.io/mcp` answered **401** with a `WWW-Authenticate` header carrying both the protected-resource pointer and the two scopes, `mcp:business` and `mcp:messaging`; the protected-resource document publishes the vendor's own tool reference as a resource (`api.md`, 43 KB) and declares **one** protocol revision, **2026-07-28**. The counts come from that table and reconcile exactly: **54 tools in 14 groups, 27 read, 8 write and 19 destructive**, and the destructive list is where the consequences are named - `cancel_booking` notifies the client and is irreversible, `refund_order` voids the invoice and is irreversible once per order, `complete_booking` records a payment, `set_staff_working_hours` replaces a week, `reply_to_review` speaks in public. Two design choices are worth stealing: **every time argument is the location's wall clock** with no offset applied by the server, and **an EasyWeek error returns as a normal result**, so a client reading only the HTTP status shows the operator nothing. The authorization server lives at **api.useruid.com/p/easyweek**, publishes **fifteen** scopes and a `client_credentials` grant, and the MCP resource narrows a connection to **two** of them; the platform's other scopes are for the platform API. Registry `io.easyweek/business` **1.4.3** and `io.easyweek/booking` **1.0.0**, with a third-party `io.usefulapi/easyweek` beside them; the companion repository `easyweek/easyweek-mcp` is **MIT**, **0 stars**, pushed **19:33Z** the same evening.

## Also arrived, not catalogued

- **SelfScale** (`selfscale` **18:16Z**) is a content team for one operator: spot what works in a niche, turn one idea into posts, carousels, Shorts and thumbnails, publish everywhere. OAuth with five scopes (`read`, `connections`, `write`, `spend`, `publish`), full authorization-server document. Held on the content and publishing class, which this catalog already carries twice over; the split of `write` from `spend` is the part to revisit if that shelf thins.
- **Splicora** (`splicora` **20:08Z**) turns one video into scored clips, captions and faceless shorts and publishes to ten platforms. Keyed at the boundary (`Send your API key as Authorization: Bearer`), no protected-resource document, both well-known routes **404**. Held on the media-generation class, which this catalog already covers with the video and short-form entries.
- **Fibalo** (`fibalo` **21:17Z**) is German bookkeeping intake: receipts collected all month by email, phone photo and connected systems, read, and handed to the tax office as a **DATEV export**. Real operator pain and a real workflow, held on the bookkeeping class this catalog already covers with [Avanciq](/hermes/mcp/servers/external/avanciq-mcp/) on VAT and invoices; a driven session is the way back in.
- **Kubora** (`kubora` **21:18Z**) is the German self-storage marketplace, with a Claude directory entry and a ChatGPT plugin link on its card. `https://kubora.de/mcp` answers **403** to this network and both well-known routes **404**, so nothing past the listing was measurable. Held on the regional marketplace class with the gate recorded.
- **Kwatera24** (`kwatera24-monteurzimmer` **22:32Z**) is worker accommodation, a German-language niche rental product with no published MCP surface beyond the card. Held on the regional hospitality class.
- **Token Disrespector** (`token-disrespector` **00:45Z**) resolves to nothing at `token-disrespector.dev`. Recorded as a card without a product rather than inferred into one.
- **AgenticOS** (`agenticos-ai-workspace` **02:39Z**) is the most interesting of the holds: a hosted workspace of shared task boards, handoffs and SOP search with **human-approved staged actions**, ten tools, and an authorization server publishing scopes that read like this catalog's own language, `apps.stage`, `whatsapp.stage`, `wiki.write`, `cadence.use`. Held this pass on the agent-workspace class with the scope document read; it deserves a driven session rather than a paragraph.
- **Carousel** (`carousel-applicant-screening`, **2026-11-29T20:04Z**, carried) was probed to the handshake this pass and no further: **401** with a body naming both credential paths, a protected-resource document with scopes `screenings` and `results`, and a full authorization-server document with dynamic registration and `none` as the client auth method. Eleven tools by its card. Held for a driven session, since applicant screening is a data class where a guide should quote a real result.
- **Transmitly** and **AutoPay** (`api.synairo.com`, **33 tools**, the one endpoint in the window that answered a keyless `initialize` as `autopay 1.6.0`) are recorded as carried from earlier passes: transactional email infrastructure and a payments front end, both keyed past the handshake.

## Core listing check

The fresh canonical still carries `/servers/corpusiq-io` and `/servers/corpusiq/corpusiq-docs`, and `servers/13` still holds at **1,793 raw and 1,594 distinct**, so no delisting and no shard rebuild is in progress. One change from the standing record: the mcpservers.org detail routes answered **200** to this network at **04:05Z** (**76,999** bytes for `/servers/corpusiq-io` and **94,802** bytes for `/servers/corpusiq/corpusiq-docs`) where earlier passes recorded a Cloudflare **403** interstitial. Both of our listings are live and readable; the cause of the change is not established and is not guessed at here.

## Counts

Thirteen server-bearing maps, raw **39,682** with the per-map block summing to its own total, distinct counts **1,987 / 1,990 / 1,994 / 1,999 / 1,996 / 2,000 x7** and `servers/13` at **1,793 / 1,594**, keyed union **25,594** against **25,594**, **0 additions** and **0 removals**, remote map **15 raw / 1 distinct** for **25,595** all-in, **15,224** paired stamps from **39,682** rows with **202** rows and **158** distinct slugs at or after the **15:07:53Z** cutoff and **zero** of those new, newest stamp **2026-12-01T02:52:04.000Z**, mcp.so **30 cards and 30 stamps** with **9** above the midday set, queue **#8464 to #8524** (**61** filings), all **9** cards probed at their boundary with **2** catalogued and **7** held, **Altitude** promoted from the midday hold for a third guide, and **3** guides in all.
