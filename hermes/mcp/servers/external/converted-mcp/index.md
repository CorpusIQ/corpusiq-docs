---
title: "Converted MCP - Ad Attribution and Approved Ad Changes"
description: "Leadpages' Converted MCP joins ad accounts, GA4, first-party tracking and CRM so an agent can reconcile real conversions and apply approved ad changes."
category: "Marketing / Ad Operations"
stars: "n/a (commercial hosted server, OAuth 2.1, no public repository)"
added: 2026-12-31
source: "mcp.so feed card /servers/converted stamped 12/31/2026 08:13 PM UTC, read 2027-01-01 04:01Z; mcp.so /servers/converted 200 at 87,084 bytes; POST https://mcp.converted.com/mcp initialize 401 with WWW-Authenticate resource_metadata; protected-resource document and authorization-server document 200; converted.com/docs/mcp 200 at 442,484 bytes (172-tool catalog); converted.com/llms.txt, /pricing and /security read the same hour; official registry com.converted/mcp 1.0.0 read the same hour"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, marketing, advertising, attribution, ga4, crm, adspend, oauth, remote, leadpages]
last_updated: "2026-12-31"
---

# Converted MCP

**Every ad dashboard counts clicks. This server is built around the question after the click: which campaigns bring in paying customers. It joins ad accounts, Google Analytics 4, first-party site tracking and CRM in one OAuth server, reports the gap between what the ad platform counted and what the site recorded, and changes budgets or campaigns only after a preview and a single-use confirm token.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://mcp.converted.com/mcp
Auth:          OAuth 2.1 with PKCE (S256) and dynamic client registration; no API keys
Scopes:        funnels:read, agents:chat, agents:approve, campaigns:write
               (the first three are granted by default; campaigns:write must be requested)
serverInfo:    not read (initialize answers 401 without a token)
Tools:         172 across all configurations - 73 read, 33 preview, 66 write (vendor catalog)
Registry:      com.converted/mcp 1.0.0 (isLatest at read; published 2026-12-31T06:23:45Z)
Vendor:        Converted by Leadpages (converted.com, formerly converted.io)
Docs:          converted.com/docs/mcp and converted.com/llms.txt
```

## The handshake, measured

`POST https://mcp.converted.com/mcp` with a JSON-RPC `initialize` and no credential answered **HTTP 401** with the body `{"error":"Unauthorized"}` and the header `WWW-Authenticate: Bearer resource_metadata="https://mcp.converted.com/.well-known/oauth-protected-resource/mcp"`.

The protected-resource document answered **200** at **221 bytes** on both the `/mcp`-suffixed route and the bare route: `resource` `https://mcp.converted.com/mcp`, `authorization_servers` `["https://mcp.converted.com"]`, `bearer_methods_supported` `["header"]`, `scopes_supported` `["funnels:read","agents:chat","agents:approve","campaigns:write"]`.

The authorization-server document at `https://mcp.converted.com/.well-known/oauth-authorization-server` answered **200** at **618 bytes**: issuer `https://mcp.converted.com`, `authorization_endpoint` `https://converted.com/api/mcp/oauth/authorize`, `token_endpoint` `https://mcp.converted.com/api/mcp/oauth/token`, `registration_endpoint` `https://mcp.converted.com/api/mcp/oauth/register`, `response_types_supported` `["code"]`, grants `authorization_code` and `refresh_token`, `code_challenge_methods_supported` `["S256"]`, `token_endpoint_auth_methods_supported` `["client_secret_post","client_secret_basic"]`, and the same four scopes.

The docs state the flow is OAuth 2.1 with PKCE and dynamic client registration, that there are no API keys, that first-party clients are approved automatically once you sign in with no separate consent screen, and that dynamic registration is rate-limited per IP. Clients: Claude.ai (Customize, Connectors, Add, Custom, Web), ChatGPT (Plugins, +, Add custom MCP server, choose OAuth), Claude Code (`claude mcp add converted --transport http https://mcp.converted.com/mcp`) and Claude Desktop (`"url": "https://mcp.converted.com/mcp"`).

## 172 tools across all configurations

The vendor publishes the full catalog at `converted.com/docs/mcp` and repeats it in `/llms.txt`. It is the union over every configuration, not one connection's list: the docs say the client, workspace, role, plan, enabled features and granted scopes decide what `tools/list` returns, and each `nextCursor` must be passed back as `cursor` until the pages end.

