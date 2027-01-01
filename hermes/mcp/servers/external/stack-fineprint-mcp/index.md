---
title: "Stack Fineprint MCP - Verified First-Year SaaS Costs"
description: "Keyless MCP with audited first-year costs, hidden fees and quoted renewal terms for 14 B2B SaaS tools, with cheaper alternatives ranked by cost."
category: "Finance / SaaS Procurement"
stars: "n/a (hosted, keyless, no repository published with the listing)"
added: 2027-01-01
source: "mcpservers.org sitemap servers/21 arrival slug stackfineprint-com-mcp stamped 2027-01-01T00:27:52.428Z, read 2027-01-01 10:00Z; POST https://stackfineprint.com/api/mcp initialize 200, tools/list 4 tools, tools/call driven 6 times the same hour; stackfineprint.com/mcp read the same hour"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, saas, procurement, pricing, renewal, contracts, keyless, remote, finops]
last_updated: "2027-01-01"
---

# Stack Fineprint MCP

**The list price on a pricing page is not the first-year bill. This server keeps a read-only directory of 14 B2B software vendors where every figure is the True Year-1 cost after required onboarding fees and usage charges, every trap is quoted from the vendor's own pricing page or contract, and cheaper alternatives come ordered by verified first-year cost. No key, no account.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://stackfineprint.com/api/mcp
Auth:          none (keyless, read-only)
Tools:         4 (list_saas_tools, get_saas_dossier, compare_year1_cost, get_renewal_terms)
serverInfo:    stack-fineprint 1.0.0, protocol 2025-06-18
Data:          Stack Fineprint directory, verifiedDate 2026-12-21, USD (hosting and accounting in GBP)
Vendor:        Stack Fineprint (stackfineprint.com)
```

## The handshake, measured

`POST https://stackfineprint.com/api/mcp` with a JSON-RPC `initialize` and no credential answered **HTTP 200** as `stack-fineprint` **1.0.0** on protocol **2025-06-18**, capabilities `tools` with `listChanged: false`. `tools/list` returned the **4** tools: `list_saas_tools`, `get_saas_dossier`, `compare_year1_cost`, `get_renewal_terms`, all `readOnlyHint: true`. Responses carried both a text block and `structuredContent`. The server's instructions say to call `list_saas_tools` first, then one of the other three.

## The catalog: 14 vendors, two bases in USD, four in GBP

`list_saas_tools` with no filter returned `count: 14` at `verifiedDate` **2026-12-21**. Six carry a default first-year scenario in USD and eight carry plan data without one:

| Slug | Category | Default scenario | Headline year 1 | True year 1 | Traps | Alternatives |
|---|---|---|---|---|---|---|
| hubspot | CRM & Marketing | Marketing Hub Professional, 5 seats, 2,000 contacts | $9,600 | $13,680 | 11 | 4 |
| zendesk | Helpdesk | Suite Team, 5 agents | $3,300 | $3,300 | 9 | 4 |
| mailchimp | Email Marketing | Mailchimp Standard, 1,000 contacts | $540 | $540 | 7 | 4 |
| intercom | Customer Support & Messaging | Advanced, 5 seats, 500 Fin outcomes/mo | $5,100 | $11,040 | 6 | 4 |
| klaviyo | Email & Ecommerce Marketing | Klaviyo Email, 10,000 active profiles | $1,800 | $1,800 | 6 | 4 |
| docusign | E-Signature & Agreements | eSignature Standard, 5 users, annual billed monthly | $1,500 | $1,800 | 6 | 4 |

The other eight: SiteGround and Hostinger (Web Hosting), WP Engine and Kinsta (Managed WordPress Hosting), verified **2026-12-27** with intro and renewal prices per plan; Xero, QuickBooks Online, Sage Accounting and FreshBooks (Accounting, currency GBP). A `category` filter is a case-insensitive substring: `CRM` returned only HubSpot. Unknown slugs are refused cleanly: `get_saas_dossier` with `not-a-vendor` answered `isError: true` and `Unknown slug 'not-a-vendor'. Available slugs: hubspot, zendesk, mailchimp, intercom, klaviyo, docusign, siteground, hostinger, wp-engine, kinsta, xero, quickbooks-online, sage-accounting, freshbooks`.

## The dossier and the year-one arithmetic

`get_saas_dossier` returns a JSON dossier with `schemaVersion` 1.0, `verifiedDate`, `officialPricingUrl`, `officialTermsUrl`, `anchorPlans` with what each includes and the vendor's own notes, `pricingModel`, `trueYear1CostScenarios`, `renewalAndLockInTraps`, `cheaperAlternatives`, an `agentSummary`, `dataGaps` and `disclosures`. A `section` argument reads one part at a time.

