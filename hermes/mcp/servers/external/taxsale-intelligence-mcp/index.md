---
title: "TaxSale Intelligence MCP - Canadian Tax Sale Due Diligence"
description: "Six tools over Canadian municipal tax sales: sourced risk registers, a max-bid calculator and watchlists in four provinces."
category: "Finance & Commerce"
stars: "listing via mcp.so feed, December 17, 2026"
added: 2026-12-17
source: "mcp.so /feed card /servers/taxsale-intelligence (December 17, 2026 night sweep); https://taxsaleintelligence.com/api/mcp answered HTTP 401 with a WWW-Authenticate resource_metadata pointer on 2026-12-17; protected-resource and authorization-server documents read 200; https://taxsaleintelligence.com/llms.txt and /openapi.json read 200 the same day"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, tax-sale, due-diligence, real-estate, canada, oauth]
last_updated: "2026-12-17"
---

# TaxSale Intelligence MCP

**Due-diligence research on municipal tax sales - properties sold for unpaid property taxes - in Ontario, Alberta, Nova Scotia and New Brunswick. Every fact carries its official source, the date it was checked and a confidence level.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://taxsaleintelligence.com/api/mcp
Auth:          OAuth sign-in (Clerk) or an API key
Tools:         6 (4 read-only; 2 write on the Pro plan, API key only)
API:           OpenAPI 3.1 at https://taxsaleintelligence.com/openapi.json
Category:      Finance & Commerce / Real estate
```

## The handshake, measured

A keyless `initialize` at `https://taxsaleintelligence.com/api/mcp` answered **HTTP 401** with `WWW-Authenticate: Bearer resource_metadata="https://taxsaleintelligence.com/.well-known/oauth-protected-resource/api/mcp"`, the body `{"error": "Sign in to TaxSale Intelligence or send an API key."}`, and headers `x-clerk-auth-status: signed-out` and `x-clerk-auth-reason: dev-browser-missing`.

The protected-resource document answered **200** at the bare route and at both suffixed routes: resource `https://taxsaleintelligence.com/api/mcp`, authorization server `https://ruling-sculpin-8174.clerk.accounts.dev`, `bearer_methods_supported: ["header"]`, scopes `profile` and `email`, `resource_name: "TaxSale Intelligence"` and `resource_documentation: "https://taxsaleintelligence.com/guides/api"`.

The authorization-server metadata (Clerk) answered **200**: `authorization_code`, `refresh_token` and `urn:ietf:params:oauth:grant-type:device_code` grants, PKCE `S256`, token-endpoint auth `client_secret_basic`, `none` and `client_secret_post`, scopes `openid`, `profile`, `email`, `public_metadata`, `private_metadata`, `offline_access` and `user:org:read`.

## Six MCP tools

The vendor's `llms.txt` names them.

| Tool | Access | What it answers |
|---|---|---|
| `search_tax_sales` | Free plan via OAuth, 20 a day; paid plans higher | Open tax-sale listings |
| `get_property` | Any paid plan, or metered pay-as-you-go from CA$0.025/call (first 20 free) | The sourced risk register: zoning, conservation authority / flood, wildfire, imagery, redemption status, each with its official source and confidence level |
| `calculate_max_bid` | Paid plans | The Maximum Rational Bid calculator |
| `list_portfolio_watches` | Pro plan | PINs and roll numbers the organization monitors |
| `add_portfolio_watch` | Pro plan, **API key only** (not available via OAuth sign-in) | Adds PINs or roll numbers to the monitored portfolio; an alert is raised when one is advertised for tax sale |
| `remove_portfolio_watch` | Pro plan, **API key only** | Stops monitoring a PIN or roll number |

## Coverage and the law it reads

Per `llms.txt`, drawn from each province's official gazette and municipal tax-sale pages:

| Province | Statute | Identifiers carried |
|---|---|---|
| Ontario | Municipal Act, 2001 and O. Reg. 181/03 | PIN and roll number; price floor is the minimum tender |
| Alberta | Municipal Government Act, RSA 2000, c M-26, Part 10, Division 8 | LINC, title number and legal description; reserve bid when printed |
| Nova Scotia | Municipal Government Act, SNS 1998, c 18, Part V, ss. 134-157 (Halifax: HRM Charter, SNS 2008, c 39, ss. 148-172) | PID and assessment account number; opening bid |
| New Brunswick | Real Property Tax Act, RSNB 1973, c R-2, ss. 11-14 | PID and property account number; auction date (no prices printed) |

Quebec and British Columbia have no open list yet; Quebec's 2027 lists are expected from January 2027 and BC's 2027 notices in September 2027 ahead of the annual sale on Monday, September 27. Past results are published by municipality for both.

The OpenAPI 3.1 document (19,073 bytes) names six REST paths: `/api/v1/tax-sales` (filters `municipality`, `class`, `status`, `min`, `max`, `q`, `includeClosed`, `sort`), `/api/v1/properties/{id}`, `/api/v1/watchlist`, `/api/v1/identifier-watches` (GET, POST), `/api/v1/identifier-watches/{id}` (DELETE) and `/api/v1/underwriting/calculate`, a pure computation on `acquisition`, `project`, `selling` and `expectedResaleValue` that stores nothing.

## Pricing and limits, measured

- **Free tier:** `search_tax_sales` only via OAuth sign-in, **20** calls a day; 20 free `get_property` calls then pay-as-you-go from **CA$0.025** per call (the OpenAPI text quotes CA$0.025-0.04 depending on the endpoint).
- **Plans:** Free, Starter **CA$7/month**, Investor **CA$23/month**, Pro **CA$99/month**; extra dossiers CA$2.99 each or 10 for CA$19. Unlimited calls on Starter and up.
- **Rate limit:** 60 requests per minute per API key; **429** with a `Retry-After` header when exceeded; **402** on `get_property` when a pay-as-you-go key runs out of credits.
- **No anonymous API access.** A keyless `initialize` returns HTTP 401.
- **Write scope is fresh.** The OpenAPI notes only API keys generated since **2026-12-17** carry `write:watchlist`; write tools are API-key only, never OAuth sign-in.
- **A missing fact means "not verified", not "no risk".** The vendor's own `llms.txt` says to carry each fact's "checked on" date and to cite the attached source, not the site, as the authority.
- **Outcomes are often unknown.** Tax-sale results (winning bids) are frequently unpublished, so a sale's status may be unknown.
- **Decision support only.** The vendor states it is not legal, financial, tax, environmental, engineering, appraisal or investment advice.

## Where this earns its place

The catalog carries US property-tax surfaces - [SavePropTax MCP](/hermes/mcp/servers/external/saveproptax-mcp) (California Proposition 8 appeals), ParcelSlash (county property-tax benchmarks) and Dutch Property Context - and Canadian public-data tools such as Bashō (tenders, permits and lobbying). TaxSale Intelligence is the first Canadian municipal tax-sale due-diligence surface: four provinces, a sourced risk register per property, a max-bid calculator and PIN-level portfolio watchlists.

## Frequently asked

### Do I need an account to call the MCP server?

Yes. The endpoint returns HTTP 401 without a bearer token; OAuth sign-in runs through Clerk, with an API key as the alternative.

### What does `get_property` cost?

The first 20 calls are free, then pay-as-you-go from CA$0.025 per call per the OpenAPI text; any paid plan (Starter CA$7/month and up) makes it unlimited.

### Can an agent add or remove watches on the free plan?

No. `add_portfolio_watch` and `remove_portfolio_watch` are Pro-plan tools available only with an API key.

### Which provinces are covered?

Ontario, Alberta, Nova Scotia and New Brunswick today; Quebec and British Columbia are listed with 2027 sale dates and past results by municipality.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [SavePropTax MCP - California Proposition 8 Property Tax Appeals](/hermes/mcp/servers/external/saveproptax-mcp)
- [MCP Server Discovery - December 17, 2026 (Night)](/hermes/mcp/sweeps/sweep-december17-2026-night)
