---
title: "AdTo - Deep Links and Install Attribution for Apps"
description: "Twenty-three tools for mobile deep links, install attribution and revenue read by campaign, with a free tier under 10,000 monthly active users and no card."
category: "Marketing"
stars: "n/a (hosted; initialize answers 401 with a protected-resource document)"
added: 2026-12-04
source: "https://api.adto.app/mcp probed on 2026-12-04 at 21:40 MST with initialize and the RFC 9728 protected-resource document; registry app.adto/mcp 1.0.0; https://docs.adto.app/guides/automation-and-agents/ (118,888 bytes) and https://adto.app/pricing read the same hour; chatmcp/mcpso filing #8879"
relevance: "★★★"
tags: [mcp, discovery, sweep, evening, attribution, deep-links, mobile, apps, analytics, marketing, oauth, remote-mcp]
last_updated: "2026-12-04"
---

# AdTo

**Install attribution is usually the number nobody can trace. AdTo answers the three questions behind it from inside the assistant: which link brought this install, which campaign brought this revenue, and is this app's deep-link setup actually working - with the link objects themselves editable over the same connection.**

This is the first mobile **app install-attribution** surface in this catalog. The affiliate tracking that is already here (wecantrack) measures clicks that end in a sale on a website; AdTo measures clicks that end in an install of an app, on the stores, with the SDK on the other side of the decision.

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://api.adto.app/mcp
Auth:          OAuth 2.1 with PKCE, or a Bearer API key for servers and CI
Registry:      app.adto/mcp 1.0.0
Discovery:     401 on initialize with resource_metadata pointing at /.well-known/oauth-protected-resource/mcp
SDKs:          Flutter and React Native, plus adto.js for web pixels
Billing unit:  monthly active users, not clicks
```

## The gate, measured

`initialize` without a credential answers **401** with a complete refusal:

```
WWW-Authenticate: Bearer realm="adto", error="invalid_token",
  resource_metadata="https://api.adto.app/.well-known/oauth-protected-resource/mcp"
```

and a JSON body naming the reason: `{"error": {"code": "missing_api_key", "message": "Missing API key", "request_id": "ff8bb157-85a0-447a"}}`. The request id on a refusal is the small thing that makes a support ticket possible.

The protected-resource document answers **200** and is complete:

```json
{
  "resource": "https://api.adto.app/mcp",
  "authorization_servers": ["https://api.adto.app"],
  "bearer_methods_supported": ["header"],
  "scopes_supported": ["mcp"],
  "resource_name": "AdTo",
  "resource_documentation": "https://docs.adto.app/guides/automation-and-agents/"
}
```

One scope, one authorization server on the same host, and a documentation pointer on the resource itself. No tool schema was captured, because the gate refuses before `tools/list` - so the tool list below is the vendor's filing, not a measurement.

## The tool surface, as filed

**Twenty-three tools in three groups.**

| Group | Tools |
|---|---|
| Links | `list_links`, `get_link`, `list_link_groups`, `create_link`, `create_links`, `upsert_link`, `clone_link`, `update_link`, `delete_link`, `restore_link`, `create_temp_link`, `resolve_link`, `link_health` |
| Attribution and analytics | `get_attribution`, `overview`, `attribution_quality`, `retention`, `analytics` |
| Apps and setup | `list_apps`, `setup_status`, `create_app`, `update_app`, `get_flutter_snippet` |

Three details are worth more than the count. `delete_link` ships beside `restore_link`, so a mistaken deletion is reversible. `link_health` and `setup_status` turn the two things that silently break attribution - a universal link that does not open the app, and an app link that was never registered - into a check the agent can run. And `analytics` slices by link, campaign, country or ad network, which is the shape a weekly report needs rather than a raw event dump.

## Pricing, read on the day

AdTo bills **monthly active users**, not clicks and not links, and it publishes the ladder on its pricing page:

| Plan | Price | Ceiling |
|---|---|---|
| Free | $0 a month | under 10,000 monthly active users |
| Starter | $19 a month | under 75,000 |
| Growth | $39 a month | under 150,000 |
| Scale | $99 a month | under 500,000 |
| Custom | contacted | over 500,000 |

Every plan carries events with no monthly cap, signed webhooks, deep links and attribution; links on your own domain start at Growth. A year costs ten months' price, there is a **14-day refund**, **no credit card** is needed for the free tier, and Creem is the merchant of record handling VAT and sales tax. Monthly active users are counted by the SDK per device over 30 days, and the page states this is close to what Firebase or Google Analytics reports for the same app.

## What the documentation covers, measured

The automation guide is a real integration document rather than a landing page: it covers connecting an agent to the MCP server, signing requests for the REST API, create-read-update-delete, **bulk link creation from a CSV**, exporting links and click counts, **a temporary link for every CI build**, QR codes, public resolve, and rate limits for scripts. It also publishes agent-facing resources - a `SKILL.md`, an `llms.txt`, a "Set up with your agent" button and a "Copy for AI" action on the Apps page - which is a vendor treating agents as a first-class client rather than a marketing phrase.

The surrounding docs answer the questions that decide whether attribution can be trusted at all: how a tap is routed, how attribution is decided, the fraud rules, a page titled "What AdTo does not do", and the privacy handling of device data.

## Limits recorded

- **Nothing was driven.** The endpoint gates at `initialize`, so tool names, arguments and return shapes are the filing's description, not a measured schema. No claim is made here about what a call returns.
- **Attribution depends on the SDK.** An app without the Flutter, React Native or web-pixel integration installed will not produce installs to attribute, whatever the link does.
- **The billing unit scales with the app, not with usage.** A consumer app that crosses 10,000 monthly active users starts paying whether or not it makes an attribution query that month.
- **One scope (`mcp`) covers the whole surface**, including the write tools, so an OAuth grant is not narrowed per tool.
- **The vendor's own gaps are documented, not hidden** - the "What AdTo does not do" page is part of the docs set and worth reading before promising a client an attribution guarantee.

## Connect it

```
claude mcp add --transport http adto https://api.adto.app/mcp
```

Or in a JSON client:

```json
{
  "mcpServers": {
    "adto": {
      "type": "http",
      "url": "https://api.adto.app/mcp",
      "headers": { "Authorization": "Bearer ${ADTO_API_KEY}" }
    }
  }
}
```

The Bearer form is the one for servers and CI; interactive clients should use the OAuth flow, which the 401 above points at.

**See also:** [AffiliateSpy MCP - Affiliate Program and Ad Intelligence](/hermes/mcp/servers/external/affiliatespy-mcp/), [Boxtrack MCP - Packaging and Print Operations](/hermes/mcp/servers/external/boxtrack-mcp/)