`compare_year1_cost` is the arithmetic done for the buyer. For Intercom's default scenario (`advanced-5seats-500fin`) it returns the two line items with their sources and formulas: Advanced seats **5 x $85 x 12 = $5,100** and Fin AI Agent **500 x $0.99 x 12 = $5,940**, a True Year-1 total of **$11,040** against the **$5,100** headline. Then the alternatives in cost order: Crisp Essentials **$1,140** a year (saves $9,900, 89.7%), Help Scout **$2,700** (75.5%), Freshdesk **$3,300** (70.1%), Tidio **$3,600** (67.4%), each with its pricing basis, tradeoffs and reference links. The response carries an `independence` statement: "Independent editorial comparison. Vendor links are plain official URLs; no paid placements influence which alternatives appear or how they are ordered."

## The renewal terms are quotes, not summaries

`get_renewal_terms` for HubSpot returned **count: 11** traps, every one `quoteType: exact`, with `quote`, `clauseReference`, `sourceUrl`, `verifiedDate` and a `buyerAction`. The eleven: the required $3,000 one-time Professional Onboarding fee on Marketing Hub Professional ("Cost shown does not include the required, one-time Professional Onboarding for a fee of $3,000."), the $1,500 onboarding fee on Sales Hub Professional, the 3-seat minimum with extra seats starting at $45/mo, automatic marketing-contact tier upgrades, no contact-tier downgrade mid-contract, no downgrades during the current term, the annual commitment on Professional, automatic renewal, the notice window (auto-renewal must be switched off in Account & Billing before the deadline), fee increases at renewal up to the then-current list price, and the data-export limits after cancellation.

## The shelf reading

The SaaS cost shelf here is carried by [Stackcut MCP](/hermes/mcp/servers/external/stackcut-mcp), which re-costs plans and models alternatives from public list prices across 17 tools. Stack Fineprint is the adjacent product on a different source: a contract-and-pricing dossier where each trap is a quoted sentence from the vendor's own page or terms, the true year-one total is itemised, and alternatives are ordered by verified cost. [SOC 2 Cost MCP](/hermes/mcp/servers/external/costofsoc2-mcp) prices one specific purchase (the audit and its Year 2 renewal). No earlier guide in the tree quoted renewal clauses as evidence per vendor.

## Limitations

- **14 vendors.** Coverage is the directory's 14 slugs, six with a default scenario; the accounting four are priced in GBP.
- **USD and GBP only.** Naming and scope come from the vendor pages; prices are modeled, so read `verifiedDate` before quoting.
- **`trueYear1Total` equals the headline where the vendor has no hidden fee.** Zendesk, Mailchimp and Klaviyo returned zero difference; that is a result, not a gap.
- **No purchasers' invoices.** Figures are verified from public pricing and legal pages, as `officialPricingUrl` and `officialTermsUrl` name.
- **Read-only.** The server has no write tools and holds no account.
- **Quotes age.** Each trap carries its own `verifiedDate` (HubSpot's **2026-12-20**); say when it was read.

## FAQ

### Is Stack Fineprint free and keyless?

Yes. `initialize`, `tools/list` and all four tools answered **200** with no credential and no session id. The server is read-only.

### Which SaaS vendors does it cover?

**14**: HubSpot, Zendesk, Mailchimp, Intercom, Klaviyo and DocuSign with first-year scenarios in USD; SiteGround, Hostinger, WP Engine and Kinsta for hosting; Xero, QuickBooks Online, Sage Accounting and FreshBooks for accounting, in GBP.

### What is True Year-1 cost?

The first-year total after the fees the headline price leaves out. HubSpot's Marketing Hub Professional scenario read **$9,600** headline against **$13,680** true, the **$4,080** gap being the $3,000 required onboarding fee and the included-seat and contact-tier rules. Intercom's Advanced scenario read **$5,100** against **$11,040**, with Fin AI Agent usage at $0.99 per outcome as its own line item.

### Are the renewal terms actual quotes?

Yes for every HubSpot trap read: each carries `quoteType: exact`, a verbatim `quote`, the `clauseReference` and the `sourceUrl` it came from.

### How are cheaper alternatives ranked?

By verified first-year cost. For Intercom, Crisp Essentials came first at **$1,140** a year (89.7% saving), then Help Scout $2,700, Freshdesk $3,300 and Tidio $3,600, each with tradeoffs listed and the plain official URL.

### What happens if I ask for a vendor it does not hold?

It refuses with a clear message and lists the 14 slugs it has.

## Related guides

- [Stackcut MCP - SaaS Cost Reduction for AI Agents](/hermes/mcp/servers/external/stackcut-mcp)
- [SOC 2 Cost MCP - Audit and Platform TCO](/hermes/mcp/servers/external/costofsoc2-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
