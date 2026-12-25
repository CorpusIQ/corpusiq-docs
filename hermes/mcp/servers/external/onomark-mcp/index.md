---
title: "ONOMARK MCP - Trademark Checks and EU Business Validation"
description: "Trademark search across nine registers, logo comparison, and EU VAT, IBAN and email validation from one hosted MCP server."
category: "IP/Legal"
stars: "n/a (hosted remote Streamable HTTP; discovery open, tools callable with prepaid credits or OAuth)"
added: 2026-12-24
source: "chatmcp/mcpso issue #10628 (2026-12-24T18:27:11Z); POST initialize, tools/list and tools/call on https://nqnqpbusjrsartwjfznu.supabase.co/functions/v1/onomark-mcp read 2026-12-25 between 04:04Z and 04:06Z (initialize and tools/list 200, tools/call 401); the protected-resource and authorization-server metadata answered 200 the same minute; the repositories github.com/infobeingeniis-cpu/onomark-mcp and onomark-mcp-remote read the same hour; official registry com.onomark/onomark 1.0.0"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, trademark, brand, ip, legal, vat, iban, validation, oauth, remote-mcp]
last_updated: "2026-12-24"
---

# ONOMARK MCP

**Before a name goes on a sign, a filing or a landing page, someone has to check that it is free and that the company behind it is real. ONOMARK puts trademark search across nine registers, a logo comparison against conflicting marks, and EU VAT, IBAN and email validation into one hosted connection, priced per query in prepaid credits.**

```
Server type:   Remote (Streamable HTTP, hosted on a Supabase Edge Function)
Endpoint:      https://nqnqpbusjrsartwjfznu.supabase.co/functions/v1/onomark-mcp
serverInfo:    onomark-mcp 1.0.0, protocol 2025-06-18
Auth:          OAuth 2.1 (PKCE, dynamic registration) or an API key as Authorization: Bearer onmk_...
Discovery:     initialize and tools/list open; tools/call 401 without a key
Scopes:        onomark (one scope)
Tools:         6
Registry:      com.onomark/onomark 1.0.0
Website:       https://onomark.com/developers/
Repository:    https://github.com/infobeingeniis-cpu/onomark-mcp-remote (hosted), onomark-mcp (stdio)
Listed via:    chatmcp/mcpso issue #10628
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-06-18** as **onomark-mcp** **1.0.0**, `title: "ONOMARK - trademark checks and EU validations"`. A keyless `POST tools/list` answered **200** with **6** tools, each with a description naming its credit cost.

A keyless `POST tools/call` on `validate_iban` answered **HTTP 401** with the challenge header a client needs:

```text
WWW-Authenticate: Bearer resource_metadata="https://nqnqpbusjrsartwjfznu.supabase.co/functions/v1/onomark-mcp/.well-known/oauth-protected-resource", scope="onomark"
```

with the body `{"error":"unauthorized"}`. The **protected-resource document** answered **200**:

- `resource`: the endpoint URL
- `authorization_servers`: `["https://nqnqpbusjrsartwjfznu.supabase.co/functions/v1/onomark-mcp"]` - one host for the resource and the issuer, a path under the same Supabase function
- `scopes_supported`: `["onomark"]`
- `bearer_methods_supported`: `["header"]`
- `resource_name`: "ONOMARK API", documentation at `https://onomark.com/developers/`

The **authorization-server metadata** at `.../onomark-mcp/.well-known/oauth-authorization-server` answered **200** with `authorization_endpoint`, `token_endpoint`, `registration_endpoint` and `revocation_endpoint` under `.../onomark-mcp/oauth/`, `response_types_supported: ["code"]`, `grant_types_supported: ["authorization_code", "refresh_token"]`, `code_challenge_methods_supported: ["S256"]`, `token_endpoint_auth_methods_supported: ["none"]` (open dynamic registration) and `scopes_supported: ["onomark"]`.

This is the discovery-open, execution-gated tier: a client without an account can read the whole tool list and the OAuth contract, but every tool call needs a key or an OAuth sign-in that spends the account's credits.

## The six tools

| Tool | What it does | Credits |
|---|---|---|
| `trademark_search` | Check a name against nine trademark registers; returns a verdict (`conflict`, `high_risk`, `review`, `clear`), matching marks and a plain-language risk explanation | 100, falling to 50 by monthly volume |
| `trademark_logo_check` | Compare a logo with the official logos of conflicting registered marks in the US or EU: image reference, estimated similarity, OCR text of both logos | 200 |
| `validate_vat` | Validate an EU VAT number against the official consultation service, with the registered company name and address; the consultation number when the requester's own VAT is given | 1 |
| `validate_iban` | IBAN structure (ISO 13616), mod-97 check digits, country and SEPA zone | 1 |
| `validate_email` | Email format and the domain's mail servers (MX); mailbox existence is never claimed | 1 |
| `sme_bundle` | VAT, IBAN, email and the registered company data attached to the VAT in one call, for onboarding and invoicing flows | 20 |

