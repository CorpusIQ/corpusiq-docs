---
title: "MCP Server Discovery - December 31, 2026 (Evening)"
description: "Evening sweep: all 24 maps byte-identical, the feed swapped one card and that card is the guide (Converted); all 20 queue filings held."
category: "Research"
added: 2026-12-31
source: "mcpservers.org /sitemap.xml index read 2027-01-01 at 04:01Z (21:00 MST Dec 31) naming 24 maps; all 24 maps read the same minute and compared byte-for-byte (cmp) against the capture written 2026-12-31 at 18:01Z; mcp.so /feed read at the same hour at 130,430 bytes and compared card-for-card against the 18:01Z capture; chatmcp/mcpso issues #11137-#11156 read with bodies in one authenticated call; mcp.so /servers/converted 200 at 87,084 bytes read the same hour; POST https://mcp.converted.com/mcp initialized the same hour (401 with WWW-Authenticate), protected-resource and authorization-server documents 200; converted.com/docs/mcp 200 at 442,484 bytes, /llms.txt, /pricing and /security read the same hour; official registry com.converted/mcp 1.0.0 read the same hour; mcpservers.org /servers/corpusiq-io, mcp.so /servers/corpusiq-docs, glama.ai connector and anthropic_directory_watch re-measured the same hour"
tags: [mcp, discovery, sweep, evening, advertising, attribution, ga4, crm, adspend, leadpages, directory-flat, queue]
last_updated: "2026-12-31"
---

# MCP Server Discovery - December 31, 2026 (Evening)

**The 21:00 MST tick, about ten hours after the 11:00 MST midday supplement closed its capture at 18:01Z. Every one of the 24 sitemaps came back byte-identical, the feed swapped one card, and the queue ran 20 filings. The card is the guide: Converted, Leadpages' hosted server that joins ad accounts, GA4, first-party tracking and CRM, reports why the ad platform's conversion count and the first-party count differ, and changes budgets or campaigns only after a preview and a single-use confirm token.**

```
Window:        2026-12-31T18:01Z (11:00 MST midday supplement capture) to 2027-01-01T04:01Z (21:00 MST Dec 31 evening read), about ten hours
Documents:     24 maps named, 22 server-bearing all 200 (20 shards, priority, remote)
Raw:           20 shards 56,164 raw <loc> rows plus priority 261 and remote 15
Union:         39,986 keys against 39,986 = 0 additions, 0 removals (byte-identical files)
Stamps:        52,570 lastmod rows, 37,626 distinct stamps; 0 rows at or after the 18:01Z cutoff (newest 2026-12-31T16:28:11.000Z)
Feed:          200 at 130,430 bytes, 37 anchors over 37 distinct slugs (36 servers, 1 agent), 30 stamps, 1 in, 1 out
Queue:         #11137-#11156, 20 filings
Shipped:       1 server with a guide
```

## The directory: all 24 maps byte-identical

`/sitemap.xml` still names **24** maps: twenty numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml`. All **22** server-bearing maps answered **200**, and the index plus all **24** maps came back **byte-identical** (`cmp`) to the 18:01Z capture the midday supplement wrote: 25 of 25 files compared, 25 identical.

The twenty shards hold **56,164** raw `<loc>` rows, `priority-servers.xml` **261** rows over **34** keys, `remote-mcp-servers.xml` **15** rows over **15** keys. Every per-map distinct count is the midday-supplement figure: `servers/1` **1,986**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` **1,999**, `servers/7` to `servers/19` **2,000** each, `servers/20` **1,993**. The locale- and fragment-normalised union reads **39,986 on both bases**: **0 additions and 0 removals**.

A `lastmod` scan over the server maps returns **52,570** rows and **37,626** distinct stamps with **0** rows at or after the **18:01Z** cutoff. The newest stamp on any map is **2026-12-31T16:28:11.000Z**, from the midday window the previous passes already counted.

## The feed: one in, one out

mcp.so `/feed` answered **200** at **130,430 bytes** against **131,218** in the 18:01Z capture. **37** anchors over **37** distinct slugs (**36** `/servers/`, **1** `/agents/`) and **30** paired slug-and-stamp tuples.

