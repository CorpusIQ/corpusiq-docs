---
title: "ReadPing MCP - Track PDF Opens, Page Time and Approvals"
description: "Keyless MCP that turns a PDF into a tracked share link and returns opens, per-page read time, approvals and questions."
category: "Sales & Outreach"
stars: "n/a (hosted; source private per the filing)"
added: 2026-12-30
source: "chatmcp/mcpso issue #11082 filed 2026-12-31T00:07Z; POST https://getreadping.com/api/mcp initialized and driven keylessly 2026-12-31 04:06Z to 04:09Z (initialize, tools/list, list_readping_guides, create_tracked_pdf_link demoSample, create_tracked_pdf_link with a real one-page PDF, get_pdf_tracking_stats on the returned id, plus unknown id, missing docId, non-PDF payload and empty-arguments calls); getreadping.com read the same hour; official registry search for readping the same hour (com.getreadping/readping-mcp 1.0.0 isLatest)"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, pdf, document-tracking, proposals, read-receipts, keyless, remote]
last_updated: "2026-12-30"
---

# ReadPing MCP

**A PDF becomes one share link, and the sender reads back what happened next: how many times it was opened, how long each page held the reader, and whether the client pressed Approve or asked a question.**

```
Server type:   Remote, Streamable HTTP (JSON responses, stateless, no session id)
Endpoint:      https://getreadping.com/api/mcp
Auth:          none (free, no signup, no API key)
serverInfo:    readping-mcp 1.0.0, protocol 2025-06-18
Tools:         3 (create_tracked_pdf_link, get_pdf_tracking_stats, list_readping_guides)
Registry:      com.getreadping/readping-mcp 1.0.0 (isLatest at read 2026-12-31)
Vendor:        getreadping.com
```

## The handshake, measured

`POST https://getreadping.com/api/mcp` with a JSON-RPC `initialize` answered **HTTP 200** keylessly, with no session id and no `WWW-Authenticate` header, as **readping-mcp** version **1.0.0** on protocol **2025-06-18**.

The initialize instructions say: "ReadPing turns a PDF into a tracked share link and reports opens, page-by-page reading time, approvals and questions. No API key or signup is needed. There is no list-all tool: only a link id returned by create_tracked_pdf_link can be read."

## Three tools

| Tool | What it does | Required arguments |
|---|---|---|
| `create_tracked_pdf_link` | Uploads a PDF (base64, max 10 MB decoded, must start with `%PDF-`) and returns a link id, a share URL and a dashboard URL. `demoSample: true` creates a link to the built-in sample proposal | `pdfBase64` or `demoSample` |
| `get_pdf_tracking_stats` | Returns `totalOpens`, `totalPageEvents`, `approvals`, `questions`, `lastOpenedAt`, `totalReadMs`, `topPage` and a per-page `reached` / `readMs` / `dropPct` list for one link id | `docId` |
| `list_readping_guides` | Returns the docs URLs, the three pricing plans and the guide list | none |

## Driven calls, measured

**Sample link.** `create_tracked_pdf_link` with `demoSample: true` and a title returned `id: ft6ydd67`, `shareUrl: https://getreadping.com/v/ft6ydd67`, `dashboardUrl: https://getreadping.com/d/ft6ydd67`, `pageCount: 4`, `demo: true`.

**Statistics.** `get_pdf_tracking_stats` for that sample id returned `totalOpens: 3`, `totalPageEvents: 7`, `approvals: 0`, `questions: 0`, `totalReadMs: 168000`, `topPage: 1` and the four-page table: page 1 reached 3 with 54,000 ms and `dropPct: 33`; page 2 reached 2 with 53,000 ms and `dropPct: 50`; page 3 reached 1 with 33,000 ms; page 4 reached 1 with 28,000 ms. The response carries `demo: true`, so those numbers are the sample link's seeded reads, not a live recipient.

**A real upload.** A minimal one-page PDF sent as `pdfBase64` created `id: bsjnpn4w`, `pageCount: 1`, `demo: false`, with its own share and dashboard URLs.

**Refusals.** A payload that did not start with `%PDF-` answered `isError: true` with "Payload is not a valid PDF: the decoded bytes must start with %PDF-." An empty arguments object answered "Provide pdfBase64 (base64-encoded PDF, max 10 MB decoded) or demoSample: true." An unknown `docId` answered "No ReadPing link found for id \"nonexistent99\"." A `get_pdf_tracking_stats` call with no `docId` answered "docId is required: pass the id returned by create_tracked_pdf_link."

## What the vendor page states

