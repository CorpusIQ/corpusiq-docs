---
title: "MDR Ledger MCP - FDA Device Adverse Events"
description: "FDA MAUDE medical device adverse event reports by product code, problem code and period: report counts, triage groups and records with links back to the FDA."
category: "Compliance"
stars: "n/a (hosted vendor endpoint, OAuth 2.1 with discovery; free account by email, nothing driven this pass)"
added: 2026-12-10
source: "chatmcp/mcpso issue #9471 filed 2026-12-10T20:46:52Z; POST initialize on https://mdrledger.com/mcp answered 401 with a WWW-Authenticate header read 2026-12-11 at 04:05Z; /.well-known/oauth-protected-resource, /.well-known/oauth-protected-resource/mcp and /.well-known/oauth-authorization-server all answered 200 at 04:05Z; registry record com.mdrledger/mcp; six read-only tools per the filing"
relevance: "★★☆"
tags: [mcp, discovery, sweep, evening, regulatory, medical-devices, fda, maude, postmarket-surveillance, health, oauth, remote-mcp]
last_updated: "2026-12-10"
---

# MDR Ledger MCP

**Post-market surveillance for medical devices, asked the way a quality or regulatory lead actually asks it: how many adverse-event reports exist for this product code, what problems they name, and which records to read.** Six read-only tools over the FDA MAUDE database, behind an OAuth 2.1 gate that publishes its own discovery documents.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://mdrledger.com/mcp
Auth:          OAuth 2.1 with PKCE S256 and dynamic client registration; free account by email
Tools:         6, all read-only (readOnlyHint true)
Scope:         mdr-ledger:read (single scope, no write grant exists)
Protocol:      written against the 2025-06-18 streamable HTTP transport
Registry:      com.mdrledger/mcp (repository github.com/BigBalli/mdrledger-mcp, MIT)
DataSource:    FDA MAUDE (Manufacturer and User Facility Device Experience)
```

## The gate, measured

`initialize` with no credential answered **401** with a JSON body reading `{"error":"invalid_request","error_description":"Sign in to MDR Ledger to use this server."}` and a complete challenge header:

```text
www-authenticate: Bearer resource_metadata="https://mdrledger.com/.well-known/oauth-protected-resource/mcp", scope="mdr-ledger:read"
```

That header is the whole reason this entry exists rather than a bare listing. The protected-resource document answers **200** at **both** spellings - `/.well-known/oauth-protected-resource` and `/.well-known/oauth-protected-resource/mcp` - and names the resource `https://mdrledger.com/mcp`, the authorization server `https://mdrledger.com`, one scope, **`mdr-ledger:read`**, a bearer header method and its documentation at `/connect`.

The authorization-server metadata answers **200** with the full grant set: `authorization_endpoint`, `token_endpoint`, `registration_endpoint` for dynamic client registration, `revocation_endpoint`, `response_types_supported` of **code** only, `grant_types_supported` of **authorization_code** and **refresh_token**, `code_challenge_methods_supported` of **S256**, and token-endpoint auth methods `none`, `client_secret_post` and `client_secret_basic`. A client can register itself and connect without asking the vendor for a credential.

## The tools, as documented

The filing lists six tools, each marked read-only:

| Tool | What it answers |
|---|---|
| `search_product_codes` | The FDA product codes available, with their device families |
| `find_problem_codes` | The problem codes that describe what went wrong |
| `count_reports` | Report counts for a product code, problem code and period |
| `list_records` | The individual report records behind a count |
| `get_triage_groups` | The clustered view of what to look at first |
| `list_packages` | The dataset packages available to query |

## What was not driven

Nothing was called beyond `initialize`, because the free tier requires an email sign-in. The tool inventory above is quoted from the filing and the registry record, not measured, and this entry does not claim a response shape it did not see. The free-tier limit - one product code per query, up to **24 months** - is likewise the vendor's statement.

## Why this matters for operators

A device manufacturer, a distributor or a quality consultant faces the same monthly question: are there new adverse-event reports touching this product family, and does the pattern change. MAUDE is public and free, and it is also several hundred thousand unstructured records with device, problem and patient coding that only makes sense once it is grouped. This server turns that into a product code, a problem code, a period and a count, with the individual records reachable behind the count and a single read-only scope that cannot modify anything. For a regulated business, a read-only scope with a published discovery document is the difference between a server that can be approved in a review and one that cannot.

## See also

- [Hong Kong Company MCP - 3.94M Companies Registry](/hermes/mcp/servers/external/hongkong-company-mcp/) - statutory filings retrieved as a primary record
- [BizIQ MCP - Russian Company Registry for Agents](/hermes/mcp/servers/external/biziq-mcp/) - a different regulator, the same discipline of citing the primary record

## Practical notes

Register as a client with the discovery documents above, then add the endpoint. A Claude or ChatGPT connector will walk the same flow if pointed at `https://mdrledger.com/mcp`.

```json
{"mcpServers": {"mdr-ledger": {"type": "http", "url": "https://mdrledger.com/mcp"}}}
```

Start from the product code rather than a device brand: MAUDE is coded, and a brand name has to be resolved to a code before any count means anything. Ask for counts first and records second, because the record set behind a code can be large, and the free tier caps a query at one product code and 24 months.