| Category | Tools | Read | Preview | Write |
|---|---|---|---|---|
| Workspace and plans | 5 | 4 | 0 | 1 |
| Reporting and attribution | 17 | 17 | 0 | 0 |
| Site tracking and CRM | 10 | 6 | 1 | 3 |
| Experiments and A/B tests | 20 | 6 | 1 | 13 |
| Pages and domains | 11 | 5 | 0 | 6 |
| Agents and approvals | 8 | 3 | 0 | 5 |
| Account reviews and scheduled checks | 11 | 6 | 1 | 4 |
| Budgets, bids and keywords | 17 | 5 | 6 | 6 |
| Audiences and targeting | 17 | 5 | 6 | 6 |
| Ads and creative assets | 21 | 5 | 7 | 9 |
| Network setup and controls | 15 | 7 | 4 | 4 |
| Campaigns and ad groups | 20 | 4 | 7 | 9 |

Read and Preview tools carry `readOnlyHint=true`; the docs call out that **66** tools can write data and that a scope alone does not say whether a tool writes.

**Reporting and attribution, the read core (17 tools).** `get_funnel_results` returns performance over a date window for every campaign in the workspace: spend, ad clicks and impressions, visitors, conversions broken out by which source counted them, purchases, a per-day series and week-over-week deltas, with the window actually measured returned already trimmed to the plan's analytics retention. `get_campaign_report` drills into one campaign: per-path rows at the grain the channel implies (search terms for Google Search, keywords for other Google, audiences for Meta), period-over-period tiles for spend, conversions, CPA and ROAS, the daily trend, stage-by-stage drop-off, and the panel that explains why the ad platform's conversion count and the first-party count differ instead of picking one. Around those sit `get_campaign_breakdowns`, `show_campaign_breakdown`, `show_campaign_scorecard`, `show_channel_trend`, `show_conversion_funnel`, `show_conversion_steps`, `show_customer_journeys`, `show_search_terms`, `query_performance`, `query_performance_detail`, `query_youtube_performance`, `show_campaign_ads`, `get_analytics_overview` and the page analytics pair `get_page_analytics` / `list_page_analytics`.

**Site tracking and CRM (10 tools).** `list_conversion_actions`, `list_crm_stages`, `list_site_visitors`, `get_site_heatmap`, `show_site_heatmap`, `get_site_settings`, plus the pair `preview_conversion_action_change` / `apply_conversion_action_change` and the writes `set_crm_stage` and `set_site_setting`.

**Network setup and controls (15 tools).** Read: `list_google_shopping_products`, `list_meta_setup`, `list_linkedin_setup`, `list_linkedin_forecast`, `list_amazon_setup`, `list_amazon_suggestions`, `list_chatgpt_setup`. Preview and apply pairs for Meta, LinkedIn, Amazon and ChatGPT Ads (`preview_meta_change` / `apply_meta_change`, and the same for `linkedin`, `amazon`, `chatgpt`).

**Budgets, bids and keywords (17 tools).** Every change is a preview/apply pair: `preview_budget_rebalance` / `apply_budget_rebalance`, `preview_campaign_bidding` / `apply_campaign_bidding`, `preview_google_bid_adjustment` / `apply_google_bid_adjustment`, `preview_keyword_change` / `apply_keyword_change`, `preview_negative_list_change` / `apply_negative_list_change`, `preview_portfolio_change` / `apply_portfolio_change`, with reads `get_campaign_keywords`, `list_bid_portfolios`, `list_google_bid_adjustments`, `list_negative_keyword_lists` and `research_keywords`.

**Audiences and targeting (17 tools).** Six preview/apply pairs (`preview_audience` / `apply_audience`, `preview_campaign_targeting`, `preview_customer_list_change`, `preview_google_audience_change`, `preview_google_exclusion_change`, `preview_linkedin_targeting`), reads `get_linkedin_demographics`, `list_google_audiences`, `list_google_customer_lists`, `list_google_exclusions` and `resolve_geo_targets`.

**Ads and creative assets (21 tools).** Seven preview/apply pairs for ad changes, ad generation, object rename/removal, ad set changes, asset changes, asset group changes and YouTube video uploads; writes `collect_generated_ads` and `upload_library_asset`; reads `list_asset_groups`, `list_campaign_ads`, `list_google_assets`, `list_library_assets`, `list_youtube_video_uploads`.

