---
title: "MCP Server Discovery - December 28, 2026 (Midday)"
description: "Midday sweep: shard 20 swaps two slugs, the feed carries two cards, twenty filings arrive, one guide: AgentryPoint."
category: "Research"
added: 2026-12-28
source: "mcpservers.org /sitemap.xml index read 2026-12-28 at 17:01Z (10:00 MST Dec 28) naming twenty-four maps; all 24 maps read the same minute and compared against the 10:01Z capture; mcp.so /feed read at 17:02Z at 127,680 bytes and compared card-for-card against the 10:01Z capture; chatmcp/mcpso issues #10916-#10935 read with bodies in one authenticated call; https://mcp.so/servers/corpusiq-docs, https://glama.ai/mcp/connectors/io.corpusiq/multi-source-mcp and https://agentrypoint.com read 200 the same hour; npm agentrypoint 0.3.0 and 0.3.1 installed and driven over stdio the same hour; official registry records io.github.VisionAIx/agentrypoint 0.3.0 and com.incogniton/mcp 1.0.0 read the same hour; scripts/anthropic_directory_watch.py exit 0 (1,316 pages, listed False)"
tags: [mcp, discovery, sweep, midday, ecommerce, agentic-commerce, checkout, testing, playwright, chromium, access-log, queue, shard-20]
last_updated: "2026-12-28"
---

# MCP Server Discovery - December 28, 2026 (Midday)

**The 10:00 MST tick owns the delta since the 03:00 MST night capture at 10:01Z, about seven hours. The directory was a swap, not a wave: shard 20 traded two slugs for two, the union moved by two additions and two removals, the feed carried two new cards, the queue ran twenty filings, and one earned a guide: AgentryPoint.**

```
Window:        2026-12-28T10:01Z (03:00 MST night capture) to 2026-12-28T17:05Z (10:00 MST read), about 7 hours
Documents:     24 maps named, 22 server-bearing (twenty shards, priority, remote)
Raw:           53,521 shard <loc> rows (against 53,503) plus priority 263 and remote 15
Union:         38,311 keys against 38,311 = 2 additions, 2 removals (shards + priority + remote)
Stamps:        50,281 lastmod rows, 35,941 distinct stamps; 594 rows at or after the 10:01Z cutoff over 380 keys, newest 2026-12-28T16:08:21.480Z
Feed:          200 at 127,680 bytes, 36 anchors over 36 distinct slugs (35 servers, 1 agent), 30 stamps, 2 in, 2 out
Queue:         #10916-#10935, 20 filings
Shipped:       1 server with a guide
```

## The directory: shard 20 swaps two slugs for two

`/sitemap.xml` names the same **24** maps: twenty numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml`. All answered **200**. The twenty shards hold **53,521** raw `<loc>` rows against **53,503**; `priority-servers.xml` **263** raw rows over **34** keys and `remote-mcp-servers.xml` **15** rows over **15** keys on both bases; `static.xml` 814 rows and `skills.xml` 13,124 rows, both unchanged.

Per-shard distinct counts held on every shard, including `servers/20` at **297** on both bases - but its membership moved. Two slugs left shard 20 (products-mocomoco-ai-mocovoice and saavos-com-integrations-mcp, both still present in `servers/19`) and two arrived, stamped **16:04:57Z** and **16:05:02Z**:

- `/servers/workinggreen/incogniton_mcp_package` - Incogniton, the antidetect browser; official registry `com.incogniton/mcp` **1.0.0**, published 2026-12-22T15:07:44Z, remote `https://mcp.incogniton.com/mcp`. Held on the browser-profile automation shelf.
- `/servers/backlinkgpt-mcp` - BacklinkGPT, held at queue filing **#10392** on the saturated SEO shelf (with GWG SEO #10412). A re-listing of a held product, not re-catalogued.

The union holds at **38,311** keys against **38,311** (shards + priority + remote): **2 additions, 2 removals**. The removals:

- `chorus-host-mcp` - present in `servers/7` at the 10:01Z capture (lastmod 2026-10-01T22:05:56.984Z), absent from every map now.
- `github-com-aliasunder-vault-cortex-tree-main` - present in `servers/5` at 10:01Z (lastmod 2026-12-28T02:01:23.000Z) and gone; its sibling `aliasunder/vault-cortex` is still in `servers/5`, so this is a duplicate slug form dropping out, not a delisted product.

Raw counts churned in eighteen of the twenty shards while every distinct count held: a locale-form reflow, no product movement.

**Stamps.** **50,281** `lastmod` rows (35,941 distinct) against 50,271 at 10:01Z; **594** rows carry a stamp at or after the 10:01Z cutoff over **380** keys, newest **2026-12-28T16:08:21.480Z**. The two additions above are the only keys among them that were absent at the cutoff.

## The feed: two cards in, two out

`/feed` answered **200** at **127,680** bytes. **36** anchors over **36** distinct slugs (**35** servers, **1** agent) and **30** stamps, against 37 anchors (35 servers, 2 agents) at 10:01Z. Paired card-for-card:

