---
title: "OpenSEO MCP - 76 SEO Tools Behind One OAuth Grant"
description: "The open-source Ahrefs and Semrush alternative as an MCP server: 76 tools for keywords, ranks, backlinks, audits and Search Console, billed per lookup."
category: "Marketing"
stars: "MIT licence, self-hostable, no public star count read this pass (repository github.com/duckduckdeploy/openseo); the directory card was stamped 2026-12-01T09:43Z"
added: 2026-12-01
source: "mcp.so feed card /servers/openseo (2026-12-01T09:43Z); a keyless initialize on https://api.openseo.gg/mcp returning 401 with a protected-resource pointer, both well-known documents read the same day, a dynamic client registration returning 201, and the 76-tool table, prices and plan model read from the vendor's own docs at openseo.gg/docs/mcp-tools and openseo.gg/pricing"
relevance: "★★★"
tags: [seo, keyword-research, rank-tracking, backlinks, site-audit, search-console, ai-visibility, open-source, self-hosted, remote-mcp, oauth]
last_updated: "2026-12-01"
---

# OpenSEO MCP

**An SEO suite that publishes its whole surface. The hosted app is free, the code is MIT and runs from one Docker command on your own machine, and the MCP server at `https://api.openseo.gg/mcp` exposes every feature as a tool: 76 of them, 41 that cost nothing and 35 that spend your own search-data credit at a published price. No feature is gated and no seat is counted; the only bill is the data, per lookup.**

```
Server type:   remote Streamable HTTP
Endpoint:      https://api.openseo.gg/mcp
Auth:          OAuth 2.1 (dynamic registration, code only, S256) or an oseo_ API key
Scopes:        one, openseo
Tools:         76 documented (41 free, 35 paid at published prices)
Data source:   your own YepAPI key, billed per lookup
Plans:         hosted $0 unlimited; self-hosted $0 MIT, forever
Vendor:        OpenSEO, openseo.gg, repository github.com/duckduckdeploy/openseo
```

## What answered without an account

A keyless `initialize` on **https://api.openseo.gg/mcp** returned **401** with a `WWW-Authenticate` header naming the realm **OpenSEO**, the pointer `resource_metadata="https://api.openseo.gg/.well-known/oauth-protected-resource"` and the scope **openseo**. The body is a JSON-RPC error rather than an HTML page, and it names both ways in:

```json
{"jsonrpc":"2.0","error":{"code":-32001,"message":"Sign in with OAuth, or send an OpenSEO API key: Authorization: Bearer *** (create one in Settings)."},"id":null}
```

That is an execution-gated server with a complete discovery chain, so the entry below records the surface and the vendor's published behaviour rather than a driven result. The tool list is not a claim made by a card: it is a table the vendor publishes, one row per tool, with the price of each.

## The OAuth chain is complete enough to register against

Both documents were read on the same day and they agree with each other.

The protected-resource document at **https://api.openseo.gg/.well-known/oauth-protected-resource** returned **200**: resource `https://api.openseo.gg/mcp`, authorization server `https://api.openseo.gg`, `scopes_supported: ["openseo"]`, `bearer_methods_supported: ["header"]`, and a documentation pointer to **https://openseo.gg/docs/mcp**.

The authorization-server document at **https://api.openseo.gg/.well-known/oauth-authorization-server** returned **200**: issuer `https://api.openseo.gg`, authorization endpoint on the app host at **app.openseo.gg/api/oauth/authorize**, token endpoint **/oauth/token**, registration **/oauth/register**, revocation **/oauth/revoke**, `response_types_supported: ["code"]`, `grant_types_supported: ["authorization_code","refresh_token"]`, `code_challenge_methods_supported: ["S256"]`, `token_endpoint_auth_methods_supported: ["none"]`.

Dynamic registration is open. A `POST` to **/oauth/register** with a client name, one redirect URI and `token_endpoint_auth_method: none` returned **201** with a `client_id` prefixed `oseo_client_`, `client_id_issued_at`, the redirect echoed back, and the single scope **openseo**. That is the whole setup for a client that speaks RFC 7591: no client secret, no manual registration, PKCE only.

