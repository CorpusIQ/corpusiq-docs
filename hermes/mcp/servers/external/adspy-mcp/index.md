---
title: "Adspy MCP - Competitor Ad Creative Research in the Assistant"
description: "Meta and Google ad creatives in an MCP client with hook, angle, format, CTA and transcript per ad, plus organic posts later run as ads."
category: Marketing / Advertising Intelligence
stars: n/a (paid, from $19 a month; OAuth sign-in or API key)
added: 2026-10-26
source: "live MCP probe on www.adspy.sh/mcp (HTTP 401 invalid_token) + RFC 9728 protected resource and authorization server metadata + vendor pricing page + mcp.so feed card 2026-10-26T09:48Z"
relevance: ★★★
tags: [advertising, meta-ads, google-ads, tiktok, creative-research, competitor-analysis, marketing, oauth]
last_updated: "2026-12-26"
---

# Adspy MCP

**Competitor research that used to mean a browser tab per advertiser, now a question in the assistant you already pay for.**

```
Server type: Remote (Streamable HTTP)
Endpoint:    https://www.adspy.sh/mcp
Transport:   JSON-RPC 2.0 over HTTP
Auth:        OAuth 2.1 authorization code with PKCE, plus a client ID metadata document
Tools:       49, in eight vendor-published groups: Start 4, Find 5, Read 10, Fetch 2, Social posts 7, Keep 12, Export 4, Deliveries 5
Built by:    Adspy (adspy.sh)
Registry:    sh.adspy/adspy (official MCP registry, version 1.0.0, active)
```

## Why This Matters for Operators

Every operator eventually asks what a competitor is actually running. The answer decides creative, offer and channel, and almost nobody gets it from the public ad libraries because reading them by hand is a second job.

The interesting part of this server is that it does not connect an ad account. It reads public advertising, so the analysis is available to a business that has no relationship with the competitor and no access to their spend. What it gives back per advert is the hook, the angle, the format, the call to action and a transcript, which is the material you would otherwise screenshot and describe to somebody.

## What It Actually Does

`initialize` on the endpoint returned **HTTP 401** with `{"error":"Connect an authorized Adspy account.","code":"invalid_token"}`, so the capability below is read from the server's own discovery documents and the vendor's published product, and this guide says which is which.

The RFC 9728 protected resource at `/.well-known/oauth-protected-resource` returned `resource: https://www.adspy.sh/mcp`, a single authorization server at `https://www.adspy.sh`, header bearer tokens, and five scopes: `read`, `write`, `discovery`, `export`, `usage`, with `resource_name: Adspy creative research`.

The authorization server metadata returned `issuer: https://www.adspy.sh` with `/oauth/authorize`, `/oauth/token`, `/oauth/revoke` and `/oauth/register` endpoints, `response_types_supported: ["code"]`, authorization code and refresh grants, PKCE `S256`, `token_endpoint_auth_methods_supported: ["none"]`, and `client_id_metadata_document_supported: true` - a modern profile where the client identifies itself by a hosted metadata URL instead of a pre-registered secret.

Per the vendor, the library holds 2.2M+ unique creatives across 7.5M+ ads indexed from 2.5K+ brands tracked. Sources are Meta (Facebook and Instagram ads, and Instagram posts), Google (Google and YouTube ads, and YouTube posts), TikTok (ads shown in Europe, the UK, Switzerland, Turkey and Brazil, and TikTok posts) and Pinterest (ads shown in the EU, Norway, Turkey and Brazil; Pinterest posts are not covered). Each result returns the hook, angle, format, CTA and a full transcript. Findings can be saved into collections with notes, and an ad can be traced to the same creative later run as an organic post, or the reverse.

### What it costs

| Plan | Price | Sources | Followed brands | New brands a month | Users |
|---|---|---|---|---|---|
| Starter | $19/mo | one of Meta, Google, TikTok or Pinterest | 5 | 5 | 1, extra user +$5 |
| Pro | $39/mo | every source | 15 | 15 | 1, extra user +$15 |
| Scale | $99/mo | every source | 100 | 50 | 3, extra user +$29 |
| Enterprise | contract | every source plus the REST API | by contract | by contract | by contract |

There are no credits: a plan is a price, its sources and two numbers, the brands it follows and the new brands it adds a month. A new brand is one Adspy does not hold yet. Every plan starts with a 3-day free trial, card required. Pro and Scale include Studio, the vendor's own workspace, and deliveries of new creatives to Google Drive, Dropbox or OneDrive (Pro weekly, Scale daily).

## What It Does Not Do

- **No spend and no ROAS.** It reads what brands run and for how long, not what it cost them. Any claim about competitor budget built on this data is invention.
- It does not connect an ad account, so it cannot read your own campaigns and it is not a replacement for a Google Ads or Meta Ads connector.
- There is no free tier on the endpoint; the entry point is a 3-day subscription trial, card required.
- The endpoint still needs a session to read tool schemas, so argument names in this guide are not quoted as schema; since this pass the vendor publishes the 49 tool names on its site, which is where the group counts come from.
- Library coverage per brand is the vendor's claim and was not sampled from outside an account. The vendor does take requests to add a missing brand.

## FAQ

### Is this competitive intelligence or ad management?
Research. It answers what a brand is running, in what format, with which hook, and for how long a creative has survived, which is a decent proxy for whether it works. It cannot launch, pause or budget anything.

### Why does the OAuth profile matter?
Because a client that only supports static secrets cannot complete the flow, while any client that supports PKCE and client metadata documents can register itself. `token_endpoint_auth_methods_supported: none` plus PKCE is the public-client pattern, and `client_id_metadata_document_supported: true` means no manual app registration.

### How long a creative has run is a signal, is it not?
It is the only performance proxy the public data offers, and the vendor exposes it as duration per ad. Treat it as evidence of what a brand kept, not as a measured result.

### Does it cover TikTok ads?
Yes, on any plan whose sources include TikTok: TikTok ads shown in Europe, the UK, Switzerland, Turkey and Brazil, plus TikTok posts. Pinterest is the fourth source (ads in the EU, Norway, Turkey and Brazil; posts not covered). Starter covers exactly one source chosen by the buyer, so a TikTok-first brand can take TikTok alone or pick Pro or Scale for every source.

## The Operator Test

Pick the competitor you lose deals to and ask for their ads from the last ninety days with the openings quoted. If the first three hooks are better than yours, the $39 was the cheapest creative brief you will get this quarter.

Pairs with `paidsync-mcp` and `adrails-mcp` for running campaigns, and with `openadlibrary-mcp` for a second read on the same public ad data, because research, execution and measurement are three different legs.
