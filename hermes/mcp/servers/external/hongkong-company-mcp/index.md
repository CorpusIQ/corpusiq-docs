---
title: "Hong Kong Company MCP - 3.94M Companies Registry"
description: "Look up any of 3.94M Hong Kong companies by name, CR number or BRN: status, registered office, ICRIS filings with prices and the annual return deadline."
category: "Compliance"
stars: "n/a (hosted vendor endpoint, no account and no key for 3 free lookups a day)"
added: 2026-12-08
source: "mcpservers.org sitemap arrival servers/86hc-compliance/hongkong-company-mcp in the December 8, 2026 evening pass; POST initialize, tools/list and eight tools/call requests on https://www.86hc.com/wp-json/hkquery/v1/mcp/rpc read 2026-12-09 at 04:00Z; registry records com.86hc/hongkong-company 1.1.0 through 1.4.0; vendor site 86hc.com"
relevance: "★★☆"
tags: [mcp, discovery, sweep, evening, company-registry, hong-kong, due-diligence, kyb, compliance, filings, keyless, remote-mcp]
last_updated: "2026-12-08"
---

# Hong Kong Company MCP

**The statutory record of a Hong Kong company, retrieved the way a bank or a buyer would retrieve it: the registry number, the registered office, the actual filed documents with their barcodes and prices, and whether the annual return is late.** Twelve tools run against 3.94M Hong Kong corporate records, and three company lookups a day need no key.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://www.86hc.com/wp-json/hkquery/v1/mcp/rpc
Auth:          none for 3 company lookups and 15 searches a day per IP; optional free key (hkq_live_...) lifts it to 20 lookups a day
Tools:         12
Protocol:      2025-06-18, capabilities: tools, resources, prompts
Registry:      com.86hc/hongkong-company, latest 1.4.0
Operator:      HC BUSINESS LIMITED (BRN 66820292), Licensed TCSP TC006431
Source:        Hong Kong Companies Registry (Cap. 622) and Business Registration Office (Cap. 310), via ICRIS
```

## The handshake, measured

`initialize` with no credential answered **200** as **Hong Kong Company** version **1.4.0** on protocol **2025-06-18**, declaring tools, resources and prompts. The `instructions` string names the operator and the licence, and states the trial terms before any tool is called: `search_companies` **15 free a day**, `batch_get_company_details` **3 free a day**, no key required.

| Tool | What it does |
|---|---|
| `search_companies` | Name keyword, 7-digit CR number or 8-digit BRN; `limit` and `lang` |
| `batch_get_company_details` | Full statutory profile for 1 to 10 companies: BRN, registered address, former names, verified document barcodes |
| `get_company_filings` | The catalogue of filed documents with form codes, filing dates and each document's price |
| `create_filing_order` | Order a registry PDF by barcode, paid through Stripe |
| `check_filing_order_status` | Payment and extraction status of an order |
| `manage_account_credits` | Remaining daily quota and paid credit balance, or a HK$ 100 credit purchase link |
| `assess_bank_account_eligibility` | Free: corporate bank account eligibility and tariff comparison |
| `submit_bank_account_application` | Free Stage 1 KYC pre-screening |
| `check_bank_application_status` | Pre-screening status, document count and remarks |
| `check_company_name_availability` | Free: proposed English and Chinese names against 3.94M records, with statutory fees |
| `inspect_annual_return_compliance` | Free: anniversary date, the 42-day NAR1 window, overdue tier and the government fee |
| `create_annual_return_order` | Order the NAR1 and BRC renewal with a service tier |

## Four calls driven

**A search returns the registry identity, not a marketing page.** `search_companies` on `Tencent` matched **26** companies and returned **3**: TENCENT LIMITED at CR **3315494**, status **Live**, incorporated **2023-09-06**, type *Private company limited by shares*; Tencent Music Entertainment Group at CR **F0030723**, a **Registered Non-Hong Kong Company**; and TENCENT MAP (HONG KONG) LIMITED at **3148400**. Each row carries the 86hc page in English, traditional and simplified Chinese.

**The profile carries the filings and their prices.** `batch_get_company_details` on `3315494` returned BRN **75683267**, governing law **Cap. 622**, the registered office at **ROOM 705, 7/F, GOLDEN DRAGON CENTRE, 38-40 CAMERON ROAD, TSIM SHA TSUI, KOWLOON**, **11** verified documents, and this quota line: `guest_ip_trial`, free daily limit **3**, remaining **2**.

**The filing catalogue is priced per document.** `get_company_filings` returned **11** documents for the same company, each with its barcode and price: Form NAR1 (2025) at barcode **23002526426** for **HK$ 28.00**, Form NR1 address change on 2025-08-19 at **HK$ 20.00**, Form ND4 secretary resignation and Form ND2A appointment on 2025-08-04, and the 2024 NAR1 at barcode **70004078036**.

**Compliance is computed, not described.** `inspect_annual_return_compliance` on `Tencent` resolved the anniversary to **2026-09-06** with a CR deadline of **2026-10-18** and a BRC deadline of **2026-10-06**, reported **52 days overdue, tier 2**, the last filed year as **2025** with the return filed **2025-09-29**, and quoted the government fee total of **HK$ 4,390** (CR **1,740** + BRC **2,650** including a **300** penalty) against a self-service tier total of **HK$ 4,690**.

**Name availability prices the incorporation.** `check_company_name_availability` on *CorpusIQ Holdings Limited* returned `overall_verdict: available`, CR compliance `pass`, a bank KYC score of **84** flagged *moderate* because the name contains "Holdings", a **25/35 character** wire-ready verdict, the statutory fee block for 2026/27 (CR e-registry **1,545**, paper **1,720**, BRC one year **2,350**, government total **3,895**), a HK$ 600 self-service tier at **4,495** total, and four suggested Chinese and English alternatives.

## Why this matters for operators

A Hong Kong counterparty is normally checked through a formation agent, a registry portal session, or a screenshot of a PDF. This is the same evidence as a tool call.

- **The registry number is the join key.** CR number, 8-digit BRN and exact name all resolve, which is what a KYB file needs before any document is ordered.
- **Prices are attached to documents.** A filing is quoted at its barcode with its Stripe price, so the cost of diligence is visible before it is spent.
- **Deadlines are computed from the anniversary.** The tool answers whether the annual return is late, by how many days and at which tier, rather than restating the rule.
- **Three lookups a day cost nothing.** An agent can verify a counterparty without an account, and the free key lifts the ceiling to 20.

## Limits recorded

- **Three company lookups a day per IP** without a key, 15 searches, and the quota is reported back on every detail call.
- **Two tools refused correctly typed input.** `assess_bank_account_eligibility` rejected `annual_turnover_usd` as an integer (*expected string*) and then rejected `has_mainland_entity` as a string (*expected boolean*), so the schema is typed exactly and an agent must pass a string for the amount and a real boolean for the flag.
- **Paid steps were not driven.** `create_filing_order`, `create_annual_return_order` and the bank application submit path all move money or open a human review, so their responses are documented from the tool schemas and not claimed as measured.
- **The profile is a holographic summary.** It returns status, address, former names and document references, not directors, shareholders or the UBO list itself; those sit behind the filing orders.
- **One database, one jurisdiction.** Hong Kong only, with mainland-entity and licensing questions answered by the KYC tools rather than by a second registry.

## FAQ

### Does Hong Kong Company MCP need an API key?

No for the trial tier. `initialize`, `tools/list`, `search_companies`, `batch_get_company_details`, `get_company_filings`, `inspect_annual_return_compliance` and `check_company_name_availability` all answered without one on 2026-12-09.

### Can it tell me whether a company's annual return is overdue?

Yes. `inspect_annual_return_compliance` returns the anniversary date, the CR and BRC deadlines, the overdue days with a tier label, the last filed year and barcode, and the government fee including any penalty.

### Can I get the actual filed documents?

`get_company_filings` lists them with form codes, dates, barcodes and prices, and `create_filing_order` orders a document by barcode through Stripe. The order path is documented here and was not paid in this pass.

### Is this the official registry?

No. It is a licensed corporate services provider reading the Companies Registry through ICRIS. The payload cites Cap. 622 and Cap. 310 and returns registry barcodes, so the underlying records are the official ones.

## See Also

- [Korea Business Verify MCP - Live KYB Checks](/hermes/mcp/servers/external/korea-business-verify/) - the same job for Korean entities
- [Japan Corporate Number and Invoice Check](/hermes/mcp/servers/external/japan-corporate-number-mcp/) - Japanese corporate numbers and invoice registration
- [VeraxGuard - Official Company Registry for Agents](/hermes/mcp/servers/external/veraxguard-mcp/) - the same registry surface for France
