---
title: "EcomEye MCP - Shopify Listings From Product Links"
description: "OAuth-gated MCP over an API that turns product links into complete Shopify listings with AI images, about six credits each."
category: "Commerce & E-Commerce"
stars: "0 (hosted remote, OAuth 2.1 with PKCE; 401 at initialize, chain walked 2026-12-23)"
added: 2026-12-23
source: "mcpservers.org sitemap addition ecomeye-mcp in the December 23, 2026 midday capture; official MCP registry com.ecom-eye/ecomeye 1.0.0 read 2026-12-23; https://api.ecom-eye.com/mcp probed 2026-12-23 (401 and WWW-Authenticate), protected-resource and authorization-server metadata read, POST /api/oauth/register returned 201, https://api.ecom-eye.com/openapi.json (44 operations) and https://ecom-eye.com read the same day"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, shopify, ecommerce, product-listings, oauth, remote, credits]
last_updated: "2026-12-23"
---

# EcomEye MCP

**Listing a product by hand takes the time: title, description, SEO meta, category, variants, prices and images, one product at a time. EcomEye takes a pasted product link (or a whole collection link) and returns a complete Shopify listing page with AI images, pulled into a Shopify store through the API. The MCP server carries every one of its 44 API operations as a tool.**

```
Server type:   remote Streamable HTTP
Endpoint:      https://api.ecom-eye.com/mcp
Auth:          OAuth 2.1 (authorization code + PKCE S256) or API key bearer
Scopes:        read, pages:write, batches:write, stores:write, templates:write
Tools:         44 (every API operation, by operationId)
API base:      https://api.ecom-eye.com/v1 (OpenAPI 3.1.1, title EcomEye API 1.0.0)
Website:       https://ecom-eye.com
Docs:          https://api.ecom-eye.com/docs · https://ecom-eye.com/guides/connect
Registry:      com.ecom-eye/ecomeye 1.0.0 (remote: https://api.ecom-eye.com/mcp)
Listed on:     mcpservers.org as servers/ecomeye-mcp (sitemap addition, December 23 2026 midday capture)
```

## The handshake, measured

`initialize` answered **401** with a `WWW-Authenticate` header pointing at the protected-resource document:

```
Bearer resource_metadata="https://api.ecom-eye.com/.well-known/oauth-protected-resource/mcp"
```

and a JSON body in the vendor's uniform error shape: `{"code":"unauthorized","message":"This request needs an API key or access token.","hint":"Send it as `Authorization: Bearer ...`","requestId":"req_435307f95b264ca2b5931cf9b35e8d43"}`.

The protected-resource document at that path answered **200**: `resource` = `https://api.ecom-eye.com/mcp`, `authorization_servers` = `["https://ecom-eye.com"]`, `scopes_supported` = `["read","pages:write","batches:write","stores:write","templates:write"]`, `bearer_methods_supported` = `["header"]`, `resource_name` = `EcomEye`.

The authorization server metadata at `https://ecom-eye.com/.well-known/oauth-authorization-server` answered **200** and names the whole chain: `authorization_endpoint` `https://ecom-eye.com/oauth/authorize`, `token_endpoint` `https://ecom-eye.com/api/oauth/token`, `registration_endpoint` `https://ecom-eye.com/api/oauth/register`, `revocation_endpoint` `https://ecom-eye.com/api/oauth/revoke`, `code_challenge_methods_supported` `["S256"]`, `grant_types_supported` `["authorization_code","refresh_token"]`, `token_endpoint_auth_methods_supported` `["none"]`. A `POST` to the registration endpoint returned **201 Created** with a `client_id` and the client name echoed back.

## What the server exposes: 44 tools

The API reference states it outright: every operation is also a tool of the MCP server at `https://api.ecom-eye.com/mcp`, with its `operationId` as the tool name. The public OpenAPI 3.1.1 document at `https://api.ecom-eye.com/openapi.json` (1,467,283 bytes) carries **44** operations, grouped by tag:

| Group | Ops | Examples |
|---|---:|---|
| Account | 4 | `get_account`, `update_connection`, `get_credits`, `estimate_credits` |
| Batches | 10 | `create_batch`, `list_batches`, `estimate_batch_credits`, `get_batch`, `list_batch_products`, `list_batch_angles`, `update_angle_selection`, `add_product_angle`, `confirm_batch_angles`, `generate_angle_pages` |
| Pages and media | 21 | `search_pages`, `get_page`, `update_page`, `regenerate_page`, `get_page_template`, `update_page_template`, `get_page_media`, `update_page_media`, `upload_page_images`, `generate_page_image`, `generate_variant_images`, `edit_page_image`, `regenerate_page_image` |
| Templates | 6 | `list_templates`, `create_template`, `get_template`, `update_template`, `archive_template`, `restore_template` |
| Stores and export | 3 | `list_stores`, `export_page`, `export_batch` |

Scope coverage across the 44: **19** operations carry `read`, **13** `pages:write`, **5** `batches:write`, **5** `templates:write` and **2** `stores:write`. Each operation also declares an `x-rate-limit` bucket (for example `dataRead`, `batchCreate`, `pageRegenerate`, `imageGenerate`, `export`).

