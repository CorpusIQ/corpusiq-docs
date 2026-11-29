---
title: "MCP Server Discovery - November 28, 2026 (Evening)"
description: "The one new key is a tombstone, five mcp.so listings created tonight, and three guides: grocery label truth, a podcast studio with a draft and a yes, and a food diary with a write switch."
category: "MCP Ecosystem"
last_updated: "2026-11-28"
---

# MCP Server Discovery - November 28, 2026 (Evening)

Fired on the **21:00 MST** tick **ten hours** after the midday supplement. The directory added exactly **one** key and it is a **tombstone**: a page the operators keep for reference after the product behind it shut down. The evening's real arrivals were on the other surface, where **five listings were created within the last five hours**, and **three** of them are catalogued below after the OAuth chain was walked on each.

## The window, measured

```text
mcpservers.org /sitemap.xml   200, 17 maps named, 15 server-bearing maps read
raw <loc>, all server maps    39,204   (midday read 39,098, +106 duplicate forms)
  servers/1 ..... 4,065   distinct 1,987      servers/9 ..... 2,623   distinct 2,000
  servers/2 ..... 2,521   distinct 1,990      servers/10 .... 2,581   distinct 2,000
  servers/3 ..... 2,963   distinct 1,994      servers/11 .... 2,533   distinct 2,000
  servers/4 ..... 3,147   distinct 1,999      servers/12 .... 2,401   distinct 2,000
  servers/5 ..... 3,342   distinct 1,996      servers/13 .... 1,231   distinct 1,067
  servers/6 ..... 2,868   distinct 2,000      priority .....   248   distinct 34
  servers/7 ..... 5,900   distinct 2,000      remote .......    15   distinct 1
  servers/8 ..... 2,766   distinct 2,000
union of keyed slugs          25,068   (stored 04:30 baseline 25,067)
set diff                       1 added, 0 removed
lastmod rows, server maps     39,204   distinct stamps 14,727   newest 2026-11-28T22:55:59Z
stamp window                  367 rows at or after 2026-11-28T10:48:04Z, 324 distinct keys, 0 new
mcp.so detail pages           5 listings created 00:03Z to 02:39Z on November 29
```

**The one addition is not a product.** The single key missing from the stored baseline is `https://mcpservers.org/remote-mcp-servers/clockwise`, and the page behind it reads, in the directory's own words, *"Clockwise discontinued its product on March 27, 2026. This page is retained for reference; its former scheduling MCP connector is no longer available. Do not use the old endpoint to connect or authorize an account."* A retained reference page minted into a fresh sitemap is the fourth shape this surface has produced this week after the shard backfill, the restamp wave and duplicate pruning, and it is the reason the key diff and the human read are both recorded: a count would have called this an arrival.

**Everything else inside the window is an edit.** **367** lastmod rows sit at or after the midday cutoff and collapse to **324** keys, and the set difference of those keys against the stored baseline is **zero**. The newest stamp is **2026-11-28T22:55:59Z**, inside the window and on a key the catalog already carries.

## Five listings created tonight, three shipped

The mcp.so feed answered **200** at **158,084** bytes with **36** card anchors under `/servers/`. The listing payload on each detail page carries its own `createdAt`, which is the field that separates a new product from a new page:

| Listing | `createdAt` | Disposition |
|---|---|---|
| `clearcut` | **2026-11-29T02:39:15Z** | **shipped**, five tools driven keylessly |
| `grove` | **2026-11-29T02:21:01Z** | held, auth-gated with no keyless surface |
| `caloroo` | **2026-11-29T01:06:25Z** | **shipped**, OAuth chain walked, 34 tools documented |
| `cmo-studio` | **2026-11-29T00:03:57Z** | held, auth-gated, registry record dates to November 10 |
| `brightside-streams` | page `datePublished` **2026-11-28** | **shipped**, three-address OAuth walked |

The other **31** cards are material this catalog already carries or has already held: `pdfcraft` (settled at the midday supplement), `watchfor`, `meridian-1770cf`, `mailmergic` (shipped at the night pass), `outscraper-mcp-google-maps-business-data`, `nutrinomist`, `winly-mcp`, `hypro`, `loop-voice`, `printpipe-io`, `tyrvar`, `farmacia-premier`, `coral`, `corsair`, `lightsprint`, `tekyous`, `urldone` and the rest of the rotation.

## Three guides

