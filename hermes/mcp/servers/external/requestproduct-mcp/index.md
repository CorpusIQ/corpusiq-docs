---
title: "RequestProduct - Product Picks From Real Requests"
description: "Six keyless tools search a community product directory: what people asked for, what they were sold, and the vote counts, with no account needed."
category: "Business Operations"
stars: "n/a (hosted, free to read, API key only for writes)"
added: 2026-12-04
source: "https://www.requestproduct.com/mcp probed keylessly on 2026-12-04 at 11:05 MST with initialize, tools/list and fourteen tool calls; registry com.requestproduct/product-finder read the same hour; site and /agents page read the same hour; chatmcp/mcpso filing #8866"
relevance: "★★"
tags: [mcp, discovery, supplement, product-research, software-selection, demand-data, keyless, remote-mcp]
last_updated: "2026-12-04"
---

# RequestProduct

**Ask a model to recommend software and it answers from what it read during training, which is a list of famous products. This server answers from a directory where people wrote down what they needed and other people answered with what they actually used - 508 requests across 27 categories, each with the products suggested, the votes and whether the asker accepted an answer.**

That is a different kind of evidence. A recommendation from training data is a popularity claim. A request thread with three suggested products and zero accepted answers is a record of demand that nobody solved yet, which is the more interesting half for anyone deciding what to build.

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://www.requestproduct.com/mcp
Auth:          none for the six read tools; a personal API key for the nine account tools
Registry:      com.requestproduct/product-finder
Announced as:  requestproduct 1.1.0, protocol 2025-06-18
Tools:         15 (tools/list answered 200)
Rate limits:   none observed across fourteen calls in one session
```

## The handshake, measured

A keyless `initialize` answers **200** as `{"name": "requestproduct", "title": "RequestProduct", "version": "1.1.0", "websiteUrl": "https://www.requestproduct.com"}` on protocol **2025-06-18**, with the tools capability and `listChanged` false. No session header is issued, so every call is a plain POST. The instructions string sets the citation contract in the server's own words: *cite the product website and the RequestProduct page*, *only post, comment or vote when the user asked you to, and disclose affiliation when suggesting your own product*.

## The fifteen tools

| Tool | Key needed | What it answers |
|---|---|---|
| `suggest_products` | no | products that fit a described need, ranked by relevance and by how many real requests they have solved, each with a website, a RequestProduct page and the related requests |
| `search_requests` | no | requests matching a query, with solution counts, tags, upvotes and dates |
| `list_requests` | no | requests by `newest`, `trending` or `unsolved`, filterable by a category or tag, paged by offset |
| `list_categories` | no | the 27 categories with a request count on each |
| `get_request` | no | one request with every suggested product, the reasoning paragraph per product, votes and tags |
| `get_product` | no | one product record: description, website, page, `verified` flag and requests solved |
| `my_activity` | yes | your own requests and the replies to them |
| `whoami` | yes | which account the key belongs to |
| `post_request`, `suggest_solution`, `comment`, `upvote_request`, `upvote_solution`, `accept_solution`, `submit_product` | yes | the write path |

Eight of the fifteen carry `readOnlyHint: true`; the six that need no credential at all are the six that matter for an unattended agent.

## Driven, not described

**A need, in plain words.** `suggest_products` on *invoice generator for freelancers* returned **AND CO** (by Fiverr) and **Bonsai** tied at relevance **7.05**, each with `requests_solved: 3` and the same three related requests attached, then **Invoice generator** at `invoice.app` with `requests_solved: 0`. The ranking is not alphabetical or sponsored in any visible way: the two products that solved three real requests sit above a product that solved none.

**Demand, read as data.** `list_categories` returned **27** categories summing to **508** requests, concentrated in **Productivity 201**, **Ecommerce 136**, **SaaS 81** and **Finance 81**, with nine categories at zero. `list_requests` on `trending` led with a **hiking apps** request at **120** upvotes and **5** solutions, solved, and **browser automation** at **120** upvotes and **5** solutions, solved. `list_requests` on `tag: "Finance"` returned pages of *Looking for a finance tool*, *What's the best finance product?* and *Need a product that manages subscriptions*.

**One thread, opened.** `get_request` on the request *Is there a directory of trustworthy MCP servers I can install safely?* returned three suggested products, every one of them attributed to `suggested_by: "RequestProduct_Team"`: **Docker MCP Catalog and Toolkit**, **Official MCP Registry** and **Glama**, each with a paragraph of reasoning - Docker for container isolation and signed images, the registry for namespace verification through GitHub and DNS, Glama for per-server security and licence scorecards. The request itself is marked *Curated by the RequestProduct team from public demand*, and it is one of exactly **two** requests posted on **2026-12-04**, both at **15:07Z**.

**The write path, refused cleanly.** `upvote_request` without a key returns `isError: true` with a single actionable line: *This action needs a RequestProduct API key. Sign in at https://www.requestproduct.com, open Settings > API keys, create a key, and send it as Authorization: Bearer...*. No stack trace, no silent success.

## Why an operator would keep it

- **Software selection with a paper trail.** Every suggestion carries the product page, the website and the requests it has solved, so a shortlist can be assembled and cited rather than recalled.
- **Demand signals for a product decision.** The `unsolved` sort and the solution counts show what people asked for and nobody answered, which is the cheapest customer-development input there is.
- **Read-only by default.** The six keyless tools cannot write, and the write tools refuse without the account's own key.

## Limits recorded

- **The corpus is thin at the top and old underneath.** Paging the **100** newest requests, **54** are dated **2025-12-25**, **33** dated **2025-12-14** and one **2025-12-17**, while the whole October to December 2026 stretch holds **12**; **13** of the 100 carry a templated title (*Product that does X*, *What's the best X product*). Treat the directory as a seeded corpus with a live trickle, not a firehose.
- **`unsolved` is narrower than the label.** The `unsolved` sort returns exactly **one** request (a blood-alcohol estimator, zero solutions, posted 2026-10-03) although the newest page carries several requests with `solved: false`. The filter appears to mean *zero solutions*, not *unresolved*.
- **`limit` above 25 is silently capped.** `list_requests` with `limit: 30` answered **25** rows with `limit: 25` echoed and no error, so page with `offset` rather than trusting the argument.
- **Team curation is labelled but not separated.** A request can be written by the RequestProduct team rather than a user, and the only signal is a sentence at the end of the description plus the `RequestProduct_Team` author on the suggestions.
- **Writes need an account, per tool.** There is no read scope for the account tools: `whoami` and `my_activity` want the key too, so an unattended agent stays on the six public reads.

## Connect it

```
claude mcp add --transport http requestproduct https://www.requestproduct.com/mcp
```

Or in a JSON client:

```json
{
  "mcpServers": {
    "requestproduct": {
      "type": "http",
      "url": "https://www.requestproduct.com/mcp"
    }
  }
}
```

For the write tools, add `Authorization: Bearer <key>` from Settings > API keys on the site.

**See also:** [Registry MCP - Company Registry Data for AI Agents](/hermes/mcp/servers/external/registry-mcp/), [SaaS & AI Pricing API MCP - Competitive Intelligence](/hermes/mcp/servers/external/saas-pricing-mcp/)
