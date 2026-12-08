---
title: "PeerSpot MCP - B2B Software Reviews for Agents"
description: "Keyless MCP over PeerSpot's published B2B software reviews: category rankings, product pros and cons, structured review bodies and PDF reports."
category: "Procurement"
stars: "n/a (hosted vendor endpoint, no key needed)"
added: 2026-12-08
source: "mcp.so /feed arrival 12/08/2026, 08:21 AM UTC (December 8, 2026 night sweep); POST initialize, tools/list and eight tools/call requests on https://www.peerspot.com/mcp read 2026-12-08 at 10:08Z; vendor API docs https://www.peerspot.com/public-api-docs"
relevance: "★★★"
tags: [mcp, discovery, sweep, night, software-reviews, procurement, vendor-selection, crm, peer-review, keyless, remote-mcp]
last_updated: "2026-12-08"
---

# PeerSpot

**The review evidence behind a software choice, in a shape an agent can quote: who ranked where in a category, what buyers actually praise and complain about, and the full structured body of each review.** Six keyless tools over PeerSpot's published B2B reviews, with an author, a date and a URL on every row so a claim can be traced back.

```text
Server type:   Remote, Streamable HTTP (stateless, no session id issued)
Endpoint:      https://www.peerspot.com/mcp
Auth:          none
Tools:         6 (list_categories, show_category, get_product_profile, compare_products, fetch_product_reviews, get_report)
Protocol:      2025-06-18, capabilities: tools, prompts, resources, logging
Publisher:     PeerSpot (peerspot.com), API docs at /public-api-docs
```

## The handshake, measured

`initialize` with no credential answered **200** as `peerspot` version **1.0.0** on protocol **2025-06-18**, no session id, with four capabilities (`tools`, `prompts`, `resources`, `logging`). `tools/list` answered **200** with exactly **six** tools. The server ships an output-format instruction of its own: present each review as its highlight quote, the author, the author's info, the score and the review URL.

| Tool | Arguments | What it returns |
|---|---|---|
| `list_categories` | optional `parent_id` | the category tree one level at a time, with a subcategory count per row |
| `show_category` | `category`, optional `limit` | product count plus ranked products with rating, review count, rank and mindshare with year over year change |
| `get_product_profile` | `product` (name, alias or id) | rating, review count, AI summary of pros and cons, target company sizes and industries, category ranks |
| `compare_products` | `products`, 2 to 5 | head to head ratings, review counts, AI comparison and shared categories |
| `fetch_product_reviews` | `product_or_vendor_names`, date range, rating bounds, countries | full review objects with the structured body |
| `get_report` | `type`, `name` or `products` | a download link for the PeerSpot PDF report |

## Eight calls, and the payload that matters

**The category tree.** `list_categories` returned the top level with subcategory counts, from Application Development Software (id **1552**, 4 subcategories) through Cybersecurity (id **1906**, 7) to Data Management (id **1604**, 6).

**A category ranked, with the number that moves.** `show_category` on `CRM` returned `productCount` **228** and the top five: Zoho CRM rank **1**, rating **4.1** over **11** reviews, mindshare **2.2** against **1.5** a year ago (**+46.0** percent); Microsoft Dynamics CRM rank 2 at **3.9** (**3.1**, **+9.3**); Salesforce Sales Cloud rank 3 at **4.2** (**2.7**, **+16.2**); LeadSquared rank 4 at **4.0** (**+43.0**); monday.com rank 5 at **4.7** with mindshare **1.2** against **1.3** (**-8.2**). A rating alone would have put monday.com first; the rank and the mindshare direction are the parts that make the board readable.

**A profile, by id.** `get_product_profile` on `19049` returned Zoho CRM at **4.1** over **11** reviews with an AI summary of pros (customisability, automation, integration, affordability) and cons (support hard to reach, integration and scalability limits, duplicate handling, weak forecasting), plus target company sizes and industries and the category ranks with the products above it.

**The same call by name, and the edge it has.** `get_product_profile` on `HubSpot` resolved to **HubSpot Service Hub** (id **35103**) and returned `rating: null`, `reviewCount: 0` and empty pros and cons, because that specific product carries no reviews yet. Nothing in the response says "you may have meant a different HubSpot product", so an agent that asks by brand name can quote an empty profile as if it were the product's standing. Resolve by id from `show_category` or use the exact product name.

