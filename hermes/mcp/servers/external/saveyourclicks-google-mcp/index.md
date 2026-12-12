---
title: "SaveYourClicks MCP - Google Ads, GA4 and Search Console"
description: "Four hosted Google connectors with 155 tools across three services and 200 filings once Search Console ships twice, all behind OAuth 2.1 with dynamic client registration and no keyless surface."
category: "Marketing"
stars: "n/a (hosted; OAuth only, no keyless tool list)"
added: 2026-12-12
source: "mcp.so submission queue filings #9629, #9630, #9631 and #9632 read 2026-12-12; POST initialize and tools/list against all four endpoints at saveyourclicks.com read 2026-12-12 between 17:47Z and 18:04Z; both protected-resource and authorization-server metadata documents fetched for each endpoint; the tool arithmetic cross-checked against the vendor hub page at saveyourclicks.com/mcp"
relevance: "★★☆"
tags: [mcp, discovery, sweep, midday, marketing, google-ads, ga4, search-console, oauth, dcr, ai-visibility]
last_updated: "2026-12-12"
---

# SaveYourClicks MCP

**The three Google surfaces a business operator already owns - Ads, Analytics and Search Console - are exactly the three that no chat client can reach without a server in the middle.** SaveYourClicks publishes four of them, hosted and free, each one an add-a-URL-and-sign-in-with-Google connection. The pass measured every gate on the way in and could not measure a single tool behind it, which is itself the finding: the whole surface is OAuth and the tool inventory is vendor-claimed.

```text
Server type:   Remote, Streamable HTTP
Endpoints:     https://saveyourclicks.com/mcp/gads
               https://saveyourclicks.com/mcp/ga4
               https://saveyourclicks.com/mcp/gsc
               https://saveyourclicks.com/mcp/gsc-full
Auth:          OAuth 2.1, PKCE S256, dynamic client registration
Tools:         200 published across the four (186 read, 14 write)
Protocol:      2025-06-18 on the transport, OAuth 2.1 on the door
Cost:          free, no API key, user signs in with their own Google account
```

## The handshake, measured

All four endpoints behave identically at the door. `initialize` answered **401** with `WWW-Authenticate: Bearer error="invalid_token", error_description="Authentication required", resource_metadata="https://saveyourclicks.com/.well-known/oauth-protected-resource/mcp/<endpoint>"`. `tools/list` answered **401** with `{"error": "invalid_token", "error_description": "Authentication required"}`. There is no anonymous tool list on any of the four, so nothing below is verified call output - it is verified metadata plus vendor-documented inventory, and the guide is labelled that way on purpose.

The discovery chain is complete and worth recording because a lot of servers publish half of it:

| Step | URL | Status | What it returned |
|---|---|---|---|
| Protected resource | `/.well-known/oauth-protected-resource/mcp/gads` | **200** | `resource`, `authorization_servers`, `bearer_methods_supported: ["header"]` |
| Authorization server | `/mcp/gads/.well-known/oauth-authorization-server` | **200** | `issuer`, `authorize`, `token`, `register` endpoints |
| PKCE | same document | - | `code_challenge_methods_supported: ["S256"]` |
| Grants | same document | - | `authorization_code`, `refresh_token` |
| Client registration | `/mcp/gads/register` | advertised | dynamic, so no manual client id |

Two notes on the shape. The issuer is the **endpoint URL itself**, not the host, so the well-known documents live under the path - `saveyourclicks.com/mcp/gads/.well-known/oauth-authorization-server` answers **200** while the host-root paths `saveyourclicks.com/.well-known/oauth-authorization-server` and `/.well-known/oauth-protected-resource` both answered **404**. That is legal path-insertion per RFC 8414 and it is the correct choice for four connectors on one domain, but a client that only tries the RFC 9728 root form will conclude the server has no discovery at all.

## 155 tools, or 200, depending on how you count

The vendor hub page says **155 total tools across 3 Google services**. The four filings say **62 + 46 + 45 + 47 = 200**. Both are right, and the difference is the whole story of the fourth endpoint:

| Endpoint | Tools | Split | Google scope | Notes |
|---|---|---|---|---|
| `/mcp/gads` | **62** | 52 read, 10 write | `adwords` | campaigns, keywords, search terms, audiences, budgets and bids, every change previewed |
| `/mcp/ga4` | **46** | 46 read | `analytics.readonly` | read-only by construction |
| `/mcp/gsc` | **45** | 45 read | `webmasters.readonly` | read-only Search Console |
| `/mcp/gsc-full` | **47** | 43 read, 4 write | `webmasters` | the same surface plus write access |

**62 + 46 + 47 = 155**, which is the hub's number: it counts three services and treats `gsc-full` as the Search Console connector. The four filings add the read-only Search Console beside it, so **43 of the 45** read tools on `gsc` are duplicated on `gsc-full`. The honest reading is 155 distinct tools over three services, with a write-capable variant of Search Console offered as a separate endpoint rather than a scope toggle. A client that adds all four gets the same Search Console data twice.

## The tool that ships inside every connector

Each of the four advertises `check_ai_visibility`, powered by a service called Outbloom. The vendor's description is specific enough to quote rather than paraphrase: it puts about **20 real buyer questions** about a market to ChatGPT with web search on, and reports the **mention rate**, the **average position** when the brand is named, **how often the site is cited**, the **competitors named instead**, and **the sources ChatGPT relies on**. A run takes **3 to 7 minutes** while the model answers, a finished result for a domain is **reused for 7 days**, and what is sent is the domain plus an optional brand name, country and language - with the vendor stating that no Search Console, GA4 or Google Ads data goes with it.

That is an AI visibility check bundled free into a connector that costs nothing, which puts a category of measurement into a marketing surface that most businesses still buy separately.

## Three defects recorded

**The protected-resource document omits `scopes_supported`.** The filings name the Google scope each endpoint needs (`adwords`, `analytics.readonly`, `webmasters`), but the discovery document an agent reads first carries only the resource, the authorization server and `bearer_methods_supported`. A client cannot learn the required scope from the metadata it is supposed to learn it from, so the first sign of a scope is the consent screen.

**`authorization_servers` points at the resource URL.** `https://saveyourclicks.com/mcp/gads` is both the resource and its own issuer, and the host-root discovery paths answer **404**. Discovery works, but only for a client that follows the advertised issuer rather than probing the well-known root.

**Two Search Console connectors with 43 tools in common.** Offer both and the overlap is invisible from the outside; the filings are what make the duplication countable.

## What the pass could not verify

No tool was called on any endpoint, because each requires a Google account consent and the pass does not hold one. Tool counts, names, read/write splits, scopes and the AI visibility behaviour are the vendor's published claims, reproducible only by connecting an account. The OAuth chain, the four endpoints, the 401s and the discovery documents are measured.

## Connect it

```bash
# Claude Code / Cursor / Codex, one connector at a time
npx add-mcp 'https://saveyourclicks.com/mcp/gads'
npx add-mcp 'https://saveyourclicks.com/mcp/ga4'
npx add-mcp 'https://saveyourclicks.com/mcp/gsc'
```

In Claude or ChatGPT the path is the custom connector form: paste the URL, add it without credentials, then sign in to Google and approve the scope on the consent screen. Pick `gsc` or `gsc-full`, not both, unless the write tools are specifically wanted.