The scope is one word for the whole product, which is a deliberate design choice and an operational one worth stating plainly: **a connection cannot be narrowed to read-only through scopes**. The vendor separates reading from spending at call level instead, with `dry_run` and `max_cost_usd` on every paid lookup.

## Seventy-six tools in nine groups

The vendor's reference page states the count in its first sentence and then prints one table row per tool. Reading the table directly gives **76 rows, 41 marked free and 35 carrying a price**, and the groups reconcile to the stated total:

| Group | Tools | Cost |
|---|---|---|
| Account and projects | 9 | free |
| Saved keywords | 2 | free |
| Paid lookups | 31 | published, per lookup |
| Rank tracking | 6 | `run_rank_check` $0.02 to $0.10 per keyword and device, rest free |
| AI visibility | 6 | `run_ai_visibility` and prompt runs billed in model tokens, min $0.01 each, rest free |
| Site audit | 6 | `start_site_audit` free, $0.02 per rendered page, $0.03 per unblocked page |
| Local rank tracker | 2 | `run_geo_grid` $0.07 per grid point |
| Search Console | 5 | free, reads the project's own Google data |
| Indexing and IndexNow | 9 | free |

Two numbers on that page do not agree with the table, and both are recorded rather than smoothed. The browser title reads **"All 67 Tools Explained"** while the body and the first sentence say **76**, and the paragraph introducing the lookups says **30 lookups** while the table carries **31**. The 76 total only reconciles with 31, so the table is the surface that binds.

The lookup shelf is the one an operator will scan first, because each row states what it costs: `keyword_ideas` at **$0.03 plus $0.03 per 100** (150 keywords: $0.08), `keyword_metrics` up to 700 keywords for the same rate and $0.15 for a city, `serp` at **$0.01 per 10 results**, `serp_features` at **$0.01 per keyword** including the sites each AI Overview cites, `domain_overview` at **$0.14** ($0.08 for totals only), five `backlinks_*` tools at **$0.05** each plus **$0.01 per 100** rows, `link_intersect`, `onpage_check` at **$0.03**, `lighthouse` at **$0.05**, and a full `seo_audit` of a domain in one call for **$0.49 to $0.65**.

Three of those are worth naming for what they answer rather than what they cost. `serp_features` returns, for up to 100 keywords, the first-page features, **the sites each AI Overview cites**, and which features your own domain owns, which is an AI-visibility read without paying for a prompt run. `get_search_opportunities` scores pages sitting at **positions 4 to 20** for where a push is most worth it. `get_audit_fix_brief` writes a Markdown brief ordered worst first, with URL patterns and samples, which is the shape an agent needs to act on a crawl.

The Search Console group deserves its own caution: those five tools read the project's own Google data, the operator connects Google **in the dashboard**, and an agent cannot do it. They spend nothing from the data balance.

## What spend control looks like in practice

Every paid lookup accepts three arguments, and they are the reason this server is usable by an agent without a running tally in a conversation:

- `dry_run` returns the price and spends nothing.
- `max_cost_usd` refuses the call if its price could be higher than the cap you set.
- `refresh` skips the cache and pays for fresh data, which means an unchanged query or a cached one costs nothing.

On the background runs the cap is stricter than a refusal to start: `run_ai_visibility` **stops early instead of crossing the ceiling by more than one answer**, and the vendor states it that way in the table.

## What it costs to run

The hosted app at **openseo.gg is $0 with every feature unlimited today**, and the vendor prints an honest note beside it: OpenSEO is an early independent project, everything is unlimited now, and hosted usage limits may arrive later depending on funding, announced in advance, with nothing already saved lost.

The self-hosted path is **$0, forever, MIT**, no licence keys and no seat counts, one Docker command on a PC, a home server or a $10 cloud server, and the same code that runs the hosted app. Your keywords, rankings and audits stay in your own database. The crawler, the site audits and your Search Console data cost nothing on either path.

