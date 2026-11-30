---
title: "ASOClimb MCP - App Store Keyword Ranks in the Chat"
description: "Fifty-two App Store and Google Play tools for keyword ranks, autocomplete demand and keyword gaps, behind one workspace and two scopes."
category: "Marketing"
stars: "n/a (closed product, no public repository; the directory card was stamped 2026-11-30T17:11Z and the server answered as asoclimb on protocol 2025-03-26)"
added: 2026-11-30
source: "mcp.so feed card /servers/asoclimb (2026-11-30T17:11Z) and the official registry record com.asoclimb/aso (1.0.0, 1.0.1, 1.0.2); keyless initialize and tools/list on https://asoclimb.com/mcp the same day, a tools/call returning HTTP 403, and the scopes, setup steps and plan table read from /.well-known/oauth-protected-resource, the vendor docs page and the vendor pricing page"
relevance: "★★"
tags: [app-store-optimization, aso, app-store, google-play, keyword-research, rank-tracking, marketing, remote-mcp, oauth]
last_updated: "2026-11-30"
---

# ASOClimb MCP

**App Store Optimization is keyword research with a hard limit on where the words can go: a title, a subtitle, a keyword field and a short description. ASOClimb turns that work into 52 MCP tools over both stores, keyword ranks observed daily, autocomplete demand read from the store itself, competitor keyword gaps, chart and new-release captures, and a copy checker that counts characters against each store's limits. The endpoint lists all 52 tools without an account; every tool call needs one.**

```
Server type:   remote Streamable HTTP
Endpoint:      https://asoclimb.com/mcp
Server:        asoclimb, protocol 2025-03-26 (initialize 200)
Auth:          OAuth 2.1 with PKCE, scopes workspace:read and workspace:write,
               or a bearer workspace API key
Tools:         52, listed keylessly
Registry:      com.asoclimb/aso, versions 1.0.0, 1.0.1 and 1.0.2
Stores:        Apple App Store and Google Play
Plans:         Free 500 API and MCP requests a month, Pro $10 a month or $100 a year
Vendor:        ASOClimb, support@asoclimb.com
```

## What answered without an account

A keyless `initialize` on **https://asoclimb.com/mcp** returned **200** on protocol **2025-03-26**, naming the server `asoclimb`. A keyless `tools/list` returned **200** with **52 tools**, each carrying its input schema and a description long enough to state what the tool spends: "Spends one keyword inspection", "Spends one autocomplete request".

The execution path is closed. A `tools/call` sent without a token came back **HTTP 403 Forbidden**, and a second attempt with a browser user agent returned the same. That is the whole evidence boundary for this entry: the tool surface is real and legible, the results are not reproducible here. Nothing below is a driven number.

## The key is one workspace and two scopes

The protected-resource metadata at **https://asoclimb.com/.well-known/oauth-protected-resource** returned **200** and named the resource `https://asoclimb.com/mcp`, the authorization server `https://asoclimb.com`, `bearer_methods_supported: ["header"]` and exactly two scopes:

- `workspace:read` reads tracked apps, keywords, ranks and history, saved inspections, competitors, charts and usage.
- `workspace:write` additionally tracks or untracks apps and keywords, adds competitors, and runs the live checks that count against the monthly allowance.

The vendor states a connection is scoped to one workspace and to one of the two permission levels, chosen on the approval page, and that a workspace API key from **Account > Developer** can be used instead of OAuth by clients that send fixed headers. A key can be read-only. The key prefix in the vendor's own example is `ark_live_`.

## Fifty-two tools in three groups

The vendor groups the surface as 32 read-only tools, 14 tools that change the workspace or spend allowance, and 6 that belong to the Wow Keywords run. The counts reconcile against the keyless `tools/list`: **32 + 14 + 6 = 52**.

Read-only, run without a prompt: `get_account_usage`, `get_capabilities`, `search_store`, `list_applications`, `get_application`, `list_keyword_opportunities`, `list_keywords`, `get_keyword_rank_history`, `list_keyword_inspections`, `get_keyword_inspection`, `list_autocomplete_history`, `list_niche_analyses`, `list_competitors`, `get_competitor_keywords`, `list_top_chart_categories`, `top_charts`, `list_new_release_categories`, `new_releases`, `search_apps`, `get_app_profile`, `trending_apps`, `get_app_score_history`, `get_dashboard`, `get_scheduler_health`, `list_alert_events`, `get_metadata`, `simulate_metadata`, `list_metadata_drafts`, `compare_metadata_draft`, `check_listing_metadata`, `get_keyword_gap`, `list_keyword_gaps`.

