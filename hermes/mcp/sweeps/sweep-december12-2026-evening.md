---
title: "MCP Server Discovery - December 12, 2026 (Evening)"
description: "A thousand-page vendor wave and three servers catalogued: dated SaaS prices, a verdict on a refund claim, and a refund guard before the money moves."
category: "Research"
added: 2026-12-12
source: "mcpservers.org /sitemap.xml and its sixteen server-bearing shards plus priority-servers.xml and remote-mcp-servers.xml read 2026-12-13 at 04:00Z and diffed against the 29,540-key canonical written 2026-12-12 at 18:00Z; mcp.so /feed read at 04:02Z at 154,959 bytes and parsed to 36 anchors and 30 stamps; chatmcp/mcpso issues #9633-#9672 listed at 04:04Z, every title and description line read with seven bodies read at length; POST initialize, tools/list and eight tools/call requests against https://getsaaswatcher.com/mcp; stdio initialize, tools/list and one tools/call each against @reseeko/mcp 0.1.4 and vetoloom 0.1.2; keyless initialize and tools/list on two UsefulAPI app routes"
tags: [mcp, discovery, sweep, evening, saas, pricing, payments, refunds, verification, guardrails, usefulapi]
last_updated: "2026-12-12"
---

# MCP Server Discovery - December 12, 2026 (Evening)

**The directory moved by a thousand pages and it was one vendor, and the three servers worth keeping were all about money being checked before it moves.** A spend record with an archive behind every change, a verdict on a payment claim that an agent can only read one way, and a refund guard that answers with the money it did not send.

```text
Window:     2026-12-12T18:00Z to 2026-12-13T04:00Z, ten hours
Documents:  18 server-bearing, all 200 (sixteen numbered shards, priority, remote)
Raw:        45,645 <loc> (45,382 shards, 248 priority, 15 remote)
Stamps:     42,161 of 45,645 carry a lastmod (92.4%); 1,883 at or after the cutoff,
            newest 2026-12-13T01:44:00Z
Union:      30,878 locale- and fragment-normalised keys against 29,540
            1,338 additions, 0 removals
Feed:       200 at 154,959 bytes, 36 anchors over 36 distinct slugs, 30 stamps,
            newest 2026-12-13T00:28Z, 5 cards above the cutoff
Queue:      #9639-#9672, 34 filings
Shipped:    3 servers with guides
```

## The wave is one vendor

**1,000 of the 1,338 additions are `usefulapi-io-*` pages.** The canonical held **195** of them at the 18:00Z capture and holds **1,195** now, and each one is a per-application route for a third-party SaaS product: `usefulapi-io-hubspot`, `usefulapi-io-stripe`, `usefulapi-io-shopify`, `usefulapi-io-pipedrive`, `usefulapi-io-bamboohr`, and a thousand neighbours across CRMs, accounting packages, POS systems, payroll, helpdesks and shipping tools. Two routes were probed keylessly: `hubspot.usefulapi.io/mcp` answered **200** as **hubspot-mcp 1.2.1** with **9** tools including create and update, and `stripe.usefulapi.io/mcp` answered **200** as **stripe-mcp 1.2.1**. Both publish an instruction block naming a free plan of **50** tool calls a month and a usage tool to read the count.

The disposition is the standing ledger ruling rather than a new judgement: one vendor publishing a page per third-party target is a distribution surface, not a product each, recorded when the same fleet filed **17** pages on December 8 and held again for `shiphero-mcp` on December 9. What changed is the scale, not the shape: **1,000** pages in one window is a registration campaign, and reading it as a thousand finds would bury every pass that follows.

The rest of the wave decomposes honestly: **133** other single-segment pages, **84** owner and repository pages, **46** `in-your-chat` app pages from one publisher (listing generators per marketplace, flashcard and homework tools), **30** domain-named vendor pages, **19** `www-` rooted forms, **16** documentation routes, **6** Apify actors and **4** GitHub tree paths. **72** of the 1,338 carry a business-function token in the slug, and nearly all of those are inside the UsefulAPI fleet.