**A comparison, and why it came back empty.** `compare_products` on HubSpot, Salesforce and Zoho CRM returned rating **4.1** for Zoho CRM and **3.9** for Salesforce - and resolved Salesforce to product **39005**, not the Sales Cloud record **18219** that tops the CRM category - with `comparisons: []` and `sharedCategories: []`. Three products from different categories have no head to head to summarise, and the tool returns empty arrays rather than an invented one.

**A filter refusal that names the field.** `fetch_product_reviews` with a `product` argument returned "object property at `/product` is a disallowed additional property", which is a strict schema and a usable message; the real argument is `product_or_vendor_names`.

**Twelve reviews, 55,094 bytes, every field structured.** `fetch_product_reviews` on `Zoho CRM` with `min_review_rating: 4` returned **12** reviews. Each is an object with a title, a `rating` string (`4.0`, `4.5`), `published_at` (`Jul 31, 2026`), `author_name`, `author_info` (`Product Marketing Manager at Data Driven Investor`), `author_industry`, a per review URL, `highlights`, and a body split into thirteen fields: `use_case`, `valuable_features`, `use_of_solution`, `stability_issues`, `scalability_issues`, `customer_service`, `previous_solutions`, `ROI`, `setup_cost`, `alternate_solutions`, `other_advice`, `deployment_model`, `cloud_provider`. Two flags ride along per review, `author_agreed_to_be_a_reference` and `author_can_be_contacted_by_vendor`; the contact fields themselves (`author_email`, `author_phone`) were null in the rows returned.

**A report you can hand to a person.** `get_report` with `type: category` and `name: CRM` returned `CRM Report` with a download URL carrying its own token and `updatedAt` **2026-11-22T09:33:10Z**, which is the age of the PDF and belongs in any quote from it.

## Why this matters for operators

Software selection is where a confident answer is easiest to fake: a rating with no sample size, a comparison with no category basis, a review with no author.

- **Rank, rating and review count travel together.** monday.com leads on rating (**4.7**) and sits fifth on rank with mindshare falling **8.2** percent, and only the three numbers together say that.
- **The review body is pre-structured.** Use case, valuable features, stability, scalability, support, previous solution, ROI and setup cost are separate fields, so an agent can quote the part that answers the question instead of summarising a wall of text.
- **Every row carries a URL and a date.** "Jul 31, 2026" and a `product_reviews/<id>` link is the difference between a citation and a claim.
- **A report link with a timestamp** is the artefact for a person who will not read JSON.

## Limits recorded

- Read only. No account, no key, nothing written; all eight calls above were keyless on 2026-12-08.
- **Name resolution is literal.** `HubSpot` resolved to HubSpot Service Hub with zero reviews, and `Salesforce` resolved to product 39005 rather than Sales Cloud 18219. Resolve products through `show_category` ids before quoting a profile.
- **Comparisons can be empty by construction**, and an empty `comparisons` array is a real answer about category overlap, not a failure to fetch.
- The review corpus is PeerSpot's own collected base (the tool exposes `campaign_ids`, which implies vendor-run collection campaigns), so a review count is the size of that base, not the market's.
- The PDF report link is a tokenised static file; its `updatedAt` was **2026-11-22** at the time of this pass.
- Nothing here is a pricing guarantee: list prices live on the vendors' pages, and this catalog carries the pricing surface separately.

## FAQ

### Does PeerSpot MCP need an API key?

No. `initialize`, `tools/list` and all six tools answered without a credential on 2026-12-08, including a 55 KB review payload.

### Why did a brand name return a product with zero reviews?

Because the name resolved to one specific product record. `HubSpot` resolved to HubSpot Service Hub, which carried no reviews at the time, and the response did not flag the ambiguity. Take product ids from `show_category` or pass the exact product name.

### What does one review look like?

A title, a rating string, a published date, the author's name, role and industry, a per review URL, a highlights quote and a body split into thirteen fields from use case and valuable features through stability, scalability, customer service, previous solutions, ROI, setup cost and deployment model.

### Can it produce a document rather than JSON?

Yes, with `get_report`. A category request returned a titled PDF download URL and the date the file was last rebuilt (**2026-11-22**), which should be quoted with any figure taken from it.