Change the workspace or spend allowance, so the client asks first: `add_application`, `discover_keywords`, `track_keyword_opportunities`, `track_keywords`, `untrack_keyword`, `set_keyword_favorite`, `inspect_keyword`, `run_autocomplete`, `run_niche_analysis`, `add_competitor`, `remove_competitor`, `get_category_rank`, `save_metadata_draft`, `expand_keyword_gap`.

The Wow Keywords run: `start_keyword_research`, `get_keyword_research_status`, `get_keyword_research_results`, `save_keyword_research_draft`, `list_keyword_rank_reports`, `score_keyword_explain`.

Two of these are the ones an operator will reach for first. `simulate_metadata` checks proposed listing copy against the store's character limits and flags duplicate and wasted words without spending anything, and `get_keyword_gap` reads a tracked competitor's top 30 terms that your app does not rank for, with both ranks and modelled traffic side by side.

## What the allowance buys

The vendor's plan table, read on the same day, in Free and Pro columns:

| Item | Free | Pro |
|---|---|---|
| Apps (App Store or Google Play listings) | 1 | 50 |
| Tracked keywords, observed daily | 25 | 1,500 |
| Competitors | 5 | 200 |
| Keyword inspections a month | 25 | Unlimited |
| Niche analyses a month | 3 | Unlimited |
| Autocomplete runs a month | 25 | Unlimited |
| CSV and PDF exports a month | 3 | Unlimited |
| Rank alert rules | 3 | 100 |
| API and MCP requests a month | 500 | 50,000 |
| Wow Keywords runs a month | 1 | 20 |

Pro is **$10 a month or $100 a year**. Signup asks for no card, and monthly allowances reset on the 1st of the month in UTC. Each tool call is one API request against that allowance, exactly as a keyed API call would be; protocol traffic such as listing tools and pings is free. Usage per connection is shown under **Account > Developer**, where a connection can also be disconnected. Access tokens expire after an hour and refresh tokens after 30 days without use.

The request allowance is the number to watch in an agent: a single "how did my keywords move this week" answer can call `get_dashboard`, `list_keywords` and `get_keyword_rank_history`, so a free workspace sustains roughly a few dozen such conversations a month, not hundreds.

## Setup

Claude, web, desktop and mobile: open **Customize > Connectors**, add a custom connector named ASOClimb with the URL **https://asoclimb.com/mcp**, choose **Sign in now** under authentication and **Register automatically** under OAuth client, then approve the workspace and the permission level.

Claude Code: add the server, then sign in from inside the session.

```
claude mcp add --transport http asoclimb https://asoclimb.com/mcp
/mcp
```

Grok: open **grok.com/connectors**, choose **New Connector > Custom**, enter the same URL and complete the sign-in on the approval page.

The vendor lists ChatGPT, Cursor and Codex support as coming soon and gives the reason for Cursor: its OAuth callback is not supported yet. Treat those three as unavailable today rather than undocumented.

## Observed versus modelled

The distinction matters for anyone quoting these numbers upward. Keyword ranks and listing facts are dated storefront observations, taken from what the stores publish. Traffic, difficulty, KEI, visibility and opportunity are models, and the vendor labels them as such in every response; the niche-analysis response in the vendor's own documentation carries `score_version: asoclimb-wow-keywords-v1` with the note that popularity is a modelled index rather than store-reported search volume.

## Frequently asked questions

### Does ASOClimb need an API key?

Not necessarily. OAuth is the default path and the assistant never sees a key. A workspace API key from Account > Developer is the alternative for clients that send fixed headers, and a key can be read-only.

### Can the server be used without an ASOClimb account?

No. The tool list answers anonymously, but every tool call requires a workspace, and a workspace means a signed-in account. This entry therefore records the surface and the vendor's published behaviour, and names the absent tool call as the gap rather than quoting results it could not produce.

### Which stores are covered?

Apple App Store and Google Play. The chart tools are per store, country and category, and the vendor's own capability tool, `get_capabilities`, exists to report which stores and data sources a deployment actually serves, so ask it before assuming a store is covered.

### What does it cost to connect?

The connection is included in the plan. Free carries 500 API and MCP requests a month with one app and 25 tracked keywords, and Pro at $10 a month raises that to 50,000 requests, 50 apps and 1,500 tracked keywords.

## See also

- [SEO keyword and content tooling in the external catalog](/hermes/mcp/servers/external/) for the wider keyword and rank shelf
- [CorpusIQ connectors](/connectors/) for the read-only sources CorpusIQ connects to business accounts
- [ASOClimb documentation](https://asoclimb.com/docs/mcp) for the per-client setup pages this entry summarises
