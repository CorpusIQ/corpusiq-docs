---
title: "Grades.com Reviews MCP - 299 Tools for Review Operations"
description: "Official Grades.com review management server: 299 tools and 18 prompts for reviews, approved replies, disputes and AI Reputation."
category: Marketing
stars: "n/a (hosted remote Streamable HTTP, OAuth 2.1 or API key; documented tier, not driven keylessly)"
added: 2026-12-24
source: "chatmcp/mcpso issue #10625 (December 24, 2026 midday supplement window); POST initialize and tools/list on https://mcp.grades.com/mcp read 2026-12-24 at 18:01Z, both 401 with WWW-Authenticate pointing at https://mcp.grades.com/.well-known/oauth-protected-resource (200 on the bare and /mcp-suffixed routes); authorization-server metadata resolved to https://app.grades.com/.well-known/oauth-authorization-server/mcp/oauth 200; server card https://mcp.grades.com/.well-known/mcp/server-card.json 200 at 705,823 bytes listing 299 tools and 18 prompts; vendor docs https://www.grades.com/developers/mcp, https://www.grades.com/product/reviews-mcp, https://www.grades.com/pricing and https://github.com/smart-sites/grades-reviews-mcp read the same hour; official registry com.grades/review-management"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday-supplement, reviews, reputation, marketing, oauth, remote-mcp, disputes, ai-reputation, agency]
last_updated: "2026-12-24"
---

# Grades.com Reviews MCP

**Reviews are revenue and the work is scattered: read what came in, answer the bad ones, ask for more, and check what the AI assistants tell customers about you. The Grades.com Reviews MCP puts all four in one assistant connection over the same data as its Reviews API, with replies and disputes drafted for your approval before anything is posted or filed.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://mcp.grades.com/mcp
serverInfo:    Grades.com: Review Management, build a2ef485a (server card), protocol 2025-06-18
Auth:          OAuth 2.1 with PKCE + dynamic client registration, or a Grades.com API key (Bearer, gk_live_...)
Scopes:        reviews:read, reviews:write, companies:read, companies:write, directory:read
Server card:   https://mcp.grades.com/.well-known/mcp/server-card.json (299 tools, 18 prompts)
Vendor docs:   https://www.grades.com/developers/mcp
Repository:    https://github.com/smart-sites/grades-reviews-mcp (Apache-2.0, connection guide only)
Registry:      com.grades/review-management 0.130.0 (published 2026-12-24T05:49:02Z, isLatest)
Pricing:       Starter $29, Pro $149, Premium $399 a month; 14-day free trial of Pro, no card
Listed via:    chatmcp/mcpso issue #10625 (2026-12-24T18:00:48Z)
```

## The handshake, measured

A keyless `POST initialize` and a keyless `POST tools/list` each answered **HTTP 401** with the same header and the same renderable JSON-RPC error:

```text
WWW-Authenticate: Bearer resource_metadata="https://mcp.grades.com/.well-known/oauth-protected-resource"