getreadping.com shows three plans as returned by `list_readping_guides`: **Free** at $0 (up to 3 active PDFs, 25 MB per PDF, 7-day ping history, a ReadPing badge on the viewer, no signup), **Pro** at $9 a month (unlimited PDFs, page-by-page analytics, Slack and email pings, no badge, password and expiry, Approve / Ask buttons) and **Team** at $24 a month (5 seats, custom domain, 1-year analytics, replace the PDF keeping the link). The page says the share link and dashboard appear in about three seconds from a dropped file, that recipients open the link in a browser without downloading or logging in, and that at the bottom of every viewer the reader can press Approve or Ask a question without an account. Shared links are unlisted random URLs kept out of search engines and read activity appears only on the private dashboard. Pro adds password protection and a 7-day expiry.

## Why This Matters for Operators

A proposal, a quote or a contract sent as an email attachment has no receipt. ReadPing puts a read receipt on the document itself and returns the one number that matters: did the client open it, how far did they read, and did they press Approve.

- **Sales proposals:** one link per quote, then `get_pdf_tracking_stats` for opens, time per page and approval.
- **Client reporting:** send the monthly report as a link and see which section held attention.
- **Invoices and quotes:** the Approve button records a decision without an email reply.
- **Follow-up timing:** `lastOpenedAt` and `totalOpens` tell an operator whether a follow-up is due.
- **No account for the recipient:** the client opens a link in any browser and does not sign up.

## Integration with CorpusIQ

CorpusIQ connects an operator's own systems - Stripe, QuickBooks, GA4, the CRM - and returns the answer with its source cited. ReadPing adds the document layer beside that: an operator can pull a number from CorpusIQ into a proposal PDF, send it through ReadPing, and read the open and approval record next to the CRM deal. CorpusIQ's direct MCP requests fetch live and do not retain raw customer files or full connector response payloads; operational logs can retain query text, per-user tool-call metadata and bounded outcome summaries for up to 30 days, while optional indexed search and compliance receipts carry their own separate lifecycles. A document uploaded through `create_tracked_pdf_link` is stored by ReadPing on its own free or paid plan.

## Limitations

- **No list-all tool.** The instructions state that only a link id returned by `create_tracked_pdf_link` can be read; there is no tool to enumerate links.
- **Free plan caps.** 3 active PDFs, 25 MB per PDF and 7-day ping history; page-by-page analytics is listed under Pro.
- **The sample link is seeded.** The statistics for a `demoSample` link carry `demo: true`; treat them as a fixture, not a recipient.
- **Hosted only.** The filing says the source is private; no repository or local package was found.
- **PDF validation is shallow.** Only the `%PDF-` prefix was checked: a minimal hand-built PDF with a 1-page catalog was accepted as `pageCount: 1`.
- **Base64 payloads are sent inline.** A 10 MB PDF becomes roughly 13 MB of base64 in the JSON-RPC request.

## FAQ

### Does ReadPing MCP need an API key or signup?

No. `initialize`, `tools/list` and all three tools answered keylessly over Streamable HTTP with no account and no `WWW-Authenticate` header.

### Can I track a PDF without uploading one?

Yes. `create_tracked_pdf_link` with `demoSample: true` creates a link to ReadPing's built-in sample proposal (4 pages). Its statistics are the sample's seeded values and the response carries `demo: true`.

### Can I see how long a client spent on each page?

`get_pdf_tracking_stats` returns a `pages` array with `reached`, `readMs` and `dropPct` per page plus `totalReadMs` and `topPage`. The vendor page lists page-by-page analytics on the Pro plan.

### How large can the PDF be?

10 MB decoded per the tool schema, and the vendor page states 25 MB per PDF. The free plan allows 3 active PDFs and 7-day ping history.

### What happens when I pass a non-PDF file?

The call answers `isError: true` with "Payload is not a valid PDF: the decoded bytes must start with %PDF-." A missing payload answers "Provide pdfBase64 (base64-encoded PDF, max 10 MB decoded) or demoSample: true."

### Which plans exist?

Free at $0 (3 active PDFs, 25 MB, 7-day history, badge), Pro at $9 a month (unlimited, page-by-page analytics, Slack and email pings, password and expiry) and Team at $24 a month (5 seats, custom domain, 1-year analytics).

## Related guides

- [RelayPDF MCP - PDF Generation and Extraction](/hermes/mcp/servers/external/relaypdf-mcp)
- [Proposal.biz MCP - Business Documents for Agents](/hermes/mcp/servers/external/proposal-biz-mcp)
- [ctxt.io MCP - Auto-Expiring Share Links for Agent Output](/hermes/mcp/servers/external/ctxt-io-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