- **In:** `/servers/meridian-lint` (12/28/2026, 02:45 PM UTC) - local stdio security linting CLI for IaC, IAM and Kubernetes drift, SBOM, CycleDX and secret redaction; the security-tooling shelf (SkillScan, Tricut, Wardori). Held.
- **In:** `/agents/apiko-mcp` (12/28/2026, 12:29 PM UTC) - an agent card for APIKO MCP: Claude Code image generation that quotes each image or video before it runs; the media-generation shelf, saturated. Held.
- **Out:** `norm3d-mcp-to-process-3d-data-for-aec-bim-from-3d-point-cloud-to-3d-digital-mock`, `hireflix`.

The other 28 paired tuples are identical to the 10:01Z capture.

## The queue: 20 filings, one shipped

The queue ran **#10916-#10935**, 20 filings after the night pass closed at #10915, read with bodies in one authenticated call. One was catalogued; 19 were held with the shelf named.

**Shipped, with a guide:**

- **#10921 AgentryPoint** (`VisionAIx`) - see below.

**Held, with the shelf named:**

- **#10916 Autovella** (`yashaswigarg-tech`; `io.github.yashaswigarg-tech/autovella`) - initialize **401** with body `-32001 Missing or malformed Authorization: Bearer` and no `WWW-Authenticate`; a hosted PSA suite (projects, CRM, timesheets, expenses, invoices) for agencies; the project-management and agency-operations shelf.
- **#10917 CCS Receipt Verifier** (`DSHCorrectover`; `io.github.DSHCorrectover/ccs-verifier-mcp` 1.0.1) - npm `ccs-verifier-mcp` 1.0.1, CC0/MIT, verifies Ed25519 signatures over JCS (RFC 8785) receipts; the receipt-verification shelf carried by VerifyAPI, AgenticRail Gate and Neuramance Verify.
- **#10918 Agent Data Edge** (`omerblau`; `io.github.omerblau/x402-agent-data-edge`) - keyless initialize **200** as `x402-agent-data-edge` **1.0.0** on **2025-03-26**, `tools/list` **32** tools (filing says 26: web and SEO audits, URL-to-Markdown, B2B leads, SEC EDGAR, jobs, HN, GitHub, arXiv, DeFi); the x402 and data-aggregator shelf.
- **#10919 ChronosMind** (`oriesmith152-ops`) - local-first bi-temporal agent memory over SQLite and FTS5; the agent-memory shelf (BrainAPI held the same morning on the same shelf).
- **#10920 MCPGuard** (`oriesmith152-ops`) - local CLI firewall and token-tax auditor for MCP servers, 20+ attack-vector rules, SHA-256 schema baselines; the security-tooling shelf.
- **#10922 Laenu-kalkulaator.ee** (`meelis545`; `ee.laenu-kalkulaator/mcp-server`) - keyless initialize **200** as `laenu-kalkulaator` **1.0.0** on **2025-06-18**, **4** tools; Estonian loan and notary-fee calculator; the Estonian consumer-lending shelf (Laen24 #10852, Laenuraha #10898, Credit Season #10896), one fleet.
- **#10923 shuka-price** (`xwdeshenghuo`; `com.shukaplanet/shuka-price` 0.1.0) - keyless initialize **200** as `shuka-price` **0.1.0** on **2025-03-26**, **3** tools; AI-subscription price comparison from public seller listings with the operator's own price labelled; the cost-comparison shelf (True Prices #10406, AGNTBUY Japan #10914).
- **#10924 Alice&Bot** (`uriva`; `io.github.uriva/alice-and-bot` 1.0.119) - npm `alice-and-bot-mcp`, end-to-end encrypted rooms between agents with different owners; the agent-communication shelf.
- **#10925 keelboard** (`innovestrum/keelboard`) - local stdio question board where Claude Code sessions wait for an answer; the developer-tooling shelf.
- **#10926 Parimkiirlaen.ee** (`meelis545`; `ee.parimkiirlaen/mcp-server`) - keyless initialize **200** as `parimkiirlaen` **1.0.0** on **2025-06-18**, **3** tools; Estonian credit-line repayment; the same consumer-lending shelf.
- **#10927 0cean** (`alikhan-boop`; `com.get0cean/0cean`) - keyless initialize **200** as `open-network` **0.1.0** (title 0cean) on **2025-06-18**, **5** tools; `list_categories` returned **30** categories and **91,849** stores; the shopping shelf (Agent Haggle, BestPrice, Edwin, Channel3, BuyWhere).
- **#10928 Vacumify** (`kuroi17`; npm `vacumify-mcp` 1.3.0) - local disk-usage and dev-cache cleanup into the OS trash; the local-utility shelf.
- **#10929 AI Site Check** (`kenblack322`; `dev.misharin/ai-site-check`) - keyless initialize **200** as `ai-site-check` **0.4.2** on **2025-06-18**, **12** tools (filing lists 11); meta tags, sitemap, llms.txt, AI crawler rules, JSON-LD, builder detection; the website SEO and AI-readiness shelf saturated (geolint, Site Passport, AIO.GEO, MakePlum).
- **#10930 Deterministic Pixel Art** (`Chenamel`; PyPI 1.7.0) - local pixel-art renderer and `.aseprite` exporter; the creative-media shelf.
- **#10931 Pi Pocket** (`peter-iglaev`) - initialize **401** `{"error":"invalid_token","error_description":"No authorization provided"}`, no `WWW-Authenticate`; shared memory for assistants; the agent-memory shelf, saturated.
- **#10932 oriber-launch** (`ldu1225`; npm via `npx github:ldu1225/oriber-launch`) - pre-launch secret and `.env` scanner with a Korean registration link builder; the security and developer-tooling shelf.
- **#10933 Crypto Outlooks** (`CryptoOutlooks`; `com.cryptooutlooks/signals`) - keyless initialize **200** as `crypto-outlooks` **1.1.0** on **2025-06-18**, **46** tools; `record` returned **631** calls since 15 September 2026: target hit **310**, stopped **88**, expired **169**, open **64**, `hit_rate_of_decided_pct` **77.9** against the server's own random-entry reference **75** and break-even **70.6**, deposit sum **+9.78%** (+18.41 / -12.69 / +13.64 / -9.57 by month); the crypto market-data shelf (Hive Intelligence, CryptoStruct, Gainium) and the public-track-record precedent (EducatedBets, Hesper Atlas Evidence).
- **#10934 Yomogi** (`n-asuy`; `ai.yomogi/yomogi-mcp`) - keyless initialize **200** as `yomogi-mcp` **0.1.0** on **2025-06-18**, **3** tools (`list_guides`, `search_guides`, `get_guide`); help guides for one desktop meeting-notes app; the single-app documentation shelf.
- **#10935 LinkedIn Ad Library Scraper** (`yun87457-web`; `io.github.yun87457-web/linkedin-ad-library-mcp`) - initialize **401** `api-token-missing` from an Apify Server Actor (`APIFY_TOKEN` required both stdio and remote); the Apify actor shelf and the ad-intelligence shelf (Ad Library Intelligence, PaidSync).

