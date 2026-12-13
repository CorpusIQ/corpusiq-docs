---
title: "SaaS Price Watcher MCP: Dated Prices, Proven Changes"
description: "Four keyless tools over a dated list-price record for 600+ SaaS products, with archived change history and same-job cheaper alternatives."
category: "Business Operations"
stars: "n/a (hosted; keyless, no account)"
added: 2026-12-12
source: "queue filing #9617 (chatmcp/mcpso, created 2026-12-12T12:23:01Z) and the vendor page at getsaaswatcher.com/mcp/; POST initialize, tools/list and seven tools/call requests against https://getsaaswatcher.com/mcp read 2026-12-13 between 04:05Z and 04:20Z; the Service Fusion increase cross-checked against servicefusion.com/pricing (200) and against the archive capture its own source_before field names (200)"
relevance: "★★☆"
tags: [mcp, discovery, sweep, evening, saas, pricing, procurement, spend, keyless]
last_updated: "2026-12-12"
---

# SaaS Price Watcher MCP

**Every SaaS renewal argument runs on a number nobody wrote down.** The vendor says the price went up, the invoice says a different number, and the person who approved last year's price has left the company. Price intelligence is normally a spreadsheet that one person maintains by hand, and it is the first thing to rot. SaaS Price Watcher answers the question with the day each price was read and the archive capture that proves what it was before.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://getsaaswatcher.com/mcp
Auth:          none (read-only, no account, no key)
Tools:         4
Protocol:      2025-06-18
Server:        saas-price-watcher 1.0.0
Capabilities:  tools, prompts, resources (prompts/list and resources/list both return empty arrays)
```

## The handshake, measured

`initialize` answered **200** with no credential as **saas-price-watcher 1.0.0** on protocol **2025-06-18**, publishing its own website as `https://getsaaswatcher.com/mcp/` and an instruction block that states the design: dated list prices read from each vendor's public pricing page, every change on record with its sources, and a warning field on any old price. `tools/list` answered **200** with exactly **4** tools, each taking one `tool` string (1 to 120 characters, a name or a website such as `notion.so`) except `recent_price_increases`, which takes a `limit` from **1** to **20** defaulting to **10**.

## What it returned, driven

**A price, with the day it was read.** `get_price` on `Notion` returned `price_read_on: "Dec 11, 2026"`, the source `https://www.notion.com/pricing`, and the plan ladder: Free, Plus at **$10 per user/month billed yearly**, Business at **$20 per user/month billed yearly**, Enterprise as Contact sales. The date is the point. A price without a read date is a rumour, and this one carries the read date and the page it came from in the same envelope.

**The same answer from a website instead of a name.** `get_price` on `notion.so` returned the identical record, so the resolver accepts either form rather than requiring an exact product string.

**A category where the vendor prints an offer beside the list price.** `get_price` on `hubspot` returned Free, Starter at **$20 per user/month** carrying the vendor's own offer text dated **Dec 07, 2026** ($7 per seat per month for new customers), Professional from **$800 a month plus usage** (or $890 a month), Enterprise from **$3,600 a month plus usage**, a Credits row printed with no price, and a separate AEO product at **$45 a month billed yearly**. The offer text is dated separately from the price read, which keeps a promotional number from being mistaken for a list price.

**Change history with an archive behind it.** `get_price_history` on `Service Fusion` returned **12** recorded changes, newest first, three of them inside one window: Starter **$245 to $259 (+5.7%)**, Plus **$382 to $399 (+4.5%)** and Pro **$627 to $649 (+3.5%)**, each stamped `Nov 9 - Dec 5, 2026` with `source_after` on the vendor page and `source_before` on a Wayback capture dated **2026-11-09**. Both URLs answer **200** on the day of this pass. That pair is the whole mechanism: a price change is provable only if someone kept the old page.

**Cheaper alternatives, priced on the same billing period.** `find_cheaper_alternative` on `Salesforce` returned three same-job options against the Salesforce Starter Suite at **$25 per user/month**: Less Annoying CRM at **$15** (save **$120 a year per user**), Close at **$19** (save **$72**), and Apptivo at **$20** (save **$60**), each with its own read date, its own vendor URL and a line that says features differ and to compare before switching. On `Notion` and on `Mailchimp` the same tool returned an empty list with a plain statement that it holds no like-for-like cheaper option. Refusing to invent a comparison is the behaviour that makes the other comparisons worth reading.

**The newest increases, all ten.** `recent_price_increases` at `limit: 10` returned ten rows across five products: Service Fusion (three plans, the $245 to $649 ladder above), Tapfiliate Launch **$89 to $99** and Scale **$179 to $199** (both **+11.2%**), beehiiv Lite **$49 to $59 (+20.4%)**, MailerLite Comfort **$10 to $12 (+20.0%)** and Power **$20 to $25 (+25.0%)**, and Bitwarden Families **$40 to $47.88 a year (+19.7%)**.

**A miss, answered honestly.** `get_price` on a fictional name returned `found: false` with the message that no page exists for it, rather than a nearest guess.

## Two defects, measured

- **A plan row is duplicated with contradictory steps.** `recent_price_increases` returned **beehiiv Lite** twice inside the same `Sep 1 - Oct 7, 2026` window, once as **$43 to $49 (+14.0%)** and once as **$49 to $59 (+20.4%)**. Two consecutive increases cannot share one window, so either the second row is a stale record or the window label is computed from the wrong pair. A spend report that sums these double-counts the increase.
- **Empty history is stated, not implied.** `get_price_history` on `Notion` answered with no changes and the caveat that this does not mean the price never moved. Read as designed, but it means an empty array is not evidence of price stability and a report that treats it that way is wrong.

## Where this earns its place

Procurement questions arrive in chat: what does this cost, when did it last go up, and is there something cheaper that does the same job. The answers here carry a date and a source URL each, so the assistant's answer can be checked rather than trusted, and the change history carries the archive capture that settles the argument with a vendor.

The limits are the collection, not the protocol. Prices are list prices as printed on a public pricing page, so negotiated discounts, usage fees and annual prepayment terms sit outside the record, and a plan printed as Contact sales has no number at all. The vendor states coverage of 600+ products; this pass read four of them and did not enumerate the rest, so treat coverage as the vendor's claim and the four reads above as measured.