The trademark registers differ by how they are read, as the vendor's own README states: the United States and the European Union are queried live, while Canada, Singapore, Brazil, Chile, Colombia, Peru and Ecuador are answered from ONOMARK's own register databases, each result carrying a coverage note. The README states answers are per query only and that bulk register data is never returned; a check that cannot be completed is refunded in full.

## Pricing and accounts

The README states every account starts with **25 free trial credits** valid 15 days and no card, that paid credits never expire, and lists packs of €10 for 1,000 credits, €50 for 6,250 and €200 for 33,000. At those prices one `trademark_search` costs about €1 at list, one `trademark_logo_check` about €2, and the three single validators under a cent each.

Connecting works two ways. A client that can send a header takes an API key from the developer panel as `Authorization: Bearer onmk_...` (an `x-api-key` header is also accepted). A client that speaks OAuth 2.1 requests the protected-resource document, registers dynamically at `.../onomark-mcp/oauth/register` and signs in at the ONOMARK page; the README states the issued token is an ordinary account API key, valid one hour and refreshable for 30 days, spending the credits of the account it signed in with.

## Why this earns its place

The catalog's trademark guide, [Goalie Trademark Search MCP](/hermes/mcp/servers/external/goalie-trademark-search-mcp/), has been marked unavailable since 2026-10-31 - its repository returns 404 - so the shelf is currently owned by a dead project. ONOMARK is a different shape:

- **Nine registers instead of one.** A single `trademark_search` returns a verdict per register with a coverage note, so the answer says what was checked and what was not.
- **The company-validation tools on the same connection.** EU VAT, IBAN and MX email validation are the onboarding and invoicing checks that sit next to the brand check in real work.
- **Priced per query, no subscription gate.** The free 25 credits cover a first look; every tool states its cost in its description, and the two expensive tools are the ones that do the most work.

The questions an operator asks first: "is this name free in the US and EU", "does my logo clash with a registered mark", "is this VAT number and IBAN valid before I set up the supplier", "run the whole SME check on this new customer".

## Recorded defects and caveats

- **Documented tier: nothing was driven.** Without a key or an account every `tools/call` answers **401**, so every behaviour above is the vendor's documentation and tool descriptions, not a measured output.
- **The filing and the README disagree on Canada.** The queue filing says "live US and Canadian trademarks"; the README says the US and EU are queried live and Canada comes from ONOMARK's own register database. The README reading is the one recorded here.
- **Resource and authorization server share one host and one path.** `authorization_servers` names the same URL as `resource`; a client that assumes the issuer is a separate domain will not find it, and the metadata path sits under the function path rather than the domain root.
- **One scope for all six tools.** `scopes_supported` is a single `onomark` scope, so an OAuth grant covers spending credits on any tool including the 200-credit logo check.
- **The developer docs page is a JavaScript shell.** `https://onomark.com/developers/` returned a 7 KB page with no readable content; the OpenAPI contract is published in the `onomark-api` repository instead.
- **Vendor's own note:** the logo comparison is an automatic estimate, not a legal ruling, and answers are per query only (no bulk export).

## FAQ

### Do I need an account to see the tools?

No. `initialize` and `tools/list` answered keyless; only `tools/call` needs a credential. Registration is dynamic (the client can register itself) and a plain API key works too.

### How much does a trademark check cost?

The tool description and README price `trademark_search` at 100 credits, falling to 50 by monthly volume, inside the €10 per 1,000 credits list price. A new account gets 25 free trial credits, which covers the three validators and a bundle call but not a full trademark search.

### Is the trademark check a legal opinion?

No. The vendor describes the answer as a verdict, the matching marks and a plain-language risk explanation; the logo comparison is described as an automatic estimate and not a legal ruling.

### What does `sme_bundle` return?

One call combining EU VAT validation (with the consultation number), IBAN structure, email checks and the registered company data attached to the VAT number - the onboarding and supplier-setup check in a single query for 20 credits.

### Where are the credentials kept?

The README states the MCP layer forwards each call with the caller's credential to the ONOMARK API gateway and stores no key; OAuth access tokens are ordinary account API keys. That is the vendor's statement, not independently measured.

## Related guides

- [Goalie Trademark Search MCP Server](/hermes/mcp/servers/external/goalie-trademark-search-mcp/)
- [IBANforge MCP Server](/hermes/mcp/servers/external/ibanforge-mcp/)
- [Brandexa MCP: Brand Data, Ownership and Benchmarks](/hermes/mcp/servers/external/brandexa-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