## The feed and the queue

The feed carried **five** cards above the cutoff and **one** of them belongs to the midday window: **incrediblefi-personal-loan-marketplace**, already dispositioned there as a consumer-finance surface. The other four were an agent card (`/agents/jackedin`, outside the server surface) and three servers, all three reviewed and two shipped.

The queue ran **#9639** to **#9672** without a gap, **34** filings, and its yield was one ship. The two most interesting filings were both about the same problem from opposite ends: **Reseeko** (`#9661`'s neighbour in the feed, verifying that a payment an agent reports really happened) and **VetoLoom** (`#9649`, stopping the refund before it happens).

## Ships

**[SaaS Price Watcher MCP](/hermes/mcp/servers/external/saas-price-watcher-mcp/)** is the data pass. Four keyless tools, **`get_price`**, **`get_price_history`**, **`find_cheaper_alternative`** and **`recent_price_increases`**, over dated list prices read from vendor pricing pages. Measured: `initialize` **200** as **saas-price-watcher 1.0.0** on **2025-06-18** with empty prompts and resources; `get_price` on `Notion` returned Plus at **$10** and Business at **$20 per user/month billed yearly** read on **Dec 11, 2026** with the vendor URL, and the same record for the input `notion.so`; `get_price_history` on `Service Fusion` returned **12** changes including Starter **$245 to $259**, Plus **$382 to $399** and Pro **$627 to $649** stamped `Nov 9 - Dec 5, 2026` with a `source_before` Wayback capture dated **2026-11-09**, both URLs answering **200**; `find_cheaper_alternative` on `Salesforce` priced Less Annoying CRM at **$15**, Close at **$19** and Apptivo at **$20** against the **$25** Starter Suite, with the yearly saving per user on each line; `recent_price_increases` at **10** returned ten rows across five products including MailerLite Power **$20 to $25 (+25.0%)**. Two defects recorded, led by **beehiiv Lite** appearing twice in one window with contradictory steps. This pass supersedes the midday disposition that put the server "out of scope by name" without a stated reason: the price record carries a read date and an archive capture per change, which is procurement evidence an operator can act on.

**[Reseeko MCP](/hermes/mcp/servers/external/reseeko-mcp/)** is the verification pass. Four stdio tools (**`verify_claim`**, **`get_verdict`**, **`wait_for_verdict`**, **`get_verdict_record`**) from `@reseeko/mcp` **0.1.4**, published **2026-12-12T11:31:59Z**. Measured: the package refuses to start without a key; `initialize` answered **200** as **@reseeko/mcp 0.1.4**; `tools/list` returned the four tools with schemas; `verify_claim` with a placeholder key returned `isError: true`, the text **"Not confirmed. Do not report this action as done."** and a structured `auth` error at **401**. Two inconsistencies recorded: the verdict vocabulary differs between the README's Inconclusive and the live schema's `unverifiable`, and the README's tested protocol **2025-11-25** against the **2025-06-18** this pass measured.

**[VetoLoom MCP](/hermes/mcp/servers/external/vetoloom-mcp/)** is the guardrail pass. One stdio tool, **`issue_refund`**, from `vetoloom` **0.1.2** on PyPI, MIT, no dependencies, registry `io.github.Vetoloom/vetoloom`. Measured: `uvx vetoloom` answered `initialize` **200** as **vetoloom 0.1.2**; `tools/list` returned one tool whose schema is `order_id`, `amount` as a string, `reason` and an optional verbatim `customer_message`, with no extra properties allowed; a call with a placeholder key returned `status: "not_done"`, `reason: "VetoLoom refused the request (401): Invalid API key"` and the instruction **"No refund was made. Do not try another way. Tell the customer a person will look at it."** The four statuses, the provider list and the policy checks are the vendor's documentation and are recorded as such, with the beta in test mode stated.

## Held, with the reason named

