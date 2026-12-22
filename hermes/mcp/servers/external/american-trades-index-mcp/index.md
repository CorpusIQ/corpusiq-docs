---
title: "American Trades Index MCP - US Construction Project Data"
description: "OAuth remote MCP over US construction projects from public records: who is building, projects by stage and value, firms to call, county trades data."
category: "Construction"
stars: "n/a (hosted vendor server; registry 1.1.1 published December 21, 2026)"
added: 2026-12-21
source: "mcpservers.org sitemap addition porter-stanley/american-trades-index-mcp read 2026-12-21; POST initialize at https://mcp.americantradesindex.com/mcp answered HTTP 401 with a WWW-Authenticate resource_metadata pointer; the protected-resource document and the authorization-server document on api.americantradesindex.com each answered 200; https://americantradesindex.com/mcp, /trades-data-mcp, /connect and /pricing read the same day; Official MCP Registry com.americantradesindex/american-trades-index 1.1.1 published 2026-12-21T17:22:05Z"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, construction, public-records, projects, workforce, oauth, lead-generation]
last_updated: "2026-12-21"
---

# American Trades Index MCP

**A commercial-construction intelligence service over US public records, exposed to an assistant through OAuth 2.1: who is building a project, what stage it is at, what the figure is worth and what kind of figure it is, the firms named on it with a way to reach them, projects that need what you sell, and licensed trades workforce by county.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://mcp.americantradesindex.com/mcp
Auth:          OAuth 2.1 (authorization code, PKCE S256, dynamic registration); email sign-in to the vendor account
Scopes:        2 (ati:read, ati:research)
Tools:         Not readable without an account; the vendor documents six question families
Protocols:     2026-07-28, 2025-11-25 or 2025-06-18 (vendor documentation)
Registry:      com.americantradesindex/american-trades-index 1.1.1 (Official MCP Registry)
Category:      Construction / Public records
Docs:          https://americantradesindex.com/mcp
```

## The handshake, measured

A keyless `initialize` at `https://mcp.americantradesindex.com/mcp` answered **HTTP 401** with `WWW-Authenticate: Bearer realm="American Trades Index", resource_metadata="https://mcp.americantradesindex.com/.well-known/oauth-protected-resource"` and the body `{"error": "unauthorized", "detail": "set Authorization: Bearer <token>, or connect through OAuth"}`.

The protected-resource document answered **HTTP 200 on both routes** (the bare well-known path and the `/mcp`-suffixed path): `resource` `https://mcp.americantradesindex.com/mcp`, `authorization_servers` `["https://api.americantradesindex.com"]`, `scopes_supported` `["ati:read", "ati:research"]`, `bearer_methods_supported` `["header"]`, and `resource_documentation` `https://americantradesindex.com/connect`.

The authorization server sits on a **different host** from the resource. `https://api.americantradesindex.com/.well-known/oauth-authorization-server` answered **HTTP 200**: issuer `https://api.americantradesindex.com`, `authorization_endpoint` `/oauth/authorize`, `token_endpoint` `/oauth/token`, `registration_endpoint` `/oauth/register`, `revocation_endpoint` `/oauth/revoke`, the same two scopes, `response_types_supported` `["code"]`, `grant_types_supported` `["authorization_code", "refresh_token"]`, `code_challenge_methods_supported` `["S256"]`, `token_endpoint_auth_methods_supported` `["none"]`, and `service_documentation` `https://americantradesindex.com/settings/connect`. The same metadata path on the resource host answered **404**.

Because `initialize` is gated, no live `tools/list` was read. The capabilities below are from the vendor's own pages, its public skill file and the registry record, not from a measured tool list.

## What the vendor documents, measured

- **What it reads.** The connector page and repository README state the sources: building permits, public bids, contract awards, DOT lettings, federal contracts and planning filings across the United States, each tied to a project and the firms the record names. The register data is re-collected nightly (a few registers are paused and carry the date they were last read) over **49 states and DC** in one normalised schema.
- **Who is building it.** The builder the record names first, then the other firms by role, with a phone, email or website where the record lists one. If no builder is named yet, the answer says so and gives the next step the record supports (the bid list, the owner).
- **Where it stands.** Announced, permitted, bidding, awarded or under construction, with the date of the record that says so.
- **What it is worth.** Every value carries its kind: an announced investment, a permit valuation and a contract value are different figures. The connector's own skill file forbids adding different kinds together and forbids calling an announced investment a construction cost.
- **Projects by place and type.** For example data centre projects in Texas that name an electrical contractor, by stage and value; every project a firm is named on; the builders busiest in a county or metro.
- **What changed.** Save projects and follow searches, then ask what changed: a new stage, a firm newly named, a new value.
- **Workforce data.** The registry description for 1.0.0 names licensed electrician, plumber and HVAC workforce data by US county: supply, movement and verification. The connector page adds credential tiers from apprentice through master, contractor and inspector, contact details where the register publishes them, any disciplinary action on the public record, and movement types `new_license`, `ladder_upgrade`, `classification_change`, `status_change` and `lapsed`.

