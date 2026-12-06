---
title: "MCP Server Discovery - December 5, 2026 (Evening)"
description: "One product entered and it is a rename: 336 keys re-stamped, six feed cards over, and three first-of-class guides - desktop control, verification and payments."
category: "Research"
added: 2026-12-05
source: "mcpservers.org /sitemap.xml and its fourteen server-bearing maps read 2026-12-05 at 21:00 MST, plus priority-servers and remote-mcp-servers; the mcp.so /feed, homepage and /new read the same hour; live probes of mcp.openpremise.com/mcp, mcp.pagaconquickpay.com/mcp, tandemclick.com/mcp, hackbait.com/mcp and gapmcp.com/mcp; the tandemclick and OpenPremise repositories read from raw.githubusercontent"
tags: [mcp, discovery, sweep, evening]
last_updated: "2026-12-05"
---

# MCP Server Discovery - December 5, 2026 (Evening)

**The 21:00 MST tick, about seventeen hours after the midday pass closed its capture at 10:58:02Z. The directory added exactly one product and removed two keys, and the one product is the old one under a new name: ShadowCursor became TandemClick. What makes the window interesting is not the size - 336 keys were re-stamped - but the class the arrival opens: this catalog has never carried a guide to driving a desktop application, and it does now.**

```
Window:        2026-12-05T10:58:02Z to 2026-12-06T04:00Z, about seventeen hours
Canonical:     18 maps named, 14 server maps read plus priority and remote, all 200
Shards:        41,456 raw <loc> across the fourteen numbered maps
Priority:      240 raw over 34 keys;  remote: 15 raw over 1 key
Union:         27,170 to 27,169, 1 addition and 2 removals
Stamps:        16,813 paired lastmod rows, 387 at or after the cutoff over 336 keys
New keys:      exactly 1 of those 336 is absent from the baseline
Feed:          200 at 159,488 bytes, 37 anchors, 37 distinct slugs, 30 stamps
Turnover:      6 slugs in, 6 slugs out
Shipped:       3 servers with guides
```

## The one addition is a rename, and the directory says so

The keyed union moved **27,170 to 27,169**: **one addition and two removals**. The addition is `/servers/tandemclick-com`. The removals are `/servers/shadowcursor-com` and `/servers/amalgix-io/amalgix`.

The first two are one product. The TandemClick listing's own first line reads *TandemClick (formerly ShadowCursor)*, its install section explains that the app is *still named `ShadowCursor.app`, the name until December 2026, so that agents set up earlier keep working*, and the same 336-key stamp set carries the new slug with a fresh stamp. A sweep that counted additions and removals without reading the page would have recorded one arrival and one delisting of the same software.

**Amalgix** left every one of the fourteen maps on this read, and the mcpservers.org detail route still answers **403** under the edge policy that has refused detail pages since November 4, so nothing here distinguishes a delisting from an index change; it is recorded as absent, not as removed by the publisher.

The 336 re-stamped keys are otherwise maintenance: **387** of the **16,813** paired `lastmod` rows sit at or after the **10:58:02Z** cutoff, and they collapse to those 336 keys, exactly **one** of which is new. The newest stamp on the whole surface is **2026-12-06T03:04:06Z**, fifty-six minutes before this read, so the directory is live and current rather than serving a backlog.

## The feed turned over six cards

The feed answered **200 at 159,488 bytes** with **37** anchors over **37** distinct slugs and **30** stamped cards. Six slugs arrived - **ChatGXT**, **GapMCP**, **Hackbait**, **OpenPremise Assure**, **QuickPay** and **Taskwind** - and six left the window: **content-camel**, **eventpics-qr-codes**, **pulsix-intelligence**, **querypanel**, **spiral-cf4451** and **step48-dfm-cad-scoping**. Every departure is a card that was dispositioned by an earlier pass this week; a card leaving the rotating window is not a delisting, and none of the six is recorded as one. The newest feed stamp is **12/06/2026, 03:32 AM**.

Three of the six arrivals are first-of-class and are the guides below. The other three were held on class, one of them after live measurement.

## The three guides