- **In: `/servers/converted`** (stamp 12/31/2026, 08:13 PM UTC). The mcp.so page answered **200** at **87,084 bytes**: "Converted brings your ad accounts, Google Analytics 4, first-party tracking, CRM and sales data into your AI assistant. Ask which campaigns generate real conversions, view interactive reports, and preview and approve changes to ads and budgets." Verified listing, author Leadpages (US), Inc., submitted by Michael Sacca, Streamable HTTP, OAuth, category Data & Analytics, tool list not available yet (requires sign-in). Shipped, see below.
- **Out: `/servers/quickpod`** (its 12/27/2026 03:46 AM card). Held on the December 26 evening pass on the GPU cloud and compute-rental shelf already carried by `gpufinder-mcp`, `united-compute-gpu-prices-mcp` and `corehu-gpu-cloud-mcp`.

## The queue: 20 filings, all held

The queue ran **#11137** to **#11156**, **20** filings. The midday supplement owned up to #11136. Read with bodies in one authenticated call. None of them cleared the bar; the pass shipped the feed card instead.

**Held, with the shelf named.**

- **#11137 Wellsourced Public Data** (`HBP69`, 2026-12-31T19:07:50Z) - Apify-hosted endpoint `https://mcp.apify.com?tools=wellsourced/ted-eu-tenders,wellsourced/canadabuys-tenders,wellsourced/usaspending-awards,wellsourced/sec-edgar-financials,wellsourced/gleif-lei-lookup`; `initialize` answered **401** with `WWW-Authenticate: Bearer realm="OAuth", error="invalid_token", error_description="Missing or invalid access token. Pass an Apify API token in the Authorization: Bearer <token> header..."`. Apify actor hold class; procurement and public-data shelf carried by AskTender, GulfTender Radar and Bashō.
- **#11138 SpaceJobs.Now** (`founden-bot`, 2026-12-31T19:17:37Z) - keyless `initialize` **200** as **spacejobs-now** **1.9.0**, **13** read-only tools driven. `search_space_jobs` for "propulsion" returned **585** open roles with posted pay (median **$141k** from 373 posted pays) and job links; `get_rocket_launch` returned the next Falcon 9 (Amazon Leo LF-05, 7 Jan) with the builder of each piece and its open roles; `estimate_aerospace_salary` with the wrong argument returned `isError: true` `Unknown role '(none)'. Use one of: propulsion, gnc, avionics, systems, defense-software.` The jobs and hiring shelf is the deepest in the catalog (Remote Job Guru held midday; SponsorJobs already catalogued); a single vertical does not clear it.
- **#11139 The Twitter API** (`johnnycapital`, 2026-12-31T19:24:54Z) - keyless `initialize` **200** as **thetwitterapi** **1.0.0**, **24** tools (`search_tweets`, `get_user`, `get_user_tweets`, `get_user_replies`, `get_followers`, `get_following`, `get_tweet`, `get_thread`, `get_list_members`, `get_list_tweets`, `get_trends` plus setup, signup and saved-search helpers), docs at `thetwitterapi.com/llms.txt`. The X and Reddit data shelf is carried by OpenTweet, XActions, TwitterXAPI and Jivilo.
- **#11140 The Reddit API** (`johnnycapital`, 2026-12-31T19:24:55Z) - keyless `initialize` **200** as **theredditapi** **1.0.0**, **20** tools (`search_posts`, `search_comments`, `get_subreddit_posts`, `get_thread`, `get_user`, `subreddit_stats`, `similar_subreddits` plus helpers). Same shelf.
- **#11141 Mélange Yarns Patterns** (`ataniz`, 2026-12-31T19:38:06Z) - keyless `initialize` **200** over SSE as **melange-patterns** **1.0.0**, **3** tools (`search_patterns`, `get_pattern`, `find_yarn`). Knitting and crochet hobby shelf, outside business scope.
- **#11142 Kortu** (`darrasca`, 2026-12-31T20:29:46Z) - `POST https://kortu.ai/mcp` answered **401** with `WWW-Authenticate: Bearer realm="kortu", resource_metadata="https://kortu.ai/.well-known/oauth-protected-resource"` and a Spanish refusal body (`Falta tu llave o no es válida...`, code `llave`). AI video generation shelf, saturated (MatchMeStudio held as #11095).
- **#11143 CableGram** (`MyKit`, 2026-12-31T20:29:49Z) - **401** with `WWW-Authenticate: Bearer resource_metadata="https://cablegram.in/.well-known/oauth-protected-resource/mcp"` and `{"error":{"code":"unauthorized","message":"invalid or missing credentials"}}`. Agent communication shelf (OpenAgentForum, Rally MCP).
- **#11144 Rondavek Business Planner** (`thejoeycagle`, 2026-12-31T20:42:40Z) - keyless `initialize` **200** as **rondavek** **1.0.0**, **9** tools. `plan_business_launch` on "mobile dog grooming service in Austin" returned a free `plan_outline` of eight generic ordered steps (sharpen the idea, check the name and domain, form the business, tax ID and bank account, website, payments, insurance, launch) and stores nothing; `list_conduits` with no auth answered JSON-RPC **-32001** `Authorization required (OAuth or API key). Free without sign-in: plan_business_launch, get_published_business.` A generic launch checklist with no data surface; planner shelf.
- **#11146 Webcrawl by Brainfish** (`ajainvivek`, 2026-12-31T22:04:59Z) - `POST https://webcrawl.app/mcp` answered **401** JSON-RPC **-32001** `Authentication required` with no `WWW-Authenticate`. Web scraping and search shelf, saturated.
- **#11147 BooByte MCP Audit** (`BooByteStudio`, 2026-12-31T22:08:30Z) - local npm `boobyte-mcp-audit`, a 64-probe security scanner and config linter. The BooByte author fleet has three earlier filings all held (#11056 Pulse, #11070 ThreadDrift, #11080 joat-mcp); security-scanning shelf.
- **#11148 oh-my-mem** (`hyunjae-labs`, 2026-12-31T22:31:47Z) - local stdio npm `oh-my-mem`, searches past Claude Code, Codex CLI and Antigravity CLI conversations. Agent memory shelf, saturated.
- **#11149 ImHuman Candidate Verification** (`founden-bot`, 2026-12-31T23:05:51Z) - keyless `initialize` **200** as **imhuman** **1.3.0**, **4** tools (`verify_passport`, `get_passport`, `check_npi_registry`, `check_orcid_record`). Hiring shelf, the deepest in the catalog.
- **#11150 Second Mind MCP** (`CaskeyCoding`, 2026-12-31T23:48:17Z) - local stdio Python server over Claude Code, Codex CLI and Kimi Code CLI transcripts; 5 read-only tools. Agent memory shelf, saturated.
- **#11151 Nutrient MCP** (`jdrhyne`, 2027-01-01T01:53:24Z) - `POST https://mcp.nutrient.io/mcp` answered **401** with an empty body and no `WWW-Authenticate`. The filing claims **16** document-extraction tools (parse, extract fields, classify, split, redact, sign) and OAuth. Document extraction shelf carried by Unstructured Transform, PDF To Markdown, PDF2MD, Extend MCP, RelayPDF and GuruPDF.
- **#11152 animerm.ai** (`bsbodden`, 2027-01-01T01:58:03Z) - **401** with `WWW-Authenticate: Bearer` and `{"error":"Missing authorization header"}`. Mermaid code to animated GIF or MP4, 3 tools, API key, MP4 and 1080p paid. Diagram animation and media-generation shelf.
- **#11153 ZeroBloc MCP** (`GeoffreyKnobloch`, 2027-01-01T02:09:16Z) - local stdio AI game studio, 18 tools. Game development shelf.
- **#11154 SolicitorMCP** (`GraemeFulton`, 2027-01-01T02:55:06Z) - keyless `initialize` **200** over SSE as **SolicitorMCP** **1.0.0**, **7** read-only tools (`find_firms`, `firm_accounts`, `place_money`, `similar_cases`, `claim_trends`, `who_runs_this_advert`, `ombudsman_findings`). `claim_trends` returned 10 topics with summaries; `find_firms` given the wrong key (`query` instead of `place`) returned `found: 0` with sources and a tip. UK consumer legal-info shelf (tribunal decisions, claims statistics, Companies House law-firm accounts); legal research shelf carried by Legalcode, CourtListener and Kvasir Legal.
- **#11155 Tradingview** (`qammarabbass`, 2027-01-01T03:36:37Z) - the issue body is the single word "Server"; no endpoint, no tools. Unattributed.
- **#11156 Omni APIs** (`kev-saund`, 2027-01-01T03:51:41Z) - `POST https://api.omnient.vip/mcp` answered **401** `{"error":{"code":"unauthorized","message":"Authentication required","request_id":"..."}}` with no `WWW-Authenticate`. Filing claims VIN decode, public holidays and business days, SEC EDGAR filings and time zones, free tier 100 calls a month through RapidAPI. Multi-utility aggregator shelf.

