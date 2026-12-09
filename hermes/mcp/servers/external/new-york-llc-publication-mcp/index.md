---
title: "New York LLC Publication MCP - 62 County Fees"
description: "Every New York LLC must publish a notice in two county newspapers for six weeks. Get the county clerk, the all-in fee and a filing package check."
category: "Compliance"
stars: "n/a (hosted vendor endpoint, no account and no key)"
added: 2026-12-08
source: "chatmcp/mcpso issue #9263 (December 9, 2026 filing); POST initialize, tools/list and four tools/call requests on https://mcp.llcpublishers.com/v2 read 2026-12-09 at 04:02Z; registry record com.llcpublishers/ny-llc-publication; vendor pages llcpublishers.com and /learn/free-ny-llc-publication-tool-for-ai-assistants"
relevance: "★★☆"
tags: [mcp, discovery, sweep, evening, llc, business-formation, compliance, new-york, county-clerk, legal-notice, keyless, remote-mcp]
last_updated: "2026-12-08"
---

# New York LLC Publication MCP

**The step founders discover after they have already formed the LLC: New York makes every new LLC publish a legal notice in two newspapers, in the county where the LLC sits, for six consecutive weeks, and suspends its authority to do business if proof is not filed within 120 days.** This server answers the county question, the fee question and the notice-content question without an account, and it will check a draft notice or a filing package against what the statute lists.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://mcp.llcpublishers.com/v2
Auth:          none (public, read-only)
Tools:         9
Protocol:      2025-06-18, capabilities: tools
Registry:      com.llcpublishers/ny-llc-publication
Operator:      LLC Publishers (llcpublishers.com), a NY LLC publication filing service
Source:        New York LLC Law Sections 206, 802, 1203 and 1306, and county clerk records for all 62 counties
```

## The handshake, measured

`initialize` with no credential answered **200** as **new-york-llc-publication** version **1.0.0** on protocol **2025-06-18** with `tools` as the only capability, delivered as a server-sent event. `tools/list` returned **9** tools in the same response frame.

| Tool | What it does |
|---|---|
| `llc_publication_check_requirements` | The statutory requirement by county and entity type, including the exemption list and the consequence of missing the 120-day window |
| `llc_publication_get_county_pricing` | The all-inclusive price for one county, or two counties side by side |
| `llc_publication_get_county_info` | The county clerk's office and, outside New York City, the newspapers on the Comptroller list |
| `llc_publication_get_process_guide` | The process from clerk designation to the Department of State response |
| `llc_publication_answer_question` | FAQ answers about solicitation letters, deadlines and forms |
| `llc_publication_get_started` | How an order works, for a domestic or a foreign LLC |
| `llc_publication_generate_ad_text` | Drafts the notice from the LLC's details as a template |
| `llc_publication_verify_ad_compliance` | Checks a notice the owner already has against the statute's items |
| `llc_publication_verify_filing_package` | Checks a Certificate of Publication package for completeness |

## Four calls driven

**The requirement, with the citation.** `llc_publication_check_requirements` for Kings County, domestic LLC, returned Section **206** as the domestic rule, **802(b)** for foreign LLCs, **1203** for PLLCs and **1306** for foreign PLLCs; two newspapers, one daily and one weekly, designated by the county clerk; **six consecutive weeks**, once per week; notarized affidavits of publication; then a Certificate of Publication with the Department of State on Form **DOS-1708-f** for a domestic LLC (**1707-f** foreign, **1709-f** PLLC, **1710-f** foreign PLLC) filed within **120 days** of the formation date. Single-member LLCs and inactive LLCs are both covered, the only exemption named is theatrical production companies, and the penalty is stated in the statute's words: after 120 days the LLC's authority to *carry on, conduct or transact any business in this state* is suspended, while the LLC is not dissolved.

**The county office, by name.** `llc_publication_get_county_info` for Kings returned the all-inclusive price of **$1,475** for a domestic LLC and **$1,975** for a foreign one, the note that Manhattan, Brooklyn, Queens and the Bronx have no pre-set newspaper list because the clerk designates newspapers per LLC, and the clerk's office: Hon. Nancy T. Sunshine, **(347) 404-9772**, KCClerk.LLC@nycourts.gov, **360 Adams Street, Room 189, Brooklyn, NY 11201**, weekdays 9:00am to 4:00pm.

**Two counties compared, and what the price covers.** `llc_publication_get_county_pricing` returned Kings at **$1,475** against New York County at **$1,795** for a domestic LLC, with a foreign LLC adding **$500** for the longer notice under Section 802. The price block lists what is included: publication in **2** clerk-designated newspapers for **6** consecutive weeks, collection of notarized affidavits, filing of the Certificate of Publication on Form DOS-1708-f, and the **$50** state fee.

**A notice, assembled from the statute's item list.** `llc_publication_generate_ad_text` for a sample LLC in Kings returned the item table the statute requires and then the assembled paragraph: *Notice of formation of ... Articles of Organization filed with the Secretary of State of NY (SSNY) on 2026-11-20. Office location: Kings County. SSNY designated as agent of the Limited Liability Company (LLC) upon which process against it may be served. SSNY shall mail a copy of process to: ... Purpose: Any lawful purpose.*

## Why this matters for operators

Formation is where most operators stop reading. Publication is a separate, county-specific, one-time obligation with a hard deadline, and the cost varies by more than four times across the state.

- **The fee is a county question, not a state question.** The same domestic LLC costs **$1,475** in Kings and **$1,795** in Manhattan, and the tool prices any of the 62 counties.
- **The deadline is measured from formation.** 120 days, and the penalty is a suspension of the LLC's authority to transact business rather than a fine, which is the detail that turns a form into a business interruption.
- **The notice text is checkable.** A draft notice can be tested against the statutory items, and so can the package going to the Department of State, before a newspaper prints it.
- **No account, no key.** An operator or an agent can ask the question and get the clerk's contact and the price in one call.

## Limits recorded

- **Prices are the vendor's own.** The tool quotes LLC Publishers' all-inclusive total per county, which starts at **$395** and is highest in the New York City boroughs; it is not a statewide published schedule, and the newspaper rates behind it are the cost driver.
- **Four of the nine tools were not driven.** `verify_ad_compliance`, `verify_filing_package`, `answer_question` and `get_process_guide` are described from their schemas; the four calls in this guide are the evidence.
- **The newspaper list is incomplete by design in New York City.** In Manhattan, Brooklyn, Queens and the Bronx the clerk assigns newspapers individually, so the county page cannot name them in advance.
- **It is not legal advice.** The endpoint says so on every substantive answer, and the notice template carries bracketed placeholders for anything not supplied.
- **Publication is not ordering.** The server explains and drafts; the publication itself is a service the operator buys, and the guide does not price any competitor against it.

## FAQ

### Does New York LLC Publication MCP need a key?

No. `initialize`, `tools/list` and all four calls in this guide answered without a credential on 2026-12-09.

### Which LLCs have to publish in New York?

All domestic LLCs under Section 206, foreign LLCs after their Application for Authority under 802(b), PLLCs under 1203 and foreign PLLCs under 1306. Single-member and inactive LLCs included. The only exemption named is theatrical production companies.

### What happens if the 120-day deadline is missed?

The statute suspends the LLC's authority to carry on, conduct or transact business in the state. The LLC is not dissolved and existing contracts are not invalidated, but its authority is suspended until the certificate is filed.

### How much does publication cost?

It depends on the county the LLC listed. Measured on 2026-12-09: **$1,475** in Kings County and **$1,795** in New York County for a domestic LLC, with a foreign LLC adding **$500**. The price includes two newspapers for six weeks, the affidavits, the certificate filing and the **$50** state fee.

## See Also

- [LLCformation.cc: US LLC and C-Corp Fees, Sourced](/hermes/mcp/servers/external/llcformation-mcp/) - the filing fee and annual cost by state, before formation
- [Signay MCP - US Company Formation Costs for Founders Abroad](/hermes/mcp/servers/external/signay-mcp/) - what a non-US founder pays over the first years
- [Hong Kong Company MCP - 3.94M Companies Registry](/hermes/mcp/servers/external/hongkong-company-mcp/) - the same formation-and-filing picture for Hong Kong