Search data is the only bill. It comes from **YepAPI**, on your own key, and a new account gets **$5 in free credit for a limited time**, which the vendor translates into about **250 rank checks of the top 20 at $0.02 each, or about 60 keyword research runs of 150 results at about $0.08, or about 80 backlink lookups of 100 rows at $0.06** - each figure an alternative, not a bundle.

The consequence for an agent is worth stating plainly: a single "how is this site doing" answer can chain `domain_overview` at $0.14, `seo_audit` at $0.49 to $0.65 and a `serp_features` call at $0.01 per keyword, so the operator's monthly data budget is the governor on how much autonomy the connection gets. `get_balance` and `get_usage` are free and exist for exactly that reason.

## Setup

ChatGPT and Claude connect through a custom connector with OAuth, and the vendor's instruction is to leave the client ID and secret empty because the connector registers itself:

- ChatGPT: Settings, Apps and Connectors, Advanced settings, turn on Developer mode, then Create. Server URL **https://api.openseo.gg/mcp**, authentication OAuth.
- Claude: Settings, Connectors, Add custom connector, same URL.

Other agents use an API key from **Settings > API keys** in the app. It starts with `oseo_` and is shown once. The vendor's own setup prompt keeps it in an environment variable rather than in the chat.

```
export OPENSEO_API_KEY="oseo_..."
claude mcp add --transport http openseo https://api.openseo.gg/mcp
```

Self-hosting runs the same code, and the MCP server then runs at your own `{API_URL}/mcp`, which is why the vendor's docs write the endpoint as `{API_URL}/mcp` rather than a fixed host.

## Two products share this name, and one catalog line was broken

Two facts belong in the record because they will mislead the next reader otherwise.

First, **the name is taken twice in the MCP ecosystem.** The official registry carries `com.everyapp/openseo` **0.1.27** at **https://app.openseo.so/mcp**, a hosted keyword and audit service on a different domain. The product in this entry is **openseo.gg**, published by `duckduckdeploy`, MIT, with the hosted endpoint on **api.openseo.gg**. A card that says only "OpenSEO" does not identify which one.

Second, **the line this catalog already carried for OpenSEO was `npx openseo-mcp`, and that package does not exist.** The npm registry answers **404** for `openseo-mcp` (verified 2026-12-01), so the install command on the catalog entry could not have worked. This entry replaces it with the vendor's documented endpoint.

## Frequently asked questions

### Does OpenSEO need an API key?

Only if the client cannot do OAuth. OAuth is the default and the assistant never sees a key; the key path exists for agents that send fixed headers.

### Can it be used without an OpenSEO account?

No. The tool list is documented publicly, but every call resolves against an account, a project and a YepAPI balance. This entry therefore quotes the vendor's published behaviour and names the unexecuted call as the gap.

### Is the hosted version going to start charging?

Unknown, and the vendor says so itself. The hosted app is free and unlimited today, with an explicit note that usage limits may be introduced later if the project needs them, announced in advance. The self-hosted version is the hedge: same code, MIT, free forever.

### Does it replace DataForSEO or Ahrefs for a team?

It sits in the same shelf and prices the same way, per lookup, but with the data balance on the operator's own YepAPI account and the code in the operator's own hands. For a team that wants the surface but not the vendor lock, self-hosting plus a YepAPI key is the procurement difference.

## See also

- [The external MCP server catalog](/hermes/mcp/servers/external/) for the wider SEO and analytics shelf
- [ASOClimb MCP](/hermes/mcp/servers/external/asoclimb-mcp/) for app-store keyword ranks, a different store and a different key model
- [CorpusIQ connectors](/connectors) for the read-only sources CorpusIQ connects to business accounts
- [OpenSEO MCP tools reference](https://openseo.gg/docs/mcp-tools) for the per-tool table this entry reconciles