**Campaigns and ad groups (20 tools).** Reads `get_funnel`, `list_funnels`, `list_ad_groups`, `list_campaign_tags`; preview/apply pairs for campaign settings, delivery (schedule and devices), account changes, ad group changes, copy, new campaigns (`preview_campaign_create` / `apply_campaign_create`, described as "Make New Campaign From Words") and structural edits; writes `set_campaign_tags` and `publish_funnel_changes`.

**Experiments and A/B tests (20 tools).** Reads `list_experiments`, `get_experiment`, `list_site_tests`, `show_site_test`, `list_google_experiments`, `estimate_experiment`; writes to create, configure, launch, pause, complete and publish experiments and site tests, and `preview_campaign_experiment` / `apply_campaign_experiment`.

**Agents and approvals (8 tools).** Reads `list_agent_proposals`, `list_pending_changes`, `list_funnel_agents`; writes `decide_agent_proposal`, `decide_pending_change`, `record_decision`, `talk_to_funnel_agent`, `trigger_agent_scan`.

**Account reviews and scheduled checks (11 tools).** `analyze_account`, `list_google_recommendations`, `preview_recommendation_change` / `apply_recommendation_change`, `schedule_check`, `cancel_scheduled_check`, `list_scheduled_checks`, `get_scheduled_check`, `record_account_answer`, `list_account_changes`, `get_campaign_change_log`.

**Workspace and plans (5 tools).** `describe_workspace`, `describe_ad_capabilities`, `get_plan`, `list_organizations` (marked scope exempt: every workspace the account can access) and `start_plan_purchase`.

**Pages and domains (11 tools).** Listed in the catalog (`list_pages`, `get_page`, `create_page_draft`, `edit_page_draft`, `publish_page_draft`, `connect_domain`, `add_page_to_domain`, `list_domains`, `analyze_url` and others) but, per `/llms.txt`, Converted's OAuth does not offer `pages:read` or `pages:write`, so these tools cannot be granted through this server.

## Reaching a live ad account: preview, confirm, publish

The docs are explicit that nothing reaches an ad account without a confirm step, and the guard is visible in the tool design:

- **Paired preview and apply tools.** For every budget, bid, keyword, audience, ad, campaign or network change there is a `preview_*` tool and an `apply_*` tool. The vendor instructs the assistant to review the preview and obtain explicit user approval for those exact changes before calling apply.
- **`publish_funnel_changes` is a two-call handshake.** Call it with no `confirmToken` and it returns the itemized list of exactly what would go out plus a `confirmToken`; nothing is sent. Show that list to whoever approves, then call again with the same `funnelId` and the token. The token is single-use, tied to the exact plan shown, expires after **10 minutes**, and if anything changed between the two calls it is refused and a fresh list with a new token comes back.
- **Built-in protections.** Campaigns always launch paused, with the daily budget clamped between **$1 and $500**. Some queued items cannot be sent through the channel at all (the docs name certain Meta budget changes and launching a live retargeting audience): they come back listed as queued with the reason and stay in the app's publish dialog.
- **Three conditions for campaign editing.** The connection must hold `campaigns:write`, the user's workspace role must be able to make changes (a viewer can read everything and talk to the agents but cannot approve, edit or publish), and the vendor's gradual rollout flag must be on for the workspace. Each condition has its own refusal sentence the assistant relays, followed by an `/edit/funnel/<id>` link.
- **`decide_agent_proposal`** approves a single proposal the nine-agent team already raised (a budget change, an audience sync, a split test); the docs warn that approving can mutate a live ad account. **`record_decision`** only writes a pending note: it steers nothing until a person confirms it in the Command Center. Workspace governance can override an approval: an admin-locked campaign or change cannot be executed even after approval, and an approval can be refused if a team decision recorded after the proposal changed the picture.

## The nine agents

`list_funnel_agents` returns nine named agents, the workspace default autonomy setting and how autonomous each agent is right now. `talk_to_funnel_agent` accepts an `agent` key to talk one to one, or omits it to let the most relevant answer; it spends workspace AI credits per turn.

| Key | Name | Title | Focus |
|---|---|---|---|
| `optimization` | Otto | Strategy Agent | Campaign strategy and experiments |
| `pages` | Piper | Page Agent | Builds pages and variants |
| `campaigns` | Cash | Ads Agent | Budgets, campaigns and destinations |
| `audience` | Iris | Audience Agent | Identity, ICPs and retargeting |
| `launch` | Ray | Launch Agent | Publishes what you approve |
| `creative` | Milo | Creative Agent | Generates ad creative |
| `copy` | Penn | Copy Agent | Headlines, CTAs and email flows |
| `analytics` | Vera | Analytics Agent | Reads the numbers, flags the story |
| `funnel` | Cam | Funnel Agent | Keeps the funnel wired and healthy |