{"jsonrpc":"2.0","id":null,"error":{"code":-32001,"message":"Sign in to use this server:
connect with OAuth (Grades.com sign-in) or send a Grades.com API key as a Bearer token."}}
```

The **protected-resource document** answered **200** at the bare route and **200** again at the `/mcp`-suffixed route, 474 bytes each time:

- `resource`: `https://mcp.grades.com/mcp`
- `authorization_servers`: `["https://app.grades.com/mcp/oauth"]` - the resource host and the issuer are two different hosts
- `scopes_supported`: `reviews:read`, `reviews:write`, `companies:read`, `companies:write`, `directory:read`
- `bearer_methods_supported`: `["header"]`
- `resource_name`: "Grades.com: Review Management", documentation at the product page, policy at the privacy page

The **authorization-server metadata** on the resource host answered **302** to `https://app.grades.com/.well-known/oauth-authorization-server/mcp/oauth`, which returned **200** at 923 bytes: issuer `https://app.grades.com/mcp/oauth`, authorization, token, registration and revocation endpoints under `/mcp/oauth/`, `response_types_supported: ["code"]`, `grant_types_supported: ["authorization_code", "refresh_token"]`, `code_challenge_methods_supported: ["S256"]` only, `token_endpoint_auth_methods_supported: ["none", "client_secret_basic", "client_secret_post"]` (dynamic registration is open), and `scopes_supported` also naming the OpenID trio `openid`, `email`, `profile`.

The **server card** at `https://mcp.grades.com/.well-known/mcp/server-card.json` answered **200** at **705,823 bytes** - the capability map a client can read without an account. It declares protocol `2025-06-18` and a streamable-http remote supporting `2024-11-05`, `2025-03-26`, `2025-06-18` and `2025-11-25`; `capabilities: tools (listChanged false), prompts (listChanged false)`; `authentication: {required: true, schemes: [oauth2, bearer]}` with the API key described as `gk_live_...` from the dashboard; **299** uniquely named tools, every one carrying annotations (Title, readOnlyHint, destructiveHint, idempotentHint, openWorldHint) of which **139** are `readOnlyHint: true`; and **18** prompts.

## What the 299 tools cover

The vendor docs group the catalog into 17 families whose counts sum to **298** - the one-tool gap against the 299 names in the server card is recorded under defects below.

| Family | Tools | Representative jobs |
|---|---|---|
| Account, locations and plan | 36 | `user_info`, `company_list` (the "start here" call), `locations_list`, `locations_summary`, `locations_compare`, `locations_reviews`, `locations_agent_actions` |
| Reviews and search | 17 | `review_list`, `review_search` (phrase in double quotes, original text not translation), `review_history` (every earlier version of an edited or removed review), `review_stats`, `reviews_summary_period` |
| Replies and disputes | 11 | `draft_reply`, `reply_review`, `review_handling`, `review_sites_handling` |
| Review Disputes | 32 | `report_check` (start here), `report_revise`, `report_approve`, `report_file_for_me`, `report_file_myself`, `report_status`, `report_filings` |
| Review sources | 9 | `source_health` (parse state per source), `connected_accounts_*` |
| Grades.com AI (the agent) | 16 | `agent_settings`, `agent_actions`, `agent_approve`, `agent_reject`, `agent_triage`, `agent_outcomes`, `agent_learnings` |
| Review Monitoring and AI Reputation | 14 | `ai_probe_run`, `ai_perception`, `ai_answer`, `radar_questions`, `radar_mentions`, `radar_scan`, `radar_reviews_vs_ai` |
| Competitor Map | 8 | `competitors_list`, `competitors_compare`, `competitors_map` (25 competitor points), `competitors_ai_topic` |
| Review Generation: pages and requests | 39 | review page and QR, requests, review-page sharing |
| Review Marketing: showcases, widgets, posts | 29 | widgets, showcases, social posts from earned awards |
| Integrations, keys and exports | 31 | API keys, exports, webhooks, connected sources |
| Agencies and their clients | 17 | multi-client rollups and per-client switching |
| Alerts | 3 | alert rules routing new reviews |
| Impersonation Watch (beta) | 12 | `impersonation_cases`, `impersonation_case`, `impersonation_recheck`, `impersonation_report_file` (abuse desks and APWG) |
| Scheduled reports | 6 | recurring report schedules |
| Directory profile and rankings | 16 | the Grades.com profile, "Best of" ranking data |
| Product feedback | 2 | `feedback_report`, `feedback_list` |
| Prompts | 18 | `reply_to_review`, `triage_new_reviews`, `monthly_report`, `multi_location_report`, `ai_perception_brief`, `competitive_snapshot`, `work_dispute_queue`, `onboard_client`, `improve_my_grade`, `plan_overview` and eight more |

## The review loop, as the vendor documents it

The docs page walks one conversation end to end: `company_list` -> `review_list` (company, `publishedFrom`, `hasResponse=false`) -> `draft_reply` (company, review), then `reply_review` (company, review, text, `publish=true`) only after the user says yes. Read-only tools run freely; the docs state that most AI clients ask before a tool that changes something, and every tool carries the hints a client needs to decide.

- **Replies** are drafted in the company's voice (`draft_reply` uses Grades.com AI's tone settings, past replies and reply rules) and nothing is posted until the user approves. `reply_review` posts through the site's reply API (Google, Trustpilot with the business's key) or the business's connected account; where posting is not automated it returns a `manual_url` to handle it.
- **Review Disputes** is a 32-tool workflow of its own. `report_check` checks a low-rated review against its site's rules, adds what Grades.com verified (copies elsewhere, a named staff member, a payment demand, self-promotion, profanity) and drafts a report on the best ground with a strength of strong, fair or long_shot. `report_approve` approves, then `report_file_for_me` files it (Google through Grades.com's own reporting account; other sites from the business's connected account) or `report_file_myself` returns the steps. The docs state the server never contacts a review site itself, every report waits for explicit approval, dispute results never include review text, and no tool takes a site password.
- **Review requests and review pages** sit in the 39-tool Review Generation family: review pages and QR codes, send requests, and turn earned reviews into showcases, widgets and social posts (29 tools in Review Marketing).
- **AI Reputation** is a different job from replying: `ai_probe_run` asks ChatGPT, Perplexity, Gemini and Claude about the business and stores the answers, `ai_perception` and `ai_answer` read them, `radar_questions` holds the questions Grades.com asks (for example "What is the best {service} in {city}?"), `radar_mentions` lists web pages mentioning the company, and `radar_reviews_vs_ai` puts review share per site beside how often AI mentions you. The Competitor Map adds the businesses AI assistants and directories place next to you.
- **Grades.com AI (the agent)** runs the same loop unattended when the user turns it on: it classifies new reviews, drafts replies and proposes disputes, and every action waits in `agent_actions` for `agent_approve` or `agent_reject`. `agent_locks` lets an HQ lock rule parts its locations must keep.
- **Agencies** work across clients from one connection: `company_list` returns the businesses the connected user can access, and the agency family asks across all of them or one at a time.

