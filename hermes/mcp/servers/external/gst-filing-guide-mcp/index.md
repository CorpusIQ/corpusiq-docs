---
title: "GST Filing Guide MCP - India GST Rates and GSTR Steps"
description: "Keyless MCP for Indian GST: HSN and SAC rate lookups, return due dates, GSTR-1 and GSTR-3B step guides and a check of the figures before filing."
category: "Tax"
stars: "n/a (hosted remote Streamable HTTP; keyless, no account, read-only)"
added: 2026-12-26
source: "mcpservers.org servers/19 refill (www-gstfilingguide-com-claude-app, lastmod 2026-12-26T00:26:13Z); POST initialize, tools/list and eight tools/call requests on https://www.gstfilingguide.com/api/mcp read 2026-12-26 between 10:05Z and 10:30Z; vendor page https://www.gstfilingguide.com/claude-app read the same hour; official registry search for gstfilingguide, gst filing and gst-filing-guide returned no record"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, tax, india, gst, gstr, hsn, compliance, keyless]
last_updated: "2026-12-26"
---

# GST Filing Guide MCP

**India's GST rate for a product is a notification lookup and its return calendar moves by notification. GST Filing Guide returns the rate with the CBIC notification behind it, the due-date row for the month, and the GSTR-3B screen-by-screen guide with the three arithmetic checks that catch a notice before it is filed.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://www.gstfilingguide.com/api/mcp
serverInfo:    gst-filing-guide 1.1.0, protocol 2025-06-18
Auth:          None (free, no sign-in)
Tools:         11
Registry:      none found (searched gstfilingguide, gst filing, gst-filing-guide)
Vendor page:   https://www.gstfilingguide.com/claude-app
Listed via:    mcpservers.org servers/19 refill (lastmod 2026-12-26T00:26:13Z)
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-06-18** as **gst-filing-guide** **1.1.0**, `title: "GST Filing Guide"`, `websiteUrl: https://www.gstfilingguide.com`. A keyless `POST tools/list` answered **200** with **11** tools. No official registry record matched the vendor name.

## The eleven tools

| Tool | Required | What it answers |
|---|---|---|
| `find_gst_rate` | `query` | Current GST rate by HSN code, SAC code or words, with the CBIC notification |
| `get_due_dates` | none (`month`, `return_type` optional) | GST return and payment due dates by month (GSTR-1, GSTR-3B, IFF, PMT-06, CMP-08, GSTR-9 and more), including notified extensions |
| `latest_gst_updates` | none (`limit` optional) | Recent GST changes, newest first, with who is affected and what to do |
| `search` | `query` | Guide and reference pages on the site: returns, registration, ITC, notices, refunds, e-way bills, e-invoice |
| `fetch` | `id` | The full text of one guide page, its link and the official sources it cites |
| `start_return_guide` | `return_type` | The step-by-step GSTR-1 or GSTR-3B path for one filer profile |
| `get_return_step` | `return_type`, `step` | One step: the portal screen, what to click and enter, and the GSTN manual behind it |
| `check_return_figures` | `return_type` | Warnings on the totals read from the portal before paying or filing |
| `explain_gst_error` | `problem` | Plain-language explanations of common GSTR-1 and GSTR-3B errors |
| `get_filing_help_options` | none | The topics and timing a call-back from the site's consultants covers, with the notice |
| `request_filing_help` | `consent`, `topic` | Sends a call-back request to the consultants (only after the person agrees) |

## What a call returns

