---
title: "DroneBundle MCP - Drone Operations in Chat"
description: "OAuth 2.1 drone operations server from the DroneBundle Airspace maker: projects, jobs, flights, pilots, maintenance and safety. Vendor lists 84 tools."
category: "Operations"
stars: "listing via chatmcp/mcpso issue #10163, December 18, 2026"
added: 2026-12-18
source: "chatmcp/mcpso issue #10163 and the Official MCP Registry entry com.dronebundle/mcp 1.1.0; https://api.dronebundle.com/v1/mcp answered 401 with a resource_metadata pointer on 2026-12-18; the protected-resource document and the authorization-server metadata were read the same day; repo github.com/DroneBundle/dronebundle-mcp (MIT)"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, drone, operations, oauth, compliance]
last_updated: "2026-12-18"
---

# DroneBundle MCP

**The operations half of the DroneBundle pair: run a commercial drone team from the chat window. Projects, jobs, flights, pilots, equipment, maintenance and safety inside a DroneBundle workspace, behind OAuth 2.1 with dynamic client registration.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://api.dronebundle.com/v1/mcp
Auth:          OAuth 2.1 (dynamic client registration, PKCE S256)
Tools:         84 per the vendor filing (18 make changes and ask first)
Registry:      com.dronebundle/mcp 1.1.0 (Official MCP Registry)
Docs:          https://dronebundle.com/ai-connectors
Category:      Operations
```

## The handshake, measured

A keyless `initialize` at `https://api.dronebundle.com/v1/mcp` answered **HTTP 401** with the header

```
www-authenticate: Bearer resource_metadata="https://api.dronebundle.com/v1/mcp/.well-known/oauth-protected-resource"
```

and the body `{"error":"unauthorized","error_description":"Authentication required"}`. No tool list is public, so the tool count below is the vendor's own filing, not a counted list.

## OAuth discovery, measured

The protected-resource document at `https://api.dronebundle.com/v1/mcp/.well-known/oauth-protected-resource` answered **HTTP 200**:

- `resource`: `https://api.dronebundle.com/v1/mcp`
- `authorization_servers`: `["https://api.dronebundle.com/v1/mcp"]`
- `scopes_supported`: `["dronebundle-mcp/read"]`
- `bearer_methods_supported`: `["header"]`
- `resource_name`: `DroneBundle MCP`

The authorization-server metadata at `https://api.dronebundle.com/v1/mcp/.well-known/oauth-authorization-server` answered **HTTP 200** with a `registration_endpoint` (`/register`, dynamic client registration), `authorization_endpoint` (`/authorize`), `token_endpoint` (`/token`), `revocation_endpoint` (`/revoke`) and `userinfo_endpoint` (`/userinfo`); scopes `openid`, `email` and `dronebundle-mcp/read`; `grant_types_supported`: `authorization_code`, `refresh_token`; `token_endpoint_auth_methods_supported`: `none`; `code_challenge_methods_supported`: `S256`. The same host's `/.well-known/openid-configuration` also answered **200** with a `jwks_uri`.

## What the vendor's filing says

Issue **#10163** on chatmcp/mcpso describes the server as drone operations software for commercial drone teams with **84 tools**, **18 of them making changes and asking first**, covering projects, jobs, flights, pilots, equipment, maintenance and safety. The Official MCP Registry's **1.0.0** description said "Read-only."; **1.1.0** reads "Run your drone operation from chat: look up and update projects, jobs, flights, pilots and safety." - the scope widened between the two versions.

## The pair

The same vendor runs [DroneBundle Airspace](/hermes/mcp/servers/external/dronebundle-airspace-mcp/), a separate keyless endpoint with one tool that answers whether a drone can fly at a place. The two share a host and a brand; the airspace tool needs no account, this one always does.

## Where this earns its place

Drone operations - flight logs, pilot records, maintenance schedules, safety reports - sit in the same category of field-service software as the catalog's visit and dispatch entries, with an aviation compliance layer on top. This is the first drone-operations workspace server in the catalog, and it ships on documented OAuth with dynamic client registration so a client can connect without a pre-registered app.

## Verification

- `initialize`: **HTTP 401** with `WWW-Authenticate: Bearer resource_metadata="..."` on 2026-12-18.
- Protected-resource document: **HTTP 200** (228 bytes).
- Authorization-server metadata and OpenID configuration: **HTTP 200**.
- No tool called; the endpoint requires a workspace account token.
- Registry `com.dronebundle/mcp` **1.1.0** with repository `github.com/DroneBundle/dronebundle-mcp` (MIT, pushed 2026-12-18).
- Issued from chatmcp/mcpso issue **#10163**, filed 2026-12-18.

## Frequently asked

### Can I use DroneBundle MCP without a DroneBundle account?

No. `initialize` answers 401 and the protected-resource document names the same host as the authorization server, so a workspace sign-in is the first step.

### Does the server support dynamic client registration?

Yes. The authorization-server metadata carries a `registration_endpoint` at `/register`, plus PKCE `S256` and `token_endpoint_auth_methods_supported: none`, which is the OAuth 2.1 shape for public MCP clients.

### What is the difference between DroneBundle and DroneBundle Airspace?

Airspace is a keyless single-tool check on where a drone may fly, for 27 countries. The operations server is account-gated and manages a workspace. They run at separate paths on the same host.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 18, 2026 (Midday)](/hermes/mcp/sweeps/sweep-december18-2026-midday)
- [DroneBundle Airspace MCP - Can I Fly My Drone Here?](/hermes/mcp/servers/external/dronebundle-airspace-mcp/)