**Disposition of #11145 Slabline** (`Slabline`, 2026-12-31T20:47:55Z): keyless `initialize` **200** as **slabline** **1.0.0**, **9** tools (`search_cards`, `value_card`, `search`, `fetch`, `where_to_sell`, `buy_below_value`, `set_checklist`, `market_index`, `top_sales`). The October 25 night pass held Slabline in the "regional and single-purpose" group, and the trading-card sales-price shelf is now carried by The Card API (December 19). Held again.

## Shipped: Converted MCP, ad accounts plus first-party conversions behind an approval gate

[Converted MCP](/hermes/mcp/servers/external/converted-mcp/) is served by Leadpages (converted.com, formerly converted.io) at `https://mcp.converted.com/mcp`. `POST` with a JSON-RPC `initialize` and no credential answered **HTTP 401** `{"error":"Unauthorized"}` with `WWW-Authenticate: Bearer resource_metadata="https://mcp.converted.com/.well-known/oauth-protected-resource/mcp"`.

**Discovery, measured.** The protected-resource document answered **200** at **221 bytes** on both the `/mcp`-suffixed and bare routes: resource `https://mcp.converted.com/mcp`, authorization server `https://mcp.converted.com`, bearer tokens in a header, and four scopes: `funnels:read`, `agents:chat`, `agents:approve`, `campaigns:write`. The authorization-server document answered **200** at **618 bytes**: `authorization_endpoint` `https://converted.com/api/mcp/oauth/authorize`, `token_endpoint` `https://mcp.converted.com/api/mcp/oauth/token`, `registration_endpoint` `https://mcp.converted.com/api/mcp/oauth/register`, PKCE `S256`, `token_endpoint_auth_methods_supported` `["client_secret_post","client_secret_basic"]`, grants `authorization_code` and `refresh_token`. There are no API keys.