## Plans, connectors, roles and rate limits

The pricing page lists four plans, with a lower price for customers of any paid Leadpages plan and Insights included at no charge on Leadpages Optimize and Scale. Free needs no credit card; there is no per-connector fee and no percentage of ad spend.

| Plan | Price | With a paid Leadpages plan | Ad accounts | Key allowances |
|---|---|---|---|---|
| Free | $0 | $0 | 1 | 30 days of platform data, 25 questions a day |
| Insights | $49/mo | $29/mo | 2 | All connectors, first-party sales and sign-up tracking, customer journeys and heatmaps, account change history, 50,000 tracked visits a month, 500 identified visitors a month |
| Actions | $149/mo | $99/mo | Unlimited | Ad and budget changes from chat (preview, log, check after two weeks, undo), 3 simultaneous site tests, 3 client workspaces, ad spend covered up to $25,000 a month, 250,000 visits |
| Studio | $349/mo | $249/mo | Unlimited | Landing page creation and hosting, page split tests, 10 simultaneous site tests, 8 client workspaces, ad spend covered up to $100,000 a month, 1,000,000 visits |

Connectors listed on the plan table: Google Ads, Meta, Microsoft Ads, LinkedIn, Amazon Ads, ChatGPT Ads, Google Analytics 4, HubSpot. History you can ask about is 30 days on Free and full history on every paid plan. Every change is logged with its reason and the vendor reports back two weeks later on whether it helped.

**Rate limits, per connection:** 60 calls a minute overall; `talk_to_funnel_agent` 10 a minute; `decide_agent_proposal` and `record_decision` 6 a minute; `publish_funnel_changes` 3 a minute. Confirm tokens for `decide_agent_proposal` and `publish_funnel_changes` expire after 10 minutes and can only be used once.

**Availability by client.** ChatGPT excludes `talk_to_funnel_agent`, `decide_agent_proposal` and `start_plan_purchase`. Neither Claude nor ChatGPT offers ad generation through this server. Tools marked `pages:read` or `pages:write` need scopes outside Converted OAuth.

## The shelf reading

The ads-management shelf of this catalog is carried by [Ryze Google Ads MCP](/hermes/mcp/servers/external/ryze-google-ads-mcp), [Ryze Meta Ads MCP](/hermes/mcp/servers/external/ryze-meta-ads-mcp), [Loopthink Google Ads MCP](/hermes/mcp/servers/external/loopthink-google-ads-mcp), [Agency AI MCP](/hermes/mcp/servers/external/agency-ai-mcp) and [Mercopilot MCP](/hermes/mcp/servers/external/mercopilot-mcp); the analytics side by [SaveYourClicks MCP](/hermes/mcp/servers/external/saveyourclicks-google-mcp) (Google Ads, GA4 and Search Console) and datavessel; attribution by [AdTo MCP](/hermes/mcp/servers/external/adto-mcp) (mobile install attribution); creative scoring by [AdTest.AI MCP](/hermes/mcp/servers/external/adtest-mcp) and [AdMapix MCP](/hermes/mcp/servers/external/admapix-mcp), creative production by [Abyssale MCP](/hermes/mcp/servers/external/abyssale-mcp).

Converted is the first server in the tree that joins ad-account spend, GA4, first-party site tracking and CRM in one OAuth server, reports why the network's conversion count and the first-party count disagree instead of picking one, and pairs every change tool with a preview plus a single-use confirm token before touching a live ad account. It is a sibling of two already catalogued Leadpages surfaces, [Leadpages MCP](/hermes/mcp/servers/external/leadpages-mcp) (pages, sites, blogs and ads at `mcp.leadpages.com`) and HTML Pub (`mcp.htmlpub.com`): a different host, a different product and a different scope set.

## Limitations

