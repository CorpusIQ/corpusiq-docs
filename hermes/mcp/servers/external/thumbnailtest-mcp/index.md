---
title: "ThumbnailTest MCP - YouTube Thumbnail A/B Testing"
description: "YouTube thumbnail and title A/B testing behind OAuth: list channels and tests, read per-variation results, and start a new test."
category: "Marketing / YouTube"
stars: "n/a (hosted vendor server; no Official MCP Registry record or mcp.so listing at this pass)"
added: 2026-12-21
source: "chatmcp/mcpso issue #10421 read 2026-12-21; https://api.thumbnailtest.com/mcp answered initialize with HTTP 401 and a WWW-Authenticate resource_metadata pointer; the protected-resource document answered 200 on both well-known routes and the authorization-server document answered 200 on app.thumbnailtest.com; https://api.thumbnailtest.com/openapi answered 200 (ThumbnailTest API 1.0.0, 8 paths); the pricing page read the same day"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday-supplement, youtube, thumbnails, titles, ab-testing, oauth, creators]
last_updated: "2026-12-21"
---

# ThumbnailTest MCP

**A YouTube thumbnail and title A/B testing service exposed to an assistant over OAuth 2.1: list the channels and tests a team owns, read how each variation performed, and start a new test on a live video.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://api.thumbnailtest.com/mcp
Auth:          OAuth 2.1 authorization code with PKCE S256 and dynamic registration; or a team API key as Bearer
Scopes:        3 (tests.read, analytics.read, tests.create)
Tools:         5 named in the filing (list_channels, list_tests, get_test, get_test_results, create_test); not read live
Docs:          https://api.thumbnailtest.com/docs (Scalar over /openapi)
Category:      Marketing / YouTube
```

## The handshake, measured

A keyless `initialize` at `https://api.thumbnailtest.com/mcp` answered **HTTP 401** with `WWW-Authenticate: Bearer resource_metadata="https://api.thumbnailtest.com/.well-known/oauth-protected-resource/mcp"` and a plain JSON body `{"error":"Unauthorized"}`. The header carries no `realm` and no `scope`; the scopes are in the documents.

The protected-resource document answered **HTTP 200 on both routes** (`/.well-known/oauth-protected-resource/mcp` and the bare path): `resource` `https://api.thumbnailtest.com/mcp`, `authorization_servers` `["https://app.thumbnailtest.com"]`, `scopes_supported` `["tests.read", "analytics.read", "tests.create"]`, `bearer_methods_supported` `["header"]`, `resource_name` "ThumbnailTest", and `resource_documentation` `https://api.thumbnailtest.com/docs`.

The authorization server sits on a **different host** from the resource. `https://app.thumbnailtest.com/.well-known/oauth-authorization-server` answered **HTTP 200**: issuer `https://app.thumbnailtest.com`, `authorization_endpoint` `/oauth/authorize`, `token_endpoint` `/api/oauth/token`, `registration_endpoint` `/api/oauth/register`, `revocation_endpoint` `/api/oauth/revoke`, the same three scopes, `response_types_supported` `["code"]`, `grant_types_supported` `["authorization_code", "refresh_token"]`, `code_challenge_methods_supported` `["S256"]`, `token_endpoint_auth_methods_supported` `["none", "client_secret_post", "client_secret_basic"]`, and `authorization_response_iss_parameter_supported` true.

