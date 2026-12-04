---
title: "XRechnung Pro - A German E-Invoice Created and Checked"
description: "Six keyless tools that build a valid XRechnung 3.0.2 UBL file and a ZUGFeRD PDF from structured data, run both through the official KoSIT validator, and hand back download links: three invoices a month free, no account."
category: "Finance & Accounting"
stars: "n/a (hosted; 3 invoices a month free, EUR 4.90 per 10, EUR 19 a year unlimited)"
added: 2026-12-04
source: "https://xrechnung-pro.de/mcp probed keylessly on 2026-12-04 at 03:10 MST: initialize, tools/list, get_account_status, two check_leitweg_id calls, one create_e_invoice and one validate_e_invoice; the returned XML and PDF downloaded and read; https://xrechnung-pro.de and https://github.com/xrechnung-pro/xrechnung-mcp; chatmcp/mcpso filing #8831"
relevance: "★★☆"
tags: [mcp, discovery, sweep, night, finance, invoicing, e-invoicing, xrechnung, zugferd, en16931, germany, keyless, remote-mcp]
last_updated: "2026-12-04"
---

# XRechnung Pro

**Every German business will have to receive e-invoices, and sending them means a file that passes the state's own validator or a portal rejects it. This server builds the file, runs it through KoSIT before handing it over, and returns both artefacts: the XML for the portal and a PDF that looks like a normal invoice.** It is the first endpoint in this catalog where a keyless call produced both files, with zero warnings, for free.

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://xrechnung-pro.de/mcp
Auth:          none for the free quota (3 invoices a month); API key optional
Registry:      de.xrechnung-pro/e-rechnung
Announced as:  xrechnung-pro 1.2.0, protocol 2025-06-18
Tools:         6 (tools/list answered 9,955 bytes)
Docs:          github.com/xrechnung-pro/xrechnung-mcp
Pricing:       free 3 a month; pack of 10 for EUR 4.90 net; Pro unlimited for EUR 19 net a year
```

## The six tools

| Tool | What it does |
|---|---|
| `create_e_invoice` | builds XRechnung 3.0.2 (UBL) **and** ZUGFeRD/Factur-X (EN 16931, PDF/A-3) from structured data, both validated with KoSIT before delivery |
| `validate_e_invoice` | checks an existing XRechnung XML (UBL or CII) or a ZUGFeRD PDF, free and unlimited |
| `check_leitweg_id` | structure and ISO 7064 Mod 97-10 check digits on the routing ID public authorities give |
| `get_account_status` | what the service does, current prices, how many free invoices are left |
| `start_purchase` / `get_purchase_status` | the agent-side purchase path, which returns the API key once paid |

`create_e_invoice` takes one nested object and covers the cases a real invoice hits: `typeCode` **380** invoice, **326** partial, **384** correction or cancellation (which needs the preceding number and accepts negative quantities to cancel), `taxMode` **standard**, **kleinunternehmer** (section 19 UStG), **reverse-charge** (13b), **eu**, **export**, plus `paymentTerms`, `skontoPercent`, `prepaid` and up to **200** lines with UN/ECE Rec 20 units. Missing fields come back as German messages to fix, not as a stack trace.

## Driven end to end

A test invoice was built with two lines at two VAT rates: **10 pieces at EUR 49.90 net at 19 percent** and **2 books at EUR 145.00 net at 7 percent**.

```
create_e_invoice -> HTTP 200
validation.available: true
validation.xrechnung: ok, scenario "EN16931 XRechnung (UBL Invoice)", warnings 0
validation.zugferd:   ok, scenario "EN16931 (CII)", warnings 0
totals: net 789.00, vat 115.11, gross 904.11, currency EUR
remaining free invoices this month: 2
links: pdf_url (ZUGFeRD) and xml_url (XRechnung), valid 30 minutes
```

Both files were downloaded before the links expired: the XML **5,324 bytes** and the PDF **40,805 bytes**. The XML carries the things a portal checks first:

- `CustomizationID` = `urn:cen.eu:en16931:2017#compliant#urn:xeinkauf.de:kosit:xrechnung_3.0`, which is the XRechnung 3.0 identifier, not a generic EN 16931 one
- `ProfileID` = `urn:fdc:peppol.eu:2017:poacc:billing:01:1.0`
- `InvoiceTypeCode` **380**, `DueDate` **2026-12-18**, `BuyerReference` filled from the invoice number
- two VAT breakdowns: **115.11 total**, made of **94.81** on a taxable amount of **499.00** and **20.30** on **290.00**, which is 19 percent and 7 percent exactly
- `PayableAmount` **904.11**, seller VAT ID as the accounting party's `CompanyID`, seller e-mail as the endpoint with `schemeID="EM"`