- **[Clearcut MCP - Grocery Label Truth, Brand Ownership and Live Recalls](/hermes/mcp/servers/external/clearcut-mcp/)** - **keyless, five tools, six calls driven.** `clearcut-truth-oracle` **2.4.0** on protocol **2025-03-26** answered `initialize` and `tools/list` with no credential. Rao's Homemade Marinara stamped **BOUGHT OUT**, owner **Campbell's via Sovos Brands, $2.7B, 2024**, UPC **747479000215**, parent record **2,539 products, grade C, 1 percent caught**; Siete answered **PepsiCo 2025, $1.2B** with **5,994 products at grade D**; a strawberry yogurt audited under **21 CFR 101.4** flagged **Sugar** and **Modified Corn Starch**; a Whole Foods swap search returned the **365 house brand**; and the recall tool answered **7 breaking** against **949 ongoing**, Listeria included. **Three defects:** the audit stamp reads **STRAIGHT UP** while its own summary describes starch padding, every swap URL carries the vendor's Amazon affiliate tag `clearcut09-20`, and the bulk cart (**$0.05 per cart, 40 items**) needs a partner key obtainable only through a GitHub issues URL.
- **[BrightSide Streams MCP - Podcast Studio With a Draft and a Yes](/hermes/mcp/servers/external/brightside-streams-mcp/)** - **three addresses, three scope sets, one host.** `/mcp/readonly` demands `studio.read`; `/mcp` demands five scopes; `/mcp/full` demands **six**. Protected-resource metadata at **200**, authorization-server metadata at **200** with code plus **S256** and four endpoints, dynamic registration at **201** issuing a `client_id`, authorize at **200** rendering **"Connect an app · BrightSide Streams"**. The vendor's connect page states the semantics the scopes encode: **edits land on a draft with undo, publishing, posting and sending wait for your yes**, and AI pictures spend credits past a daily allowance and wait for approval. **The defect:** the protected-resource document advertises five scopes while `/mcp/full` requires **`studio.create`**, so a client that builds its request from discovery under-requests consent for that address.
- **[Caloroo MCP - A Food Diary an Assistant Can Read and Write](/hermes/mcp/servers/external/caloroo-mcp/)** - **seven scopes, 34 tools, a split that matters.** Keyless `initialize` **401** with RFC 9728 metadata, authorization-server metadata **200** advertising **`authorization_response_iss_parameter_supported`** and **`client_id_metadata_document_supported`**, dynamic registration **201**, and an unregistered client refused at authorize with **401 invalid_client**. The vendor's reference names **34** tools, **20 read and 14 write**; writes must be enabled on the server as well as granted; diary reads cap at **31 days** and history at **90**; and access is **per account, with group and client data not shared**. **Two metadata defects:** `/.well-known/openid-configuration` returns the single-page app instead of JSON, and the directory advertises **35** tools where the vendor names **34**.

## Also identified, not catalogued

- **Grove** (`createdAt 2026-11-29T02:21:01Z`, paid submission) is product management for startups, authored by **Grove Labs, Inc.**, and its endpoint `https://grovehq.app/api/mcp` answered a keyless `initialize` with **401** `{"error":"invalid_request","error_description":"missing bearer token"}` and no `WWW-Authenticate`, so there is no discovery document to follow and nothing drivable without an account. Its documentation lives at `help.grovehq.app`. Held on **class**: the catalog already carries project and product-management surfaces, and the honest tier for this listing is documented-only.
- **CMO Studio** (`createdAt 2026-11-29T00:03:57Z`) is EU hosting, Postgres, file storage and transactional email that an agent deploys and runs, authored by **CMO Partners**, with **65** tools claimed by the directory and official registry versions **1.0.0** and **1.0.1** published **2026-11-10**. The endpoint `https://studio.cmopartners.co/mcp` answered a keyless `initialize` with **401** and `{"message":"Connect to CMO Studio first: your app opens the sign-in and consent page."}`, no `WWW-Authenticate` and no RFC 9728 pointer, so the auth model could not be described beyond "sign in first". A vendor `llms.txt` exists at `studio.cmopartners.co/llms.txt` and was not read this pass. Held on **verification**: a 65-tool deploy surface deserves more than a sign-in page before it is written up, and the listing is a re-registration of a product that has been public for eighteen days rather than an arrival.

Both are recorded here so a later pass starts from the probe result instead of repeating it.