- **The tool list is the vendor's catalog, not a session read.** `initialize` and `tools/list` answer 401 without a token, so the 172 tools and their counts come from `converted.com/docs/mcp` and `/llms.txt`. What one connection actually sees needs `tools/list` after sign-in, paged by `nextCursor`.
- **The pages tools are not reachable through this OAuth.** `/llms.txt` states Converted OAuth does not offer `pages:read` or `pages:write`; the 11 Pages and domains tools stay listed but cannot be granted.
- **`campaigns:write` is opt-in.** The default grant is the first three scopes; the docs say a client has to ask for `campaigns:write` by name and that whether an MCP client exposes a way to request it depends on the client.
- **Client availability differs.** ChatGPT excludes the agent-chat, proposal-approval and plan-purchase tools; ad generation is excluded on Claude and ChatGPT.
- **Spend ceilings on actions.** Actions covers changes for accounts spending up to $25,000 a month and Studio up to $100,000 a month; above that the vendor says to talk to them.
- **Some staged items cannot publish through the channel.** Certain Meta budget changes and launching a live retargeting audience stay in the app's own publish dialog.
- **Commercial hosted server, no repository and no API key.** The registry record lists no repository; OAuth is the only credential path.
- **One broad write scope.** `campaigns:write` covers budget, bid, keyword, audience, ad and campaign changes at once; the preview/confirm design and the workspace role check are the guard, not a narrower per-area scope.

## FAQ

### Is the Converted MCP server free to connect?

Yes. The Free plan is $0, one ad connector, the last 30 days of platform data and up to 25 questions a day, with no credit card. Paid tiers are Insights $49, Actions $149 and Studio $349 a month ($29, $99 and $249 for customers of a paid Leadpages plan; Leadpages Optimize and Scale include Insights at no charge).

### What ad platforms and data sources does Converted connect?

The plan table names Google Ads, Meta, Microsoft Ads, LinkedIn, Amazon Ads, ChatGPT Ads, Google Analytics 4 and HubSpot. The tool catalog also carries YouTube Ads reporting and YouTube video uploads, and first-party site events recorded by the Converted tag on your site. Read and write coverage varies by network, account permissions and plan.

### Can the server change a live ad account without approval?

The vendor states nothing reaches an ad account without a confirm step. Every change tool has a `preview_` counterpart, `publish_funnel_changes` returns an itemized plan and a single-use `confirmToken` first (10-minute expiry, refused if anything changed since the preview), campaigns launch paused and the daily budget is clamped to $1 to $500.

### How do I connect my AI client to Converted?

Add the remote endpoint `https://mcp.converted.com/mcp` and authorize over OAuth. In Claude Code: `claude mcp add converted --transport http https://mcp.converted.com/mcp`. The server advertises PKCE S256 and dynamic client registration at `https://mcp.converted.com/api/mcp/oauth/register`. There are no API keys.

### Which scopes does OAuth grant, and what does each one do?

`funnels:read` (reports and proposals, account answers, scheduled checks, scans), `agents:chat` (talk to the agent team, record a decision) and `agents:approve` (approve or dismiss a pending proposal) are granted by default. `campaigns:write` (preview and apply campaign edits, manage tracking, publish staged changes) is left out of the default and must be requested by name.

### Why does the ad platform's conversion count differ from the first-party count?

`get_campaign_report` includes a panel that explains the gap instead of silently picking a source: networks can count different events, use different attribution windows, or credit the same purchase. `get_funnel_results` breaks conversions out by which source counted them, and the vendor's `/llms.txt` tells assistants to label network-reported conversions separately from first-party outcomes.

### What are the rate limits?

Per connection: 60 calls a minute overall, `talk_to_funnel_agent` 10 a minute, `decide_agent_proposal` and `record_decision` 6 a minute, `publish_funnel_changes` 3 a minute. Confirm tokens expire after 10 minutes and are single-use.

## Related guides

- [Leadpages MCP - Pages, Sites, Blogs and Ads by OAuth](/hermes/mcp/servers/external/leadpages-mcp)
- [SaveYourClicks MCP - Google Ads, GA4 and Search Console, Free and Gated](/hermes/mcp/servers/external/saveyourclicks-google-mcp)
- [Ryze Google Ads MCP - Hosted Ads Reporting for Agents](/hermes/mcp/servers/external/ryze-google-ads-mcp)
- [Ryze Meta Ads MCP - Hosted Facebook Ads for Agents](/hermes/mcp/servers/external/ryze-meta-ads-mcp)
- [Loopthink Google Ads MCP - One Ads Gate for a Whole Team](/hermes/mcp/servers/external/loopthink-google-ads-mcp)
- [AdTo MCP - Deep Links and Install Attribution for Apps](/hermes/mcp/servers/external/adto-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