Re-validated on its own, the downloaded file came back `ok: true, verdict: "valid", format: "xrechnung-ubl", errors: [], warnings: []`. A 5,324-byte file that a second call accepts is the difference between a description of a validator and a validator.

The Leitweg-ID check behaves like a check: **04011000-12345-34** and **04011000-12345-33** both returned `valid: false` with the expected digits **03**, **04011000-12345-03** returned `valid: true`, and the unhyphenated **0401100001234503** was refused with the reason that a Leitweg-ID has two or three parts separated by hyphens.

## What it costs

`get_account_status` on a keyless client read **plan free, credits 0, free_remaining_this_month 3**, with the note that the free quota applies per internet connection when no key is present. The two products are a **10-invoice pack at EUR 4.90 net (EUR 5.83 gross)**, one-time, no subscription and no expiry, and **Pro at EUR 19 net (EUR 22.61 gross) a year** for unlimited invoices. Checking is free forever, which matters more than it sounds: a refused invoice costs a day, and validation costs nothing here.

## How it sits beside the other two German invoicing servers here

[Rechnungslotse](/hermes/mcp/servers/external/rechnungslotse-mcp/) covers the whole lifecycle with **18** tools and creates inside a connected business over OAuth; [Eleata](/hermes/mcp/servers/external/eleata-einvoice/) is validation across Peppol, XRechnung, Factur-X and UBL/CII. XRechnung Pro's distinct claim is narrow and measured: **creation with no account at all**, both artefacts per invoice, KoSIT run server-side, and a price per invoice low enough to justify using it once a quarter. Where an operator needs one invoice a month and has no accounting stack, this is the shortest path from a chat to a file a German public buyer will accept.

## Limits recorded

- **Germany only, and the free quota is per connection.** Three invoices a month without a key, tied to the internet connection rather than an account, so a shared office egress shares the quota.
- **The download links expire in 30 minutes.** The files are not stored for you: a workflow that fails to fetch them inside the window has to create again, and creating the same invoice number after a correction is stated to cost nothing.
- **One 502 on the validate tool.** The first `validate_e_invoice` call answered **502** with an empty body and the retry answered 200, so the free checking path has had at least one bad minute in this pass.
- **It is an invoicing primitive, not a ledger.** No customer records, no payment status, no reconciliation with a bank or an ERP.
- **The test invoice is a test invoice.** Example domains and a documented test IBAN were used; nothing was posted to any portal, so acceptance by a real buyer's system is not claimed.

## Connect it

```
claude mcp add --transport http xrechnung-pro https://xrechnung-pro.de/mcp
```

Or in a JSON client:

```json
{
  "mcpServers": {
    "xrechnung-pro": {
      "type": "http",
      "url": "https://xrechnung-pro.de/mcp"
    }
  }
}
```

**See also:** [Rechnungslotse MCP - German E-Invoicing](/hermes/mcp/servers/external/rechnungslotse-mcp/), [Eleata E-Invoice MCP](/hermes/mcp/servers/external/eleata-einvoice/)