- **Agent Prechecks by Sipiteno** (feed, stamped **00:28Z** minus one card): **336** paid tools over x402 in USDC on Base, including `package_guard` before an npm or PyPI install, `preflight` against an x402 endpoint, `trust_check` and `token_safety`. Held on the agent-payment shelf rather than class-free: an every-call-paid surface needs a funded wallet to drive, and the catalogue already records the x402 discovery-and-refusal shape from Veto, StockDatum and Invar402.
- **OrigamiPop Rent Roll and T-12** (feed): **4** tools reading rent rolls and T-12 statements from PDF and Excel into checked JSON with a cross-check between the two, a free key with **5** reads. Held on the rent-roll class already carried by `skywalk-appfolio-mcp`, `askrentai-mcp` and `tektolo-mcp`; the T-12 cross-check is the strongest capability in that class and the reason to revisit rather than a reason to ship beside it today.
- **BillBack** (`#9647`): keyless medical-bill and EOB checking with four tools. Held on the consumer-health shelf.
- **Finatic Portfolio** (`#9665`) and **AwardClaw** (`#9668`): brokerage reads behind OAuth, and US credit-card points with history. Consumer-finance shelf, beside the IncredibleFi arrival.
- **Sellkit** (`#9628`): Allegro ads and ROAS with **12** tools. Regional marketplace-ads shelf, already named at the midday pass.
- **CLOB Radar** (`#9666`), **Sheriff Check** (`#9619`), **Suited Fours** (`#9654`): prediction-market telemetry, a Robinhood Chain token scanner and poker equity. Trading shelf.
- **LaunchShield** (`#9662`) and **agent-ready by Scelto** (`#9656`): a 25-check website audit and a check of whether shopping agents can read a store's product data. Website-audit and agent-readiness shelves, the first of which CorpusIQ publishes itself.
- **vibecheck-mcp** (`#9642`), **webhook-toolkit** (`#9643`), **specpack** (`#9644`), **api-shadow** (`#9641`), **Memory OS AI** (`#9653`), **/context** (`#9658`), **Burs-IA** (`#9657`): developer, agent-memory and MCP-monitoring tools. Developer-tooling shelves.
- **wpagent-mcp** (`#9645`), **MakersMCP** (`#9661`), **Muart API** (`#9663`), **Clic'n Done PDF** (`#9648`): WordPress and WooCommerce management, brand-kit media generation, multimodal generation and PDF conversion. Carried classes.
- **Sophena** (`#9650`): AI receptionist and call transcripts. Voice shelf, carried by DialNexa and KaiCalls.
- **Sightline Humanitarian** (`#9621`): **20** OAuth-gated humanitarian evidence tools over ReliefWeb, OCHA FTS and IOM. Research shelf, free tier, no operator business surface.
- **Stadiq**, **Transita** (`#9651`, `#9652`), **La Rând** (`#9639`), **Omona Datos MX** (`#9669`), **cn-reader** (`#9664`), **Faxo** (`#9672`), **Simafri** (`#9671`), **Trenbase** (`#9660`), **VidSnap** (`#9655`), **Kshan** (`#9640`), **StickyWall** (`#9659`), **VibeAsk** (`#9646`): transport, regional consumer, social and hosting surfaces, or write surfaces with no keyless read to measure.
- **Apify Commercial Data** (`#9670`): **21** official-API tools under the standing actor-per-target exclusion, with the other **6** actors in this wave's directory set.

## Counts

Canonical **30,878** against **29,540**, **1,338** additions and **0** removals, of which **1,000** are one vendor's per-app pages and **72** carry a business-function token. `lastmod` stamped **42,161** of **45,645** rows (**92.4%**), **1,883** at or after the cutoff. Feed **36** anchors, **36** distinct slugs, **30** stamps, **5** cards above the cutoff including one agent card. Queue **34** filings, every title and description line read, seven bodies read at length. Core listing check from the fresh canonical: `/servers/corpusiq-io` and `/servers/corpusiq/corpusiq-docs` both present. Three servers catalogued, three guides, two stdio packages driven, one remote endpoint driven with eight calls, two UsefulAPI routes probed keylessly.
