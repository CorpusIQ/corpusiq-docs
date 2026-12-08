---
title: "Email Love - Real Marketing Email Library for Agents"
description: "Marketing email library with 671,000+ real campaigns, lifecycle journeys and brand insights, reached through a free OAuth sign-in."
category: Marketing
stars: "n/a (hosted vendor endpoint, free account)"
added: 2026-12-07
source: "chatmcp/mcpso issue #9155 (December 7, 2026 evening window); POST initialize on https://chat.emaillove.com/mcp and both OAuth discovery documents read 2026-12-08 at 04:05Z to 04:07Z; the 14-tool list and library scope from https://dev.emaillove.com/docs/mcp read the same hour"
relevance: "★★☆"
tags: [mcp, discovery, sweep, evening, email-marketing, lifecycle, inspiration, oauth, remote-mcp, marketing, creative-reference]
last_updated: "2026-12-07"
---

# Email Love Inspiration

**The question an email marketer asks first is not "write me something" but "show me what the good ones in my category actually sent" - and this library answers with the real send, its HTML, its screenshot and an expert's note.** Email Love's MCP exposes 671,000+ marketing emails, brand lifecycle journeys and brand-level sending patterns to any MCP client, behind a free account sign-in.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://chat.emaillove.com/mcp
Auth:          OAuth 2.1 + PKCE with a free Email Love account (no API key to paste)
Tools:         14 library tools, plus builder_* tools if Email Love Builder is used
Library:       671,000+ real marketing emails, with HTML, screenshots and expert notes
Publisher:     Email Love (emaillove.com)
```

## The handshake, measured

`initialize` with no credential was refused cleanly: **HTTP 401**, a 108-byte body, and a `WWW-Authenticate` header that carries the whole discovery path:

```text
WWW-Authenticate: Bearer realm="https://chat.emaillove.com/mcp",
  resource_metadata="https://chat.emaillove.com/.well-known/oauth-protected-resource"
```

The JSON body is a JSON-RPC error with `code: -32001` telling the caller to sign in at `/oauth/authorize` - a message a client can render, not an empty refusal.

The **protected-resource document** answered **200 at the bare route** with `resource` set to the endpoint, `authorization_servers` set to the host, `scopes_supported: ["mcp"]` and `bearer_methods_supported: ["header"]`. The `/.well-known/oauth-protected-resource/mcp` form answered **404**, which is the reverse of the layout most servers use and worth recording because a client that only tries the suffixed route will not find the document.

The **authorization-server metadata** at `/.well-known/oauth-authorization-server` answered **200** with `/oauth/authorize`, `/oauth/token`, `/oauth/register` and `/oauth/userinfo`; `response_types_supported: ["code"]`; `grant_types_supported: ["authorization_code", "refresh_token"]`; `code_challenge_methods_supported: ["S256"]` only; and `token_endpoint_auth_methods_supported: ["none"]`, a public client with dynamic registration. Scopes are `mcp`, `inspiration:read` and `inspiration:write`, so the write scope is named at discovery rather than hidden behind a blanket grant.

## What the library holds

Per the vendor's own documentation, the server covers the library (671,000+ marketing emails), lifecycle journeys, brand-level analytics, and the signed-in user's saved collections, follows and likes. The tool names map onto that shape:

| Tool group | Tools |
|---|---|
| Search | `search`, `search_emails`, `search_brands` |
| Read one email | `fetch`, `fetch_email`, `get_email_html` |
| Journeys | `list_journeys`, `get_journey` |
| Brand analytics | `get_brand_insights` |
| Collections | `list_collections`, `get_collection` |
| The user's own saves | `list_liked_emails`, `list_followed_brands`, `list_followed_brand_emails` |
| Builder (optional) | `builder_*`, when the same sign-in is used with Email Love Builder |

Each email is returned with a screenshot, the cleaned HTML and expert notes; results render as cards in clients that support MCP Apps. The vendor also publishes MIT-licensed skill packs that install alongside the server: a lifecycle calendar skill, ten ESP-specific authoring skills (Braze Liquid, Customer.io Liquid, HubSpot HubL, Iterable Handlebars, Klaviyo, Marketo Velocity, MoEngage Jinja, Sailthru Zephyr, SFMC AMPscript and Zeta ZML) and five Figma email-design skills.

## Why this matters for operators

Copywriting advice is generic; a category's actual sends are specific. The reference question - "what did the brands in my market send at day 3, and how deep did they discount" - is answerable here from real campaigns rather than from a blog post about best practice. Two behaviours make it more than a gallery:

- **Lifecycle, not one-offs.** `list_journeys` and `get_journey` read a brand's sequence stage by stage, which is the artifact a team actually plans against.
- **Brand-level patterns.** `get_brand_insights` exposes sending patterns and ESP per brand, which turns "they email a lot" into a measured sentence.

This is a creative reference surface, so its value is in the citation: the answer points at a real email that a marketer can open, read and hand to a designer.

## Limits recorded

- **A free account is required.** Every call needs the OAuth sign-in; there is no anonymous read, so nothing could be driven in this pass and the guide records a documented tier rather than a driven one.
- **Third-party content.** The emails belong to the brands that sent them. The library is a reference for reading and study; republishing a screenshot or HTML wholesale is a copyright question outside the scope of the reference.
- **The marketing root refused this egress.** `emaillove.com` answered **403** at Cloudflare ("Attention Required") from this host, while `dev.emaillove.com` (docs, **200**) and `chat.emaillove.com` (the MCP host) served normally. That is an edge policy on the marketing site, not a dead server, and it does not affect the endpoint.
- **Library composition is the vendor's claim.** 460,000 emails were stated in the mcp.so filing and 671,000+ on the docs page read the same day; the newer figure is quoted, and neither was counted from inside.
- **Write scope exists.** `inspiration:write` and the `builder_*` tools mean this is not a read-only connector once signed in; a client should request `inspiration:read` unless it is actually building emails.

## FAQ

### Do I need a paid plan or an API key?

No. The endpoint is free with a free Email Love account, and the sign-in flow is OAuth with dynamic client registration, so there is no key to paste - the client opens a browser, the user signs in and clicks Allow.

### Can an agent copy a library email into my own campaign?

It can read the HTML and the notes and use them as a reference. Reusing a competitor's design or copy verbatim is a legal question about their content, not a capability of this server; the licence in the docs covers the software skills, not the library's emails.

### Why is there no measured tool list from a live call?

Because the surface is account-gated. `initialize` returns a 401 with a complete OAuth discovery chain, which is good behaviour, but reaching `tools/list` requires a sign-in this catalog does not create. The 14 tools above are the vendor's documented list, and the guide says documented rather than driven.
