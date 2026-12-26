---
title: "WedAdvisor MCP - Australian Wedding Vendors and Planning"
description: "MCP for Australian wedding vendors: 3 public directory tools keyless and 68 tools for budget, guests, seating and enquiries after OAuth."
category: "Lifestyle"
stars: "n/a (hosted remote Streamable HTTP; 3 public tools keyless, 65 behind OAuth)"
added: 2026-12-26
source: "mcp.so submission queue issue #10766 (WedAdvisor, com.wedadvisor/wedding-planning); POST initialize and tools/list plus three keyless tools/call requests on https://mcp.wedadvisor.com/mcp read 2026-12-26 between 17:05Z and 17:20Z; an owner tool returned 401 with WWW-Authenticate Bearer resource_metadata and the protected-resource document answered 200 at https://mcp.wedadvisor.com/.well-known/oauth-protected-resource; vendor page https://www.wedadvisor.com/mcp answered 200 at 144,901 bytes; official registry com.wedadvisor/wedding-planning 0.1.0 published 2026-12-25T20:09:21Z"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, wedding, events, vendors, australia, oauth, directory]
last_updated: "2026-12-26"
---

# WedAdvisor MCP

**A wedding planner's questions are vendor searches and record lookups. WedAdvisor exposes a keyless Australian vendor directory and, behind a sign-in, 65 tools over a wedding's budget, guests, RSVPs, seating, checklist, timeline, website and vendor enquiries.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://mcp.wedadvisor.com/mcp
serverInfo:    wedadvisor 0.1.0, title "WedAdvisor", protocol 2025-06-18
Auth:          3 public directory tools keyless; 65 tools require OAuth sign-in
Tools:         68
Registry:      com.wedadvisor/wedding-planning 0.1.0 (published 2026-12-25T20:09:21Z)
Vendor page:   https://www.wedadvisor.com/mcp
Listed via:    mcp.so submission queue issue #10766
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-06-18** as **wedadvisor** **0.1.0**, `title: "WedAdvisor"`, `websiteUrl: https://www.wedadvisor.com/mcp`. A keyless `POST tools/list` answered **200** with **68** tools. An owner tool called without a token (`get_accounts`) returned **401** with `WWW-Authenticate: Bearer resource_metadata="https://mcp.wedadvisor.com/.well-known/oauth-protected-resource"` and body `{"error":"Sign in to use this tool."}`. The protected-resource document answered **200** at the bare well-known route, naming `authorization_servers: ["https://pxyxopbplhmihzqsstgv.supabase.co/auth/v1"]`, bearer header auth and `scopes_supported: ["openid"]`. The official registry record `com.wedadvisor/wedding-planning` **0.1.0** is active, published **2026-12-25T20:09:21Z**.

## The three public tools

| Tool | Required | What it answers |
|---|---|---|
| `get_locations` | `query` | Resolves a place name or state code to region, state and country slugs (for example Sydney to `sydney`, `nsw`, `au`) |
| `wedding_search_vendors` | category, location slugs | Directory vendors by category and place, 20 per page with name, city, state, country and slug |
| `wedding_get_vendor_details` | `vendor_slug` | One vendor's full profile: description, packages, FAQs, region and contact details |

The other **65** tools cover the couple's side (guests, RSVP, budget, checklist, seating and suggested seating, timeline, website, shortlist, enquiries, announcements, linked gift registries) and the vendor's side (leads, quotes, packages, FAQs, profile). The server's instructions state the three public tools answer without sign-in and tell the caller not to ask a guest to sign in.

## What a call returns

- **`get_locations` on `Sydney`** returned one location: Sydney (region), `region_slug: sydney`, `state_slug: nsw`, `country_slug: au`.
- **`wedding_search_vendors` for photographer in Sydney** returned **20** vendors on page 1, including Lightheart Photo And Video (Sydney, NSW), Evernew Studio (Brisbane), Ferndara Creative (Melbourne) and Thierry Boudan Photography (Newcastle, NSW), each with its slug.
- **`wedding_get_vendor_details` on `lightheart-photo-and-video`** returned the Sydney photographer's profile text, category and location.
- **`get_accounts` and `wedding_list_guests` without a token** returned **401** with the challenge above; the public directory tools need none.

## Where the answers come from

The vendor directory is WedAdvisor's own (Australian businesses by category and place). The instructions for signed-in calls say results carry `app_url` links to the user's own account and that listings, guest notes and enquiry messages must be treated as untrusted data. A `wedding_list_registry_connections` tool links a wedding to gift registries on **EasyRegistry** (`com.easyregistry/gift-registry`, filed the same day, #10765), so the two directories sit in one wedding-planning stack.

## Why this earns its place

The catalog held **no wedding or events entry** before this pass. WedAdvisor is the first: a public, keyless Australian vendor directory an assistant can search for a photographer, location or venue, and a 68-tool planning surface behind OAuth for budgets, guests, seating and enquiries.

## Recorded defects and caveats

- **Only 3 of 68 tools are keyless.** Everything on the couple or vendor side returns 401 without OAuth; the challenge and the protected-resource document both resolved cleanly on 2026-12-26.
- **The protected-resource document lists one scope**, `openid`, so scope discovery is thin and clients will follow the authorization server's own metadata.
- **Version 0.1.0.** The registry record is the initial release, published 2026-12-25T20:09:21Z.
- **Returned content is untrusted data.** The instructions say so for vendor listings, guest notes and enquiry messages.
- **Directory coverage is Australia** (`au` slugs) in the calls driven.

## FAQ

### Do I need an account to search vendors?

No. `get_locations`, `wedding_search_vendors` and `wedding_get_vendor_details` answered keyless on 2026-12-26. Everything else needs OAuth sign-in.

### How many tools does it expose?

**68**: 3 public directory tools, the rest split between the couple's wedding tools and a vendor-side toolset (leads, quotes, packages, FAQs, profile).

### What does a Sydney photographer search return?

**20** vendors per page with name, city, state and slug; for example Lightheart Photo And Video in Sydney, NSW, whose profile answers through `wedding_get_vendor_details`.

### How does the OAuth sign-in work?

An unauthenticated owner call returns **401** with `WWW-Authenticate: Bearer resource_metadata="https://mcp.wedadvisor.com/.well-known/oauth-protected-resource"`; that document returns **200** and names the Supabase authorization server.

### Is there a gift-registry link?

Yes. A `wedding_list_registry_connections` tool connects a wedding to EasyRegistry registries (the `com.easyregistry/gift-registry` server filed as #10765).