**The tool catalog.** The vendor's docs page answered **200** at **442,484 bytes** and its `/llms.txt` at **11,219 bytes**; both publish **172** tools across all configurations: **73** read, **33** preview, **66** write. The docs say the client, workspace, role, plan, enabled features and granted scopes decide what `tools/list` returns, and `nextCursor` must be passed back as `cursor`. Twelve categories: Reporting and attribution (17 read tools, including `get_funnel_results`, which returns spend, clicks, impressions, visitors, conversions broken out by source, purchases and a daily series for the window actually measured; and `get_campaign_report`, which carries the panel explaining why the ad platform's conversion count and the first-party count differ), Budgets, bids and keywords (6 preview/apply pairs), Audiences and targeting (6 pairs), Ads and creative assets (7 pairs), Campaigns and ad groups (7 pairs), Experiments and A/B tests (13 write tools), Network setup and controls (Meta, LinkedIn, Amazon and ChatGPT Ads pairs), Agents and approvals, Account reviews and scheduled checks, Site tracking and CRM, Workspace and plans, Pages and domains (11 tools that OAuth cannot grant: `/llms.txt` states Converted OAuth does not offer `pages:read` or `pages:write`).

**The approval design.** Every change tool has a `preview_` counterpart. `publish_funnel_changes` called with no `confirmToken` returns the itemized list of what would go out plus a token; a second call with the same `funnelId` and token publishes. Tokens are single-use, tied to the exact plan shown, expire after **10 minutes**, and are refused with a fresh list if anything changed in between. Campaigns always launch paused with the daily budget clamped between **$1 and $500**. Campaign editing needs `campaigns:write` (not granted by default), a workspace role that can make changes, and the vendor's rollout flag; each has its own refusal sentence. Nine named agents appear under `list_funnel_agents` (Otto strategy, Piper pages, Cash ads, Iris audience, Ray launch, Milo creative, Penn copy, Vera analytics, Cam funnel); `talk_to_funnel_agent` spends workspace AI credits per turn. Rate limits per connection: 60 a minute overall, chat 10, decide 6, publish 3.