- [TandemClick - A Cursor, Keyboard and Clipboard for Every Agent](/hermes/mcp/servers/external/tandemclick-mcp/) - **the first desktop-control surface in this catalog, and the first one here that can work an application which never had an API: 14 tools that click, type, drag, scroll, set values and take accessibility actions in a background window, each agent with its own labelled cursor, keyboard and clipboard, a local MCP server for Claude Code, Codex, Cursor and VS Code, and a remote bridge for claude.ai and ChatGPT.** Measured: `POST https://tandemclick.com/mcp` answered **401 `{"error":"invalid_token"}`**, the server card answered **404** on the site's own error page, and the repository's `docs/tools.md` (**200**, 5,132 bytes) lists all fourteen tools with parameters while `README.md` (**200**, 11,201 bytes) carries the installation, the pricing - seven days free without a card, then **$12.99/month or $69.99/year**, one subscription for up to three computers and any number of agents - and an unusually honest comparison against Claude computer use, Codex computer use and Cua Driver, including where they win. Limits recorded: minimized windows are invisible, system drag-and-drop is cancelled rather than faked, hover without a pressed button fails in Chrome and Electron, VS Code text is read from the screenshot, LibreOffice ignores posted clicks, and the Windows build is an unsigned beta.
- [OpenPremise Assure - A Verdict With No Model in the Loop](/hermes/mcp/servers/external/openpremise-assure-mcp/) - **the first formal-verification surface here: three read-only tools that return `holds`, `not established` or `disproven` for source code, configs and manifests against plain-English requirements, on a Rust kernel with Lean-checked models and every open premise named in the answer.** Measured live and authless: `initialize` **200** as `openpremise-assure` **0.2.0** on protocol **2025-06-18**, `tools/list` **200** with three tools annotated read-only, idempotent and non-destructive, `list_profiles` returning the engine commit **205aeca3e346f2f9f4b12ea17fd2135fc3433393**, input limits of **6 MiB** body, **4 MiB** per file, **2,048** files and JSON depth **32**, **11** PQC packs, and **seven** application profiles each with the exact input paths it requires (`raw/REPOSITORY.json`, `raw/declaration.json`, `raw/catalog_snapshot.json`, `raw/HTTP-FACTS.json`). Three `check_pqc` calls - a Go TLS 1.3 file that sets `X25519MLKEM768` first, a Go file pinned to TLS 1.2, and an nginx listener offering 1.2 and 1.3 - **all returned `NOT ESTABLISHED`**, each with `answer_word: not_observed`, an empty `diagnostics` array and five `open_premises` naming the collection and binding that would be needed, and each charging **4e-06 to 7.1e-06 USD** against the hosted service. The server card is absent (**404**) but its error body still carries `commit 205aeca…`, matching the engine. The lesson recorded for readers: `not established` is the correct answer to a fragment, and the premises are the answer.
- [QuickPay - Bolívar Payment Links, Batches and a Kitchen Board](/hermes/mcp/servers/external/quickpay-mcp/) - **the first bolívar-denominated payment surface in this catalog: 33 Spanish-named tools for payment links, batches of 500, receipt verification, transactions with commission and net beside the settlement reference, subscriptions and delinquency, and a restaurant kitchen board, over OAuth with a single `cobros` scope - and no tool anywhere in it that moves money.** Measured: `initialize` without a credential answered **401** with a body that names both supported paths in Spanish (OAuth, or `x-switch-key "<merchant>:<api_key>"`), and `/.well-known/oauth-protected-resource/mcp` answered **200** with one authorisation server on the same host, one scope, `bearer_methods_supported: ["header"]` and the documentation URL. The 33 tools, the test and production columns, the portal-only key and webhook rules (**403 `solo_desde_el_portal`**) and the "cannot send, pay, transfer, refund or read your bank balance" boundary are the publisher's own tool table, labelled as declared because a merchant account and an interactive email authorisation sit outside a sweep. Limits recorded: Spanish-only documentation, Venezuela-only settlement, test mode by default, and one scope that does not separate read from write.

## Held, with the shelf named

**Hackbait** was measured rather than guessed at: `initialize` on `https://hackbait.com/mcp` answered **200** keyless as `hackbait-scan` **1.0.0** with three tools - `surface_scan` on any public site, and `vulnerability_scan` plus `get_scan_job` for a site the account has proved it owns. It holds on the website-audit shelf carried by [SquirrelScan](/hermes/mcp/servers/external/squirrelscan-mcp/), which already covers SEO, performance, security and accessibility in one audit, and by [Security Recipes](/hermes/mcp/servers/external/security-recipes-mcp/) for CVE intelligence; the outside-only grade is a real operator answer, but it is not a new class, and a scan of a third-party site is not a sweep action.

**GapMCP** (15 tools across forms, polls, booking links, e-signature, email, SMS, fax, CRM and physical letters and cards) consulted the forms and e-signature shelf - [easydocforms](/hermes/mcp/servers/external/easydocforms-mcp/), [formstep](/hermes/mcp/servers/external/formstep-mcp/), [signsimple](/hermes/mcp/servers/external/signsimple-mcp/), [countersignatory](/hermes/mcp/servers/external/countersignatory-mcp/) - the physical-mail shelf carried by [Print and Mail Company](/hermes/mcp/servers/external/print-and-mail-company-mcp/) and [MarketPrint](/hermes/mcp/servers/external/marketprint-print-on-demand/), and the fax lane carried by [FaxUp](/hermes/mcp/servers/external/faxup-mcp/). Its Google sign-in and its credits for texts and paper mail are the publisher's; nothing was driven.

**ChatGXT** is a read-only search over its own integration catalogue and public capabilities, which is a listing shape rather than a tool surface. **Taskwind** is a hosted connector for social accounts, and that shelf carries more than twenty guides already, so it was held rather than re-described.

## Listing surfaces

The homepage answered **200 at 306,771 bytes** with no slug cards in the served HTML this hour, and `/new` answered **404** as it has since early December. mcpservers.org sitemaps answered **200** throughout and its detail pages remain behind the **403** edge policy, so the guide content above comes from the vendor's own repository and endpoint, not from a detail page.

## Limits recorded

- **The guides' publishers' numbers are labelled.** TandemClick's pricing, platform matrix and limit list are the listing's and the repository's; OpenPremise's Lean module count, Zero Data Retention and benchmark figures are the publisher's; QuickPay's tool table is the documentation's.
- **Nothing was installed.** TandemClick's local server requires the app, which a sweep cannot install; the measured surface is its remote bridge and its published docs.
- **Nothing was authenticated.** QuickPay needs an interactive merchant email authorisation, so its 33 tools are declared, and its 401 and its discovery document are the measured facts.
- **One class was opened, not closed.** Desktop control now has its first guide here, and the other computer-use servers the listing's related-servers block names (Asctrl, ClawTank, Magic Hands, Ventriloquist, ApexUse) are candidates for later passes rather than ports of this one.