Because `initialize` is gated, `tools/list` was not read. The five tool names below come from the filing (#10421, `seraph14`, 2026-12-21T17:42:56Z); the REST surface they wrap was read from the vendor's own specification.

## The API behind the server

`https://api.thumbnailtest.com/docs` is a Scalar page loading `https://api.thumbnailtest.com/openapi` (**HTTP 200**, 39,158 bytes, title "ThumbnailTest API" 1.0.0, a single security scheme: HTTP bearer API key). It names **eight** paths:

- `GET /tests` (filters `testIds`, `channelIds`, `type`, `testSpeed`, `status`, `take`, `skip`) and `POST /tests`
- `GET /tests/channel/{channelId}` and `GET /tests/{id}`
- `GET /tests/{id}/analytics` and `GET /tests/{id}/results` (per variation: views, impressions, CTR, average view duration; `?format=csv` returns the in-app export; requires `analytics.read`)
- `GET /me` and `GET /me/channels` (the team the key belongs to, and the channels it may touch)

The `POST /tests` body fixes the vocabulary the MCP tools will use: `videoId` (1 to 15 chars), `channelId` matching `^UC[\w-]{22}$`, `type` `THUMBNAIL` | `TITLE` | `THUMBNAIL_TITLE`, `testSpeed` `HOURLY` | `DAILY`, `testLength` 1 to 365 (days or hours by speed), `thumbnails` 1 to 10 public image URLs, `titles` 1 to 10 strings of at most 100 characters, `notes` aligned to the variations, `includesOriginal` (default false), `delay` 0 to 30, and a `startDate` (`YYYY-MM-DD`, DAILY) or `exactStartDate` (ISO, HOURLY). The specification says images are validated before a test is created.

## Plans, from the vendor's pricing page

Basic **$29** a month (1 channel), Pro **$49** (up to 3 channels), Business **$99** (up to 10 channels); yearly prices are listed lower on the same page. **API Access** and Zapier appear on the Pro and Business rows only, not on Basic. The page also states a 14-day money-back guarantee. The filing says the MCP server needs a Pro or Business plan; the pricing page confirms API Access is not part of Basic.

## Where this earns its place

The catalog's YouTube shelf is transcripts, research and hosting: [Tubask MCP](/hermes/mcp/servers/external/tubask-mcp), [TubeScout MCP](/hermes/mcp/servers/external/tubescout-mcp/), [Commentfile MCP](/hermes/mcp/servers/external/commentfile-mcp/) and [Listenbox MCP](/hermes/mcp/servers/external/listenbox-mcp/); ShortsMonkey, a YouTube outlier-research entry, sits in the index without a guide. ThumbnailTest is the **first server in the tree that manages thumbnail and title experiments on a live video** and returns a per-variation result set.

The vendor's comparison page against YouTube's built-in Test & Compare claims that YouTube caps a test at three mixes with daily scheduling only, while this platform takes more variations, hourly or daily rotation, title, thumbnail or combined tests, and a chosen winner metric. Those are the vendor's words, not measured here; the eight REST paths and the `THUMBNAIL_TITLE` test type above are from the specification.

## Verification

- `initialize` at `https://api.thumbnailtest.com/mcp` answered **HTTP 401** with `WWW-Authenticate: Bearer resource_metadata="https://api.thumbnailtest.com/.well-known/oauth-protected-resource/mcp"` and body `{"error":"Unauthorized"}`.
- `https://api.thumbnailtest.com/.well-known/oauth-protected-resource/mcp` and the bare well-known route each answered **HTTP 200**; three scopes, authorization server `https://app.thumbnailtest.com`.
- `https://app.thumbnailtest.com/.well-known/oauth-authorization-server` answered **HTTP 200** with authorize, token, register and revoke endpoints, S256, and authorization code plus refresh token.
- `https://api.thumbnailtest.com/openapi` answered **HTTP 200**: "ThumbnailTest API" 1.0.0, 8 paths, bearer API key.
- `https://thumbnailtest.com/pricing/` read for the plan rows and the API Access column.
- Filing: chatmcp/mcpso issue **#10421** by `seraph14`, 2026-12-21T17:42:56Z.
- No Official MCP Registry record for the term `thumbnailtest` (search returned 0 servers) and no mcp.so listing at `/servers/thumbnailtest` (404) at this pass. No account was created and no OAuth token was held.

## Frequently asked

### Do I need a paid plan to use the MCP server?

The filing says yes, a Pro or Business plan. The vendor's pricing page lists API Access on Pro ($49 a month) and Business ($99) only; Basic ($29) carries no API Access row.

### Which scopes does the server ask for?

`tests.read`, `analytics.read` and `tests.create`. The results endpoint is documented as requiring `analytics.read`; test creation needs `tests.create`.

### Can an assistant start a test on its own?

Yes, through `create_test`, with the scopes granted at consent. A test creation takes the video id, the channel id, the variation list and the schedule from the API specification above.

### Does this replace YouTube's own Test & Compare?

The vendor markets it as the alternative; YouTube's built-in tool is limited to a few thumbnail mixes on the vendor's comparison page. The catalog does not measure YouTube's tool here.

### Is the tool list verified?

No. The endpoint refuses `initialize` without a token, so the five tool names come from the filing and the eight REST paths from the vendor's OpenAPI document. This is the gate-plus-specification evidence tier.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 21, 2026 (Midday Supplement)](/hermes/mcp/sweeps/sweep-december21-2026-midday-supplement)
- [Tubask MCP - Hosted YouTube Intelligence for AI Agents](/hermes/mcp/servers/external/tubask-mcp)
- [Listenbox MCP - Podcast Hosting for YouTube Creators](/hermes/mcp/servers/external/listenbox-mcp/)