- **`find_gst_rate` on `8471`** returned **3** matches: computers under HSN 8471 at **18%**, renewable energy devices (codes 84, 85 or 94) at **5%**, and parts for fixed speed diesel engines up to 15 HP at **18%**, each with notification **9/2025-CT(Rate)** (the tool states it reads 9/2025, 10/2025 and 11/2017-Central Tax rate notifications).
- **`get_due_dates` for `December 2026`** returned **9** rows: GSTR-7 and GSTR-8 on 10 Dec, GSTR-1 for November on 11 Dec, IFF optional 1 to 13 Dec, GSTR-5 and GSTR-6 on 13 Dec, **GSTR-3B for November on 20 Dec**, PMT-06 on 25 Dec and **GSTR-9 and GSTR-9C for FY 2025-26 on 31 Dec 2026**.
- **`latest_gst_updates` with `limit: 10`** returned **5** updates, newest 15 Dec 2026: the annual return deadline above, and the substituted rule 19 registration amendments (Notification 05/2026-Central Tax) effective 1 December 2026.
- **`start_return_guide` with `GSTR-3B`** returned **9** steps: open, questionnaire, table31, table32, table4, table5, save, pay, file, plus the documents to keep ready (GSTR-1, sales and purchase registers, GSTR-2B, reverse charge list, ledger balances, EVC or DSC).
- **`get_return_step` for `GSTR-3B` `table31`** returned step **3 of 9**: the portal tile "Table 3.1 Tax on outward and reverse charge inward supplies", what to enter in rows (a) to (e), and the GSTN user manual URL as the official source.
- **`check_return_figures` with GSTR-1 tax 100,000 and GSTR-3B outward tax 90,000** returned one warning: "Tax in Table 3.1 is Rs 10,000 lower than GSTR-1 shows", with the fix (GSTR-1A if GSTR-1 is wrong, otherwise pay the full tax). The payload states the check cannot confirm a return is correct.
- **`search` on `e-invoice`** returned the guide pages and a **`fetch`** of `e-invoice-guide` returned the Rs 5 crore aggregate turnover threshold (by PAN), the covered documents and the rule that an IRN can be cancelled only in full and only within 24 hours. Page last checked 15 December 2026.

## Where the answers come from

The site's guides cite official sources: CBIC rate notifications, CGST Rules (for example rule 80 on the annual return), the GST Council, GSTN manuals and the GST portal. The instructions state the server never asks for a GST portal password, OTP or EVC code and does not file returns; the person logs in and files on gst.gov.in. A `request_filing_help` call sends contact details only after the consent notice and a person's agreement. General information, not professional advice.

## Why this earns its place

The catalog holds [AI2Fin Tax](/hermes/mcp/servers/external/ai2fin-tax-mcp/), [Acquill Canadian Tax](/hermes/mcp/servers/external/acquill-canadian-tax-mcp/) and [Imperio](/hermes/mcp/servers/external/imperio-mcp/) for other jurisdictions' tax rates, and India data servers such as [MF Gyan](/hermes/mcp/servers/external/mfgyan-mcp/) and AngelOne for market data, but nothing on **India GST procedure**: an HSN and SAC rate finder carrying its notification, the forward due-date calendar, the GSTR-3B screen-by-screen guide with the GSTN manual link, and the arithmetic checks before a filing. An operator selling into India hits HSN classification and GSTR-3B mismatches directly.

## Recorded defects and caveats

- **No official registry record.** Searches for `gstfilingguide`, `gst filing` and `gst-filing-guide` on registry.modelcontextprotocol.io returned nothing on 2026-12-26; the server is listed on mcpservers.org and the vendor page.
- **The due-date calendar only runs forward.** `get_due_dates` with `month: "January 2026"` returned `isError: true` with the list of available months: December 2026 through July 2027. Ask for a published month or read the default.
- **The figure check cannot confirm a return.** It compares the numbers passed in and returns warnings; the payload states so.
- **A call-back request sends contact details.** `request_filing_help` stores the details for the site's consultants after a consent notice and only with agreement.
- **General information, not advice.** The tool says so on results.
- **Update list is short.** `latest_gst_updates` with `limit: 10` returned 5 entries on 2026-12-26.

## FAQ

### Do I need an API key or an account?

No. `initialize`, `tools/list` and eight `tools/call` requests answered keyless on 2026-12-26. The vendor page says no sign-in is needed, and the server never asks for a GST portal password, OTP or EVC code.

### Which returns does the step guide cover?

GSTR-1 and GSTR-3B, with 9 steps for GSTR-3B, the portal screen text and the GSTN manual link for each step. The due-date calendar covers the other returns (GSTR-5, 6, 7, 8, 9, 9C, IFF, PMT-06, CMP-08).

### Does it file my return?

No. The person logs in and files on gst.gov.in; the tools describe the screen and check figures. The request tool only asks the site's consultants to call back.

### Where do the rates come from?

CBIC rate notifications: 9/2025-CT(Rate), 10/2025-CT(Rate) and 11/2017-CT(Rate), each result carrying the notification name.

## Related guides

- [AI2Fin Tax MCP - Global Tax Rates for 50+ Countries](/hermes/mcp/servers/external/ai2fin-tax-mcp/)
- [Acquill Canadian Tax MCP - CRA Guidance and Dated Rates](/hermes/mcp/servers/external/acquill-canadian-tax-mcp/)
- [Imperio MCP - Italian Tax & Compliance Tools](/hermes/mcp/servers/external/imperio-mcp/)
- [After All Taxes MCP - US Take-Home Pay by Jurisdiction](/hermes/mcp/servers/external/afteralltaxes-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
