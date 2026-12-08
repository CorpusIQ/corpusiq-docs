---
title: "MCP Server Discovery - December 8, 2026 (Midday Supplement)"
description: "The hour after the midday sweep: the directory was set-identical, and the mcp.so feed carried one new keyless product - a US company-formation cost server."
category: "Research"
added: 2026-12-08
source: "mcpservers.org sitemap index and its sixteen server-bearing maps read 2026-12-08 at 18:02Z and diffed against the 17:02Z midday capture on disk; mcp.so /feed read 2026-12-08 at 18:03Z (157,978 bytes) and diffed against the saved 17:02Z feed; mcp.so /servers/signay detail page; POST initialize, tools/list and six tools/call responses on https://api.signay.com/api/public/mcp; the vendor pages signay.com/llms.txt, /skills.md and /pricing"
tags: [mcp, discovery, sweep, midday, supplement]
last_updated: "2026-12-08"
---

# MCP Server Discovery - December 8, 2026 (Midday Supplement)

**The 11:00 MST tick, one hour after the midday sweep closed its capture at 17:02Z. The directory did not move at all, and the mcp.so feed carried two new cards: one genuinely new keyless product that earned a guide, and one trading sibling of a surface already held on the finance shelf.**

```text
Window:     2026-12-08T17:02Z to 2026-12-08T18:02Z, one hour
Canonical:  16 server-bearing maps, all 200
Raw:        42,564 <loc> against 42,564
Union:      27,710 keys against 27,710, 0 additions and 0 removals
Feed:       200 at 157,978 bytes, 35 anchors, 35 distinct slugs, 30 stamps, 2 in and 2 out
Shipped:    1 server with a guide
```

## Canonical: byte-identical to the midday capture

All **16** server-bearing maps answered **200** with every per-map count unchanged against the **17:02Z** read: the fourteen numbered shards returned **42,281** raw `<loc>` entries (4,151 / 2,516 / 2,981 / 3,178 / 3,318 / 2,896 / 5,896 / 2,752 / 2,627 / 2,575 / 2,518 / 2,405 / 2,396 / 2,072), `priority-servers` **268** and `remote-mcp-servers` **15**, for **42,564** raw. The keyed union read **27,710** on both sides of the diff: **0 additions and 0 removals**, and **0** `lastmod` rows sit at or after the **17:02Z** cutoff. The mcpservers.org surface contributed nothing this hour, which is arithmetic rather than a count - a single arrival would have moved the union to 27,711.

## Feed: two in, two out

The feed answered **200** at **157,978 bytes** with **35** anchors over **35** distinct `/servers/` slugs and **30** stamps, one `/agents/` card. Against the saved 17:02Z feed two slugs arrived and two left:

- in: `signay` (stamped **2026-12-08T17:38:25Z**), `snaptrade-trading`
- out: `lazyfrog`, `onse-ops` (both prior dispositions already on sweep pages and in the catalog index)

The newest stamp moved from **16:13:42Z** at the midday read to **17:38:25Z**, the signay card.

## Shipped: one server, driven keylessly

**Signay** (`signay-mcp`) - the first U.S. company-formation cost surface here, and a clean keyless drive. `initialize` **200** as `signay-mcp` **1.0.0**, negotiating protocol **2025-03-26** from a 2025-06-18 request; `tools/list` **200** with **3** tools all flagged read-only; `estimate_company_cost` returning a **Wyoming LLC over 3 years at $1,053** ($359 + $347 + $347, of which $873 to Signay and $180 to the state) and a **Delaware C-Corp over 2 years at $949** ($724 + $225); `search_founder_guides` returning the Form SS-4 line 7b rule for an EIN without an SSN and the Form 5472 capital-contribution rule for a foreign-owned disregarded LLC; `create_formation_link` returning `eligible: true` with a pre-filled `signay.com/formation` link for a UK single owner, and `eligible: false` with a `/service-scope` pointer for a U.S. resident. Operator is Signay Corporate Services Inc. (Delaware File 10762006); prices are live from Signay settings, renewals optional and never automatic; only Wyoming and Delaware, only non-U.S. residents owning 100%. Limits recorded: no annual tax filings in the package, the included phone is a VoIP number Upwork does not support, and banks and Stripe run their own KYC.

## Held, with the shelf named

- **SnapTrade Trading** (`snaptrade-trading`, feed arrival) - reads connected brokerage data and previews, places or cancels orders with the user's authorization, and requires enabled SnapTrade Personal access plus a live brokerage connection. It is a write-and-trade sibling of `snaptrade-portfolio`, already held on the finance shelf in the midday pass, and it is not drivable keylessly, so it stays on that shelf rather than shipping.
- **lazyfrog** and **onse-ops** left the feed window; both already carry prior dispositions in the catalog index and on earlier sweep pages, so their departure is rotation, not a delisting.

## Listings: not re-measured this pass

The listing surfaces were read by the midday pass an hour earlier and were not re-read here. The directory still carries both corpusiq slugs in its union, and this pass adds no listing claim beyond the midday measurement.

## Gates and records

Frontmatter validated across the tree before the push, the meta-description cap and page-metadata gate read on the guide and this page, the sweep index link check across the batch pages, and the progress counts synced from `git ls-files` after staging. The `.last-sweep` ledgers in all four locations were appended, never rewritten.
