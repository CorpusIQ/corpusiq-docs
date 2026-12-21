---
title: "Stackwatch MCP - Vulnerability Alerts Triage for Agents"
description: "OAuth-gated access to your Stackwatch alerts: read and assign alerts, search your stack for a CVE or package, and pull the fix for a coding agent."
category: "Security / Compliance"
stars: "n/a (hosted vendor server, registry 1.0.0 published December 18, 2026)"
added: 2026-12-21
source: "mcp.so /feed card read 2026-12-21 (created 2026-12-21T06:43:07Z); https://api.stackwatch.de/mcp answered initialize with HTTP 401 and a WWW-Authenticate Bearer resource_metadata pointing at its protected-resource document; the protected-resource and authorization-server documents each answered 200; the vendor help page (updated 18 December 2026) read the same day; registry de.stackwatch/stackwatch 1.0.0 published 2026-12-18T10:09:18Z"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, security, vulnerability-monitoring, cve, alerts, oauth]
last_updated: "2026-12-21"
---

# Stackwatch MCP

**A German vulnerability-monitoring service that matches new security flaws against a customer's own code and servers, with its alert list and stack search exposed to an assistant over OAuth.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://api.stackwatch.de/mcp
Auth:          OAuth 2.1 (authorization code, PKCE S256, dynamic registration); browser sign-in, no API key
Scopes:        1 (mcp)
Registry:      de.stackwatch/stackwatch 1.0.0 (Official MCP Registry)
Category:      Security / Compliance
Docs:          https://stackwatch.de/en/help/mcp-server
```

## The handshake, measured

A keyless `initialize` at `https://api.stackwatch.de/mcp` answered **HTTP 401** with the header `WWW-Authenticate: Bearer realm="mcp", resource_metadata="https://api.stackwatch.de/.well-known/oauth-protected-resource/mcp"`. That protected-resource document answered **HTTP 200** (the bare well-known route answers 200 too): `resource` `https://api.stackwatch.de/mcp`, `authorization_servers` `["https://api.stackwatch.de"]`, `scopes_supported` `["mcp"]`, `bearer_methods_supported` `["header"]`, `resource_name` "Stackwatch", and `resource_documentation` `https://stackwatch.de/hilfe/mcp-server`.

The authorization-server document at `https://api.stackwatch.de/.well-known/oauth-authorization-server` answered **HTTP 200**: issuer `https://api.stackwatch.de`, with `authorization_endpoint`, `token_endpoint`, `registration_endpoint` and `revocation_endpoint` on the same host, `response_types_supported` `["code"]`, `grant_types_supported` `["authorization_code", "refresh_token"]`, `code_challenge_methods_supported` `["S256"]`, `scopes_supported` `["mcp"]`, and `client_id_metadata_document_supported` true. Because the endpoint is OAuth-gated, no live `tools/list` was read; the capability list below is from the vendor's own help page, dated 18 December 2026.

## What the vendor documentation states, measured

- **Included in every plan, including the trial.** The help page states the MCP server is in all plans and that the product carries a 14-day free trial. There is no API key: the client opens a browser sign-in (login link, passkey or password) and the user picks one or more organizations. Every member of an organization can connect it, Owner and Member alike.
- **Access can be read-only.** The consent step offers Full access or Read-only; in read-only mode Stackwatch refuses every change the assistant attempts. The assistant never has more rights than the signed-in person.
- **What the assistant can do:** query the situation (open, critical and new alerts); read, acknowledge, assign, comment on, mark as not affected and reopen alerts; fetch the fix for an alert so a coding agent can implement it in code; search the stack ("does CVE-X or package Y affect us?"); view components, the stack map, encryption and TLS, correct versions and add domains to the TLS check; view, monitor and start project scans; manage server and codes for the server agent, data sources and GitLab projects; read early warnings (always marked unconfirmed); produce the security evidence report and read the audit log.
- **What stays out of MCP:** account and login (password, passkeys, second factor, sessions), inviting or removing members, and deleting an account or organization.
- **Audit and revocation:** every change made over MCP lands in the organization audit log with person, client and action; pure queries are not logged. Connected clients are listed under Settings > Integrations, where access can be cut; owners see and disconnect every client of the organization and can block MCP and API for the whole organization. Data is hosted in Frankfurt with the backup in Luxembourg.
- **Clients:** any client that supports remote MCP over Streamable HTTP and OAuth works (Claude web and desktop, Claude Code, Cursor, VS Code in Copilot agent mode, ChatGPT custom app, Microsoft Copilot Studio). Clients that can only start local stdio servers are not supported.

