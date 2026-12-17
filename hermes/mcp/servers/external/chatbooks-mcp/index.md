---
title: "Chatbooks MCP - Photo Books from Your AI Assistant"
description: "Official Chatbooks OAuth server: start or resume a photo book, add photos and captions, arrange pages and compare collage layouts."
category: "Media & Design"
stars: "feed listing on mcp.so (December 16, 2026)"
added: 2026-12-16
source: "mcp.so /feed arrival 2026-12-16 at 22:00 MST and the mcp.so server page https://mcp.so/servers/chatbooks read 2026-12-17; https://mcp.chatbooks.com/mcp probed 2026-12-17 (HTTP 401 with WWW-Authenticate), its protected-resource and authorization-server metadata documents read 200 on both hosts"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, photo-books, design, oauth, official]
last_updated: "2026-12-16"
---

# Chatbooks MCP

**Chatbooks is the print photo-book company, and its official MCP server lets an assistant start a photo book or pick up a draft, add photos and captions, arrange pages and try collage layouts, then hand the book back to Chatbooks to review before ordering.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://mcp.chatbooks.com/mcp
Auth:          OAuth 2.1 (browser sign-in on first connect)
Tools:         not readable without a token (the listing shows no tool list)
Scopes:        books:read, books:write, offline_access (requested);
               orders:read and cart:write also appear in the authorization-server metadata
Category:      Media & Design
Publisher:     Chatbooks, Inc. (verified mcp.so listing, submitted by Nick Chappell)
```

## The handshake, measured

`initialize` answered **HTTP 401** keylessly with the header `WWW-Authenticate: Bearer resource_metadata="https://mcp.chatbooks.com/.well-known/oauth-protected-resource/mcp", scope="books:read books:write offline_access"`. The endpoint is live and OAuth-gated; `tools/list` needs a token, so no tool was enumerated or called in this pass.

The protected-resource document answered **200** and named the resource `https://mcp.chatbooks.com/mcp`, the authorization server `https://api-prod.chatbooks.com/`, the scopes `books:read`, `books:write` and `offline_access`, and `bearer_methods_supported: ["header"]`. The bare protected-resource route without the `/mcp` suffix returned **404**.

Both hosts serve an authorization-server document with the same issuer `https://api-prod.chatbooks.com/`: at the issuer host the endpoints sit on `api-prod.chatbooks.com` (`/authorize`, `/token`, `/register`, `/.well-known/jwks`), while at `mcp.chatbooks.com` the same document names `mcp.chatbooks.com` for those endpoints. Both list the scopes `openid`, `offline_access`, `profile`, `email`, `books:read`, `books:write`, `orders:read`, `cart:write`; `authorization_code` and `refresh_token` grants; PKCE `S256`; the prompt values `consent`, `login`, `none` and `select_account`; and `client_secret_post`, `client_secret_basic` and `none` as token endpoint auth methods, with a `registration_endpoint` for dynamic client registration.

## What the listing says the server does

The mcp.so server page (verified listing, **Media & Design**, transport Streamable HTTP, auth OAuth, last updated 2026-12-16) describes the server as: create and edit personalized photo books with Chatbooks, add photos and arrange pages. Its usage section gives three example asks: *Show me my unfinished photo books*, *Create a photo book called Summer Road Trip*, and *What collage layouts can I use for three photos*. Two constraints are stated on the page: creating or editing books requires write access, and the book is opened in Chatbooks to review it before ordering. The page also says the tool list is not displayed because discovery requires signing in.

## Install

Connect the hosted endpoint with OAuth in the client:

```json
{
  "mcpServers": {
    "chatbooks": {
      "type": "http",
      "url": "https://mcp.chatbooks.com/mcp"
    }
  }
}
```

The client opens a browser window to sign in to Chatbooks and authorize `books:read`, `books:write` and `offline_access`, then reuses the credentials. No API key is requested.

## Limits, measured

- **No tool list without a token.** `initialize` returned **401**; the mcp.so page carries no tool list either. The permissions above come from the server's own protected-resource and authorization-server documents.
- **OAuth only.** There is no keyless path: the server requires sign-in, and the listing says write access is needed to create or edit books.
- **The server prepares, Chatbooks orders.** The listing states the book is opened in Chatbooks to review before ordering; ordering is not part of the tool description.
- **Two hosts in the OAuth documents.** The protected-resource document points at `api-prod.chatbooks.com` as the authorization server, while the metadata served from `mcp.chatbooks.com` names the mcp host for its endpoints; a client that builds URLs from the issuer document and one that builds them from the resource-host document will use different hosts.
- **Scopes exceed the request.** The protected-resource scopes are `books:read`, `books:write`, `offline_access`; the authorization-server metadata also lists `orders:read`, `cart:write` plus `openid`, `profile` and `email`.

## Where this earns its place

The catalog's print and photo surfaces are services (a print-and-mail company, a print-on-demand store), and no guide covered an official photo-book brand server before this one. Chatbooks is the same shape as the other official-company OAuth ships: the company's own endpoint, a clean 401 with a protected-resource document, scopes that separate read from write (`books:read`, `books:write`), and PKCE with dynamic client registration. It sits at **★★★☆☆** on the Media & Design shelf, as an OAuth-tier listing with its tools unread until a user signs in.

## Frequently asked

### Does Chatbooks MCP need an API key?

No. It uses OAuth only: the client opens a browser sign-in on first connect and reuses the token. The server answered **401** with a `WWW-Authenticate` header pointing at its protected-resource metadata.

### Which scopes does it request?

The protected-resource document advertises `books:read`, `books:write` and `offline_access`; the authorization-server document lists those plus `openid`, `profile`, `email`, `orders:read` and `cart:write`.

### Can I see the tool list?

Not without a token. The mcp.so page states the tool list is not shown because discovery requires signing in, and `tools/list` on the endpoint needs the OAuth token.

### Does the server place the order?

The listing says the assistant creates or edits the book and opens it in Chatbooks to review before ordering. Creating or editing needs the write scope.

### How do I connect it?

Add the hosted endpoint as a remote Streamable HTTP server and complete the OAuth sign-in in the client. The mcp.so page publishes one-step snippets for Claude Code, Cursor and VS Code.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 16, 2026 (Evening)](/hermes/mcp/sweeps/sweep-december16-2026-evening)