**Plans.** Free **$0** (one ad connector, 30 days of platform data, 25 questions a day, no card); Insights **$49** a month (all connectors, two ad accounts, first-party sales and sign-up tracking, customer journeys and heatmaps, account change history); Actions **$149** (unlimited ad accounts, budget and ad changes from chat with preview and undo, three simultaneous site tests, three client workspaces, ad spend covered up to $25,000 a month); Studio **$349** (landing pages and hosting, page split tests, ten site tests, eight client workspaces, spend up to $100,000 a month). Customers of a paid Leadpages plan pay **$29 / $99 / $249**, and Leadpages Optimize and Scale include Insights at no charge. Connectors: Google Ads, Meta, Microsoft Ads, LinkedIn, Amazon Ads, ChatGPT Ads, Google Analytics 4, HubSpot.

**Registry and listing.** Registry `com.converted/mcp` **1.0.0** isLatest (published **2026-12-31T06:23:45Z**, remote `streamable-http` at `https://mcp.converted.com/mcp`, no repository). The mcp.so page (`/servers/converted`, **200** at **87,084 bytes**) marks the listing Verified, names Leadpages (US), Inc. as author and Michael Sacca as submitter, category Data & Analytics, and shows no tool list because tool discovery needs sign-in.

## The shelf reading

The ads-management shelf is carried by Ryze Google Ads MCP, Ryze Meta Ads MCP, Loopthink Google Ads MCP, Agency AI MCP and Mercopilot MCP; the analytics side by SaveYourClicks MCP (Google Ads, GA4 and Search Console) and datavessel; attribution by AdTo MCP (mobile install attribution); creative scoring by AdTest.AI MCP and AdMapix MCP. No guide in the tree joins ad-account spend, GA4, first-party tracking and CRM in one server and reconciles the network's conversion count against the first-party count before a change is applied. Converted is the first server here built around that join, and its sibling surfaces are already catalogued separately: Leadpages MCP (pages, sites, blogs and ads at mcp.leadpages.com) and HTML Pub (mcp.htmlpub.com).

## Listings

Re-measured at 04:0xZ: mcpservers.org `/servers/corpusiq-io` answered **403** at 5,239 bytes behind the Cloudflare edge (the slug `corpusiq-io` is present in `servers/5.xml` of the canonical sitemap read the same hour); mcp.so `/servers/corpusiq-docs` **200** at 859,985 bytes; glama.ai `/mcp/connectors/io.corpusiq/multi-source-mcp` **200** at 739,077 bytes; `registry.smithery.ai` did not resolve (DNS fail, unverifiable, not a delisting); `anthropic_directory_watch.py` exit 0, scanned 1,315 pages, listed False, hits 0.

## Related guides

- [Converted MCP - Ad Attribution and Approved Ad Changes](/hermes/mcp/servers/external/converted-mcp/)
- [Leadpages MCP - Pages, Sites, Blogs and Ads by OAuth](/hermes/mcp/servers/external/leadpages-mcp)
- [SaveYourClicks MCP - Google Ads, GA4 and Search Console, Free and Gated](/hermes/mcp/servers/external/saveyourclicks-google-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [All sweep reports](/hermes/mcp/sweeps/)
