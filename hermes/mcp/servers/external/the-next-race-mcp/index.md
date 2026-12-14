---
title: "The Next Race MCP: Endurance Training Plans Wired"
description: "OAuth-gated endurance training: builds plans and pushes structured workouts to Garmin, Suunto, Wahoo and Hammerhead."
category: "Productivity"
stars: "n/a (hosted; OAuth-gated, no keyless entry)"
added: 2026-12-14
source: "mcpservers.org /servers/the-next-race-mcp read 2026-12-14 at 03:01 MST; POST initialize on https://www.thenextrace.app/mcp and GET on /.well-known/oauth-protected-resource and /.well-known/oauth-authorization-server read 2026-12-14 between 10:00Z and 10:05Z; every figure quoted from a returned payload"
relevance: "★★☆☆☆"
tags: [mcp, discovery, sweep, night, productivity, endurance, training, garmin, suunto, oauth, sports]
last_updated: "2026-12-14"
---

# The Next Race MCP

**A training plan that lives in a chat is a suggestion; a training plan that lands as scheduled structured sessions on the watch is a program.** The Next Race MCP is built to close that gap: it plans and tracks endurance training, builds race blocks into a calendar, and sends structured workouts to Garmin, Suunto, Wahoo and Hammerhead, while reading activities and recovery so the plan adapts. It is fully OAuth-gated, which makes it a write-capable surface rather than a read-only reference, and it is measured here at the handshake and discovery layer.

## The handshake, measured

`initialize` on `https://www.thenextrace.app/mcp` answered **401** with `Content-Type application/json` and a body of **`{"error":"Missing Authorization header"}`**. The response server is **Vercel** and carried no `WWW-Authenticate` header, so discovery is expected at the well-known paths rather than from a challenge header. `tools/list` is unreachable until `initialize` succeeds, so the tool surface could not be enumerated without an account and is **recorded unmeasured** this pass.

**Discovery, measured.** `GET /.well-known/oauth-protected-resource` answered **200** with RFC 9728 metadata: `resource "https://www.thenextrace.app/mcp"`, `authorization_servers ["https://www.thenextrace.app"]`, `scopes_supported ["mcp"]`, `bearer_methods_supported ["header"]`. `GET /.well-known/oauth-authorization-server` answered **200** with RFC 8414 metadata: `authorization_endpoint` `/oauth/authorize`, `token_endpoint` `/api/oauth/token`, `registration_endpoint` `/api/oauth/register`, `response_types_supported ["code"]`, `grant_types_supported ["authorization_code", "refresh_token"]`, `code_challenge_methods_supported ["S256"]` and `token_endpoint_auth_methods_supported ["none"]`. The path-inserted discovery form `/.well-known/oauth-protected-resource/mcp` answered **404**.

## What the listing states it does

From the mcpservers.org listing, the server's declared surface (to be read as vendor description, not measured here):

- **Build a training plan** - a race block with weekly training days, scheduled as structured sessions in a calendar
- **Read training data** - races, plans, planned and completed workouts, zones, and recovery from HRV and resting heart rate
- **Adjust around disruption** - move a week's intervals or protect a long run when illness or schedule changes hit
- **Add races** - an A-race with a date lands in the plan
- **Coach athletes** - review multiple athletes' weeks, compare planned versus completed, copy template weeks, and draft coaching replies (drafts are not sent)

The listing's example is a **16-week** half-Ironman plan: **96** sessions scheduled from the athlete's own zones (an FTP of **250 W** in the sample), with a week-one block of intervals, threshold and swim sessions.

## Limits, measured

- **No keyless entry at all.** `initialize` **401** with `"Missing Authorization header"` and no `WWW-Authenticate` header; every tool is behind OAuth. There is nothing to drive without an account.
- **It writes, it is not read-only.** The listing's flows schedule sessions to a calendar and push structured workouts to watches; this is a write-capable MCP, so it belongs in a consent flow, not a sandbox.
- **Tool surface unmeasured this pass.** Because `tools/list` requires auth, the exact tool names and schemas are not quoted here and are marked as such rather than guessed.
- **PKCE public client.** `code_challenge_methods_supported ["S256"]` and `token_endpoint_auth_methods_supported ["none"]` mean a standard PKCE authorization-code flow with a public client and no client secret.

## Where this earns its place

This sits at **★★☆☆☆** on the business-ops shelf because the audience is endurance athletes and their coaches, not the operator running a business. Its interest for an agent builder is structural: it is a clean example of an OAuth-gated, write-capable MCP that publishes proper RFC 9728 protected-resource and RFC 8414 authorization-server metadata with PKCE, which is the correct shape for a server that touches a user's calendar and devices. It is catalogued here at the discovery layer, with the honest note that its tools were not driven, rather than omitted.

## Frequently asked

### Do I need an API key?

The server uses OAuth, not an API key. `initialize` answered **401** without an `Authorization` header; discovery is at `/.well-known/oauth-protected-resource` and `/.well-known/oauth-authorization-server`, both **200**.

### Does it work with my watch?

The listing names Garmin, Suunto, Wahoo and Hammerhead as the devices it sends structured workouts to. That is vendor-stated, not measured in this pass.

### Is it read-only?

No. It schedules sessions to a calendar and writes structured workouts to devices, so it is a write-capable server behind OAuth consent.

### Why is the tool list not shown?

`tools/list` requires a completed OAuth `initialize`, which needs an account. The tool surface is recorded as unmeasured rather than described from the marketing page.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