The public skill file (`skills/construction-projects/SKILL.md` in the repository) sets the answer rules an assistant should follow: name the record and its date, label the value kind, keep stage with its date, quote the builder first and other firms by role, and never give a private person's home address. Home renovation and hiring a contractor for a house are outside the record.

## Plans, from the vendor's pricing page

Four self-serve plans, each with nationwide access, the dashboard and AI connectors, and a weekly allowance of premium project or firm records:

| Plan | Price | Weekly records | Seats |
|---|---|---|---|
| Solo | $49/mo or $490/yr | 75 | 1 |
| Pro | $99/mo or $990/yr | 200 | 1 |
| Business | $199/mo or $1,990/yr | 400 | up to 3 |
| Scale | $399/mo or $3,990/yr | 800 | up to 10 |

The skill file explains how the allowance works: opening a full project or firm record uses the account's weekly allowance, while searching and lists do not. Yearly billing is two months free.

## The evidence tier

The endpoint is OAuth-gated, so this pass measured the **401** on `initialize`, the `WWW-Authenticate` pointer, both protected-resource documents at **200**, the authorization-server document at **200**, the **404** on the same metadata path on the resource host, the registry record `com.americantradesindex/american-trades-index` **1.1.1** (published **2026-12-21T17:22:05Z**, `isLatest`), the repository `porter-stanley/american-trades-index-mcp` (created **2026-12-21T17:21:13Z**, 0 stars, documentation and manifests only), and the vendor pages `/mcp`, `/trades-data-mcp`, `/connect` and `/pricing`. No account was created and no OAuth token was held.

## Where this earns its place

The catalog's construction shelf held two surfaces: [US Pipeline MCP](/hermes/mcp/servers/external/uspipeline-mcp/), keyless tools over 8.13M contractor licence records and municipal permit benchmarks, and [Projexion MCP](/hermes/mcp/servers/external/projexion-mcp/), construction analytics over Procore, Sage and P6 data behind OAuth. American Trades Index is the **first surface in the tree that turns public construction records into a project pipeline with named firms and reachable contacts**: project stage and date, value with its kind labelled, the firms by role, and a "what changed" feed on followed projects. The workforce index adds a second distinct slice: licensed electrician, plumber and HVAC supply and movement by county.

## Verification

- `initialize` at `https://mcp.americantradesindex.com/mcp` answered **HTTP 401** with `WWW-Authenticate: Bearer realm="American Trades Index", resource_metadata="https://mcp.americantradesindex.com/.well-known/oauth-protected-resource"`.
- `https://mcp.americantradesindex.com/.well-known/oauth-protected-resource` and its `/mcp`-suffixed path each answered **HTTP 200**; scopes `ati:read`, `ati:research`; documentation `https://americantradesindex.com/connect`.
- `https://api.americantradesindex.com/.well-known/oauth-authorization-server` answered **HTTP 200** with authorize, token, register and revoke endpoints, S256, authorization code plus refresh token grants and `token_endpoint_auth_methods_supported: ["none"]`.
- `https://mcp.americantradesindex.com/.well-known/oauth-authorization-server` answered **HTTP 404** (the metadata sits on the API host).
- Official MCP Registry `com.americantradesindex/american-trades-index` 1.1.1, published 2026-12-21T17:22:05Z, isLatest; repository `porter-stanley/american-trades-index-mcp`.
- Vendor pages `/mcp`, `/trades-data-mcp`, `/connect`, `/pricing` read 200 on 2026-12-21; the public skill file read from the repository.
- No account was created and no OAuth token was held; no tool list was read live.

## Frequently asked

### Does the American Trades Index MCP need an account?

Yes. The endpoint is OAuth-gated: connect from Claude or ChatGPT, sign in with the email on an American Trades Index account and allow access. There is no API key to paste. Opening a full project or firm record uses the plan's weekly record allowance.

### What records does it read?

Building permits, public bids, contract awards, DOT lettings, federal contracts and planning filings across the United States, tied to a project and the firms the record names, plus licensed trades workforce registers by county.

### Can an assistant add up different project values?

The vendor's skill file says no. An announced investment, a permit valuation and a contract value are different kinds of figure; each answer carries its kind and they are never summed together.

### What stages does a project carry?

Announced, permitted, bidding, awarded and under construction, each with the date of the record that states it.

### Is there a free tier for the MCP server?

No free plan is published on the pricing page; plans start at $49 a month (Solo) with 75 premium records a week. Searching and lists do not consume the weekly record allowance, according to the public skill file.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 21, 2026 (Evening)](/hermes/mcp/sweeps/sweep-december21-2026-evening)
- [US Pipeline MCP - Construction Permits and Contractor Data](/hermes/mcp/servers/external/uspipeline-mcp/)
- [Projexion MCP - Construction Analytics for Agents](/hermes/mcp/servers/external/projexion-mcp/)