## The evidence tier

The endpoint is OAuth-gated, so the tool list was read from the vendor's help page rather than from a live `tools/list`. Measured live: the **401** on `initialize` with its `WWW-Authenticate` pointer, the **HTTP 200** protected-resource document at both well-known routes, the **HTTP 200** authorization-server document, the mcp.so feed card (verified, created **2026-12-21T06:43:07Z**), and the Official MCP Registry record `de.stackwatch/stackwatch` **1.0.0**, published **2026-12-18T10:09:18Z**. The homepage title reads "Stackwatch: Schwachstellen-Monitoring für Code und Server" (vulnerability monitoring for code and servers).

## Where this earns its place

The catalog's security shelf carried [Clayton Cybersecurity MCP](/hermes/mcp/servers/external/claytoncyber-mcp/) (CISA KEV and compliance clocks), [Vulnify MCP](/hermes/mcp/servers/external/vulnify-mcp/) (runtime authorization) and [XWatch MCP](/hermes/mcp/servers/external/xwatch-mcp/) (local app security checks). Stackwatch is the first server in the tree for alert triage on a customer's own stack: it matches new vulnerabilities to the code and servers an organization runs and exposes the resulting alert list, stack lookup and fix lookup to an OAuth-connected assistant.

## Verification

- `initialize` at `https://api.stackwatch.de/mcp` answered HTTP 401 with `WWW-Authenticate: Bearer realm="mcp", resource_metadata="https://api.stackwatch.de/.well-known/oauth-protected-resource/mcp"`.
- `https://api.stackwatch.de/.well-known/oauth-protected-resource/mcp` and the bare well-known route each answered HTTP 200; scope `mcp`, name "Stackwatch", documentation `https://stackwatch.de/hilfe/mcp-server`.
- `https://api.stackwatch.de/.well-known/oauth-authorization-server` answered HTTP 200 with the authorization, token, registration and revocation endpoints, S256, and authorization code plus refresh token grants.
- Vendor help page `stackwatch.de/en/help/mcp-server` (updated 18 December 2026) read for the capability list and the access rules.
- Official MCP Registry `de.stackwatch/stackwatch` 1.0.0, published 2026-12-18T10:09:18Z, isLatest.
- No account was created and no OAuth token was held.

## Frequently asked

### Do I need an API key?

No. The server has no API key. The client opens a Stackwatch sign-in in the browser and the user picks the organizations the assistant may see.

### Can an assistant change my alerts?

Yes, with full access: it can acknowledge, assign, comment on, mark as not affected or reopen alerts and start scans. Choosing Read-only at sign-in makes Stackwatch refuse every change; the vendor notes every change over MCP is recorded in the audit log.

### Is the MCP server included in my plan?

The help page states it is included in every plan, including the trial, with no separate charge.

### Which clients are supported?

Any client that supports remote MCP over Streamable HTTP and OAuth; the vendor lists Claude, Claude Code, Cursor, VS Code (Copilot agent mode), ChatGPT and Microsoft Copilot Studio. Clients that only start local stdio servers are not supported.

### Where is the data hosted?

The vendor help page states Stackwatch and the MCP server run in Frankfurt with the backup in Luxembourg.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 21, 2026 (Night)](/hermes/mcp/sweeps/sweep-december21-2026-night)
- [Clayton Cybersecurity MCP - CISA KEV, DNS and Compliance](/hermes/mcp/servers/external/claytoncyber-mcp/)
- [Vulnify MCP - Runtime Authorization for AI Agents](/hermes/mcp/servers/external/vulnify-mcp/)
- [XWatch MCP - App Security Checks for Coding Agents](/hermes/mcp/servers/external/xwatch-mcp/)