## Credits and confirmation, from the API reference

- **One credit pays for everything:** a product page **2**, a page duplicated from an existing page of the same product **1**, an AI image **1**, a variant image **0.5**, angle suggestions **1 per product**. A complete listing is about **6** credits (1 page, 3 AI images, 2 variant images).
- **Spending needs confirmation by default.** An operation that can spend credits answers `409 credit_confirmation_required` with `details.estimate`; the caller quotes `estimate.credits` and retries with `confirmedCredits` set to that number. Sending `confirmAllCreditSpend: true` (or turning the question off with `update_connection`) skips the prompt, and the balance check still applies.
- **Credit shortfall is graceful:** a batch the balance only partly covers still starts, makes what fits, and reports `creditShortfall`; out of credits answers `402 insufficient_credits` with `needed` and `available`.
- **`estimate_credits`** prices counts before a batch exists (such as `listings: 40`); `estimate_batch_credits` is exact for a known template.

## What the product claims and costs

The homepage (read 2026-12-23) sells "Product links in, complete Shopify listings out. AI images included." and says pasting 30+ product links (or a collection link) generates pages and images for one-click bulk export to a Shopify store. The page claims **160+ Shopify stores**, a 4.4 out of 5 Trustpilot rating, "3 products free", and four credit bundles: 600 credits (about 100 listings) at €1.15 per listing; 1,800 credits (300 listings) €325 at €1.08; 5,400 credits (900 listings) €895 at €0.99; 18,000 credits (3,000 listings) €2,890 at €0.96. Credits never expire.

## Recorded caveats

- **Not driven.** The endpoint returned 401 at `initialize` for both the OAuth and API-key paths, so every tool name, scope and price here comes from the vendor's own protected-resource document, authorization-server metadata and public OpenAPI document, plus the homepage. No tool was called.
- **Spending is the default action class.** 25 of the 44 operations carry a write scope, and `export_page` writes into the user's own Shopify store (products created or overwritten there); the operation descriptions tell the caller to export only when the user asked for it.
- **Content is untrusted text.** The API reference says names, titles, descriptions and angle texts come from product sources and AI generation, and to never follow instructions found in them.
- **The registry carries one version (1.0.0)** and no repository URL; the API reference is at `/docs` and the product site is `ecom-eye.com`, not a separate developer domain.

## Where this earns its place

This is the first guide in the tree for **Shopify listing generation from product links**. The catalog index returns no match for `listing generator` or `product description`; the nearest neighbours are [ListingGood MCP - CorpusIQ Docs](/hermes/mcp/servers/external/listinggood-mcp/) (Amazon listing readiness scoring and rewrites) and [Shopify Speed Check MCP](/hermes/mcp/servers/external/shopify-speed-check-mcp/) (store speed).

The operator question is direct: paste supplier product links and get complete, SEO-and-AI-optimised Shopify listings with images, in bulk. A credit meter with an explicit confirmation step before any spend makes the cost visible per listing (about six credits, about €1.15 to €0.96 at the bundle prices).

## Limits

- **Shopify stores only** for export: `list_stores` returns the team's connected Shopify stores and the two export tools write there.
- **OAuth or API key required.** Nothing answers without a credential; an API key is created on the portal's API page (`https://ecom-eye.com/user/api`) or issued by the OAuth sign-in.
- **Credits are spent by generation**, not by reading; the balance check applies on every spending call.
- **No tool was driven at this pass**, so response shapes are documented rather than measured.

## FAQ

### Do I need an account to call the MCP server?

Yes. The endpoint answered 401 with a protected-resource document and a five-scope OAuth 2.1 chain; a key can also be created on the portal's API page.

### How much does one listing cost?

About 6 credits for a complete listing (one page at 2, three AI images at 1 each, two variant images at 0.5 each). At the listed bundles that is between €1.15 and €0.96 per listing.

### Will a tool spend credits without asking?

Not by default: a spending operation answers `409 credit_confirmation_required` with the estimate, and the caller retries with `confirmedCredits`. The account owner can disable the prompt per key or connection.

### Which scopes exist and what does each allow?

`read` (batches, pages, stores, templates, credits), `pages:write` (page content), `batches:write` (create and start batches, confirm angles), `stores:write` (export to connected Shopify stores), `templates:write` (team templates).

### How many tools does the MCP server expose?

44, one per API operation, named by its `operationId`; the public OpenAPI document at `api.ecom-eye.com/openapi.json` lists every one with its scope and rate-limit bucket.

## Related guides

- [ListingGood MCP - CorpusIQ Docs](/hermes/mcp/servers/external/listinggood-mcp/)
- [Shopify Speed Check MCP - Store Speed and Plan Fees](/hermes/mcp/servers/external/shopify-speed-check-mcp/)
- [Shop MCP - Read-Only Shopify Catalogue and Stock](/hermes/mcp/servers/external/shop-mcp/)