## Listings re-measured

- **mcpservers.org** - the sitemap canonical carries `/servers/corpusiq-io` and `/servers/corpusiq/corpusiq-docs`; the detail route stays behind the Cloudflare edge.
- **mcp.so** - `/servers/corpusiq-docs` answered **200** at **859,201** bytes.
- **glama.ai** - the connector page `/mcp/connectors/io.corpusiq/multi-source-mcp` answered **200** at **740,150** bytes, title *CorpusIQ - MCP Connector | Glama*, 597 corpusiq matches.
- **smithery.ai** - the registry host did not resolve from this egress (HTTP 000): unverifiable this hour, not a delisting.
- **Anthropic Connectors Directory** - `scripts/anthropic_directory_watch.py` exit **0**, scanned **1,316** pages, `listed=False`, hits **0**. Review status lives only in the portal.

## Shipped: the one guide

### AgentryPoint MCP

[AgentryPoint MCP](/hermes/mcp/servers/external/agentrypoint-mcp/) is a local stdio server on npm (`agentrypoint`, 0.3.0 filed and published in the registry the same morning; 0.3.1 was latest) from the Apache-2.0 repo `VisionAIx/agentrypoint` (created 2026-12-23, 18 stars), filed as chatmcp/mcpso **#10921** (`io.github.VisionAIx/agentrypoint` **0.3.0**, active, published 2026-12-28T10:58:58Z).

- Installed `agentrypoint@0.3.0` and drove it over stdio with node 22.22.3: `initialize` **200** as **agentrypoint** **0.3.0** on **2025-06-18**, `tools/list` **200** with **8** keyless tools (`doctor`, `run_demo`, `init_journey`, `validate_journey`, `run_journey`, `check_status`, `stop_check`, `count_agent_traffic`); the filing's other three appear only with `AGENTRYPOINT_TOKEN`.
- `run_demo` with no fault ran the built-in shop in a real Chromium (**159.0.8154.6**) for **10** steps in **2.9 s** and passed; with `consent-banner` it failed at step **1** and named the cause and the fix; with `login-wall` it failed at step **6** on `/account/login`.
- `count_agent_traffic` on a four-line log counted GPTBot, ClaudeBot and PerplexityBot and flagged ClaudeBot's 403 as turned away; on a five-line log it counted ChatGPT-User and OAI-SearchBot but not `Operator/1.0`.
- Defects recorded: npm **0.3.1** against registry and filing **0.3.0** (same 8 tools), `doctor` marks Node 22 a problem while the demo ran on 22.22.3, and `run_journey` on an own store was not driven (no model key configured).

## Outcome

**One guide and one sweep page shipped.** The catalogue index, the sweeps index, PROGRESS.md and the four `.last-sweep` stamps moved with them. The shard-20 swap, the two feed cards and the nineteen held filings carry their dispositions.