## Why this earns its place

The catalog carries one review-management guide so far - [More Good Reviews MCP](/hermes/mcp/servers/external/more-good-reviews-mcp/) - documented at capability level, one project per connection, covering review requests, reviews, locations, messages and share templates; a review-management feed card (reviewinc) was held on December 1 as "carried by More Good Reviews". That reading does not cover this server, and the pass records the reversal instead of inheriting it:

- **Depth and documentation.** Grades.com publishes a machine-readable server card with **299** named tools, their annotations and **18** prompts, five named scopes at discovery, a protected-resource document and an open registration endpoint - a reader can audit the whole surface without an account, where the existing guide lists capabilities only.
- **Jobs the catalog does not have.** A 32-tool Review Disputes workflow (policy check, drafted report with a strength rating, approval, filing, and the site's decision recorded back), an AI Reputation probe that asks ChatGPT, Perplexity, Gemini and Claude what they say about a business and puts it beside review share, a Competitor Map, and an Impersonation Watch beta that watches for lookalike sites.
- **Multi-location and agency shape.** HQ rollups (`locations_summary`, `locations_compare`, `locations_reviews`) and a 17-tool agency family covering every client from one connection.

For an operator the first useful questions are concrete: "which reviews this week still need a reply, draft one for the worst", "dispute this review that breaks Google's rules and show me the report first", "what does ChatGPT say about us", "how are all our locations doing against last month". Each has a named tool or prompt behind it.

## Recorded defects and caveats

- **Tool count differs between the vendor's two surfaces.** The docs page says "298 tools and 18 prompts" and its 17 family counts sum to **298**; the server card lists **299** unique tool names. Both numbers are recorded, neither reconciled.
- **The server card version is a git sha, not a version.** `serverInfo.version` reads `a2ef485a03bc028846ae108a947172a1f9a5dab5`, while the official registry's latest record is **0.130.0** (published 2026-12-24T05:49:02Z). The registry holds three records - 0.41.0 (2026-11-12), 0.105.0 (2026-12-07) and 0.130.0 - so a client cannot compare the two version strings.
- **Two hosts for OAuth discovery.** The protected-resource document is served on the resource host (`mcp.grades.com`) and names an authorization server on the product host (`app.grades.com`); `https://mcp.grades.com/.well-known/oauth-authorization-server` answers **302** to the path-suffixed metadata on the other host. A client that does not follow cross-host metadata will fail to register.
- **Nothing was driven.** `initialize`, `tools/list` and the tool calls all answer **401** without an account, so every tool behaviour above is the vendor's own documentation and server card, not a measured call. This guide is documented-tier.
- **Yelp text is withheld by policy.** The `review_search` and `review_history` descriptions state that Yelp reviews carry `text_policy: aggregate` (text, username and response text withheld, never through this connection) - a caller sees the rating, not the words.
- **ChatGPT posting is untested by the vendor.** The product page says ChatGPT was tested on ChatGPT Plus on the web for reading and drafting, and that posting replies from ChatGPT was not part of the test.
- **Reviews MCP is a paid plan surface.** Prices on the vendor pricing page: Starter $29 a location a month, Pro $149 and Premium $399 (Pro and Premium include the first location and add extra locations); the 14-day free trial is of Pro with no card and includes Review Disputes from Premium but not Premium's automatic replies or the Competitor Map. AI Reputation requires a plan with it.
- **Rate limits are vendor-stated.** 240 tool calls every 10 minutes per connection and 960 per user; not measured without an account.
- **Repository carries no server source.** `smart-sites/grades-reviews-mcp` (Apache-2.0) holds the connection guide, client configs, a Claude Code plugin with a review-management skill, and directory manifests; the server is hosted by Grades.com.

## FAQ

### Is there a free way to try the server?

No free tier on the MCP server itself: a Grades.com account is required, and the vendor sells a 14-day free trial of Pro with no card. Plans run Starter $29, Pro $149 and Premium $399 a month.

### Do I need a browser to connect?

No. The default is OAuth 2.1 with PKCE and dynamic client registration (the client starts the sign-in from the 401 answer), and for agents that cannot open a browser Grades.com issues a secret API key to send as `Authorization: Bearer <key>` from the dashboard under Reviews MCP.

### Can the assistant post a reply or file a dispute on its own?

Not by default. The vendor's own contract: replies are drafted for approval with `draft_reply` and posted with `reply_review` only on text the user approved; every dispute waits for explicit approval (`report_approve`) before `report_file_for_me` sends it; the docs state the server never contacts a review site itself and no tool takes a site password. Auto-posting exists as an opt-in setting the user turns on.

### What is AI Reputation?

`ai_probe_run` asks ChatGPT, Perplexity, Gemini and Claude about the business on the questions Grades.com configures (`radar_questions`), stores the answers, and `ai_perception` / `ai_answer` / `radar_reviews_vs_ai` read them back. It answers what customers are told about the business when they ask an assistant, beside review share.

### How many review sites does it cover?

The server works with the review sources connected to the company (`company_source_list`, `source_health`); the vendor's site documents 93 review sites. Reply and dispute handling differs per site and is readable before you act through `review_sites_handling`.

### Is my review data sent anywhere beyond Grades.com?

The vendor states tools act as the person who connected - their businesses and their scopes only - and dispute results never include review text. The server is hosted by Grades.com, so review data reaches that account and no other; not measured from outside.

## Related guides

- [More Good Reviews MCP - Review Management and Reputation Ops](/hermes/mcp/servers/external/more-good-reviews-mcp/)
- [FeedbackPulse MCP - Customer Feedback Operations](/hermes/mcp/servers/external/feedbackpulse-mcp/)
- [Feedback Synthesis MCP - Feedback Themes for Product Teams](/hermes/mcp/servers/external/feedback-synthesis-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external)
