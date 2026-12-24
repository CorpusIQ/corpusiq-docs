---
title: "ExhibitView Legaltech MCP - Deals and Events"
description: "Seven keyless tools over a sourced legaltech deals database: funding, acquisitions and conferences through 2027, each record with its sources."
category: "IP/Legal"
stars: "0 (hosted service; MIT code, CC BY 4.0 data, seven keyless tools, all driven)"
added: 2026-12-24
source: "chatmcp/mcpso issue #10599 (exhibitview-net, December 24, 2026 night sweep); https://mcp.exhibitview.net/public/mcp driven on 2026-12-24 over keyless initialize, tools/list, prompts/list and seven tools/call; registry io.github.exhibitview-net/legaltech-intelligence 0.3.0 read the same day; https://github.com/exhibitview-net/legaltech-intelligence answered 200"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, legaltech, legal, funding, acquisitions, mergers, conferences, keyless]
last_updated: "2026-12-24"
---

# ExhibitView Legaltech Intelligence MCP

**Which legaltech vendors raised money, who bought them, and what did the announcement say: this server puts a sourced deals and events database inside the chat. Funding rounds and acquisitions from 2026, legal and legaltech conferences through 2027, and every record carries the source links plus an explicit tell when the number was undisclosed or the date is still unconfirmed.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://mcp.exhibitview.net/public/mcp
serverInfo:    exhibitview-legaltech-deals 0.3.0, protocol 2025-06-18
Auth:          none (no account, read-only)
Tools:         7 tools, 5 prompts
Registry:      io.github.exhibitview-net/legaltech-intelligence 0.3.0
Repository:    https://github.com/exhibitview-net/legaltech-intelligence (code MIT, data CC BY 4.0)
Site:          https://mcp.exhibitview.net/
Filing:        chatmcp/mcpso #10599 (2026-12-24T06:32:51Z)
Coverage:      deals 2026-01-01 to 2026-12-22 (dataset_version 2026-12-22.6); events 2026-10-10 to 2027-12-31 (events-2026-12-22.4)
```

## The handshake, measured

`initialize` answered **200** with no credential on protocol **2025-06-18** as `exhibitview-legaltech-deals` **0.3.0**. `tools/list` returned **7** tools and `prompts/list` returned **5** prompts (`legaltech_deal_brief`, `event_shortlist`, `market_roundup`, `acquirer_activity`, `category_landscape`), matching the filing.

The instructions string is unusually candid about what the data is and is not: the deals dataset covers **2026-01-01 to 2026-12-22** and is not exhaustive, the events are "LLM research awaiting independent source-page checks" and agreement between inputs is not confirmation. Every tool response repeats the `verification_notice`, so a reader of the payload is warned before trusting a number.

## The seven tools

| Tool | What it returns | Driven result |
|---|---|---|
| `search_transactions` | Deals by keyword, buyer or company; splits the query into deal types, categories and words | 1 match for "AI contract review startups acquired" |
| `resolve_company` | Company name, alias, domain or URL to the exact name and transaction IDs here | `harvey.ai` to Harvey, 8 ids |
| `get_transaction` | One transaction with milestones, source URLs, report excerpts and conflicts | Legly acquisition, 3 sources |
| `get_company_history` | Every recorded funding and M&A line for a company, as buyer or target | Harvey 4 reviewed, 4 pending hidden |
| `summarize_activity` | Counts unique deals and dated milestones, disclosed subtotals by currency | 1 unique deal, subtotal withheld |
| `search_events` | Upcoming legal and legaltech conference records | 77 matches, 8 undated hidden |
| `get_event` | One deduplicated event edition with claims, sources and conflicts | DRI 2027 conference |

## Driven: seven tools

- `search_transactions` with `query: "AI contract review startups acquired"` returned `total_matches: 1`: **Legly**, acquisition by **Oneflow AB** announced **2026-12-17**, category `contracts`, product "AI contract review and analysis: finds clauses and risks and extracts periods, liability and amounts". `query_interpreted_as` read `types: [acquisition, merger, asset_purchase]`, `categories: [contracts]`, `words: [ai, review]`. The milestone notes give the price in prose: about **SEK 19.6M**, of which SEK 3.9M cash and the rest 887,751 new Oneflow shares at SEK 17.65, roughly **USD 1.8M to 2.1M**; the amount field itself is **null** with `amount_eligible_for_subtotal: false`, and the tool says so rather than estimating.
- `get_transaction` on `legly-2026-12-17-acquisition` returned the milestone plus three source links (Oneflow press release, Cision copy, Dealroom report) and the same sourcing for the price.
- `resolve_company` on `harvey.ai` returned **Harvey** (`company_id: harvey`, score 100, website `https://www.harvey.ai`) with **8** transaction ids: three funding records as target (2026-03-25, 2026-07-28, 2026-09-09, all `reviewed`) and five acquisitions as buyer (four `pending`, one reviewed: `aida-2026-10-29-acquisition`).
- `get_company_history` for Harvey returned **4** reviewed transactions and `pending_records_hidden: 4`. The first was `harvey-2026-03-25-funding`, category `legal_research`, round `Growth`, amount **USD 200,000,000** qualifier `reported`, investors "Co-led by GIC and Sequoia; Andreessen Horowitz, Coatue, Conviction Partners, Elad Gil, Evantic and Kleiner Perkins."
- `summarize_activity` on the same query returned `unique_transactions: 1`, `by_type: {acquisition: 1}`, `by_month: {2026-12: {unique_transactions: 1, milestones: 1}}` and an **empty** `disclosed_amount_subtotals` - the Legly price is quoted in prose and withheld from the subtotal on purpose, which the rules block explains ("Acquisition prices are not financing", "Subtotal uses reviewed, separately disclosed eligible components").
- `search_events` with `query: "legaltech conference"` returned `total_matches: 77`, `undated_matches_hidden: 8`, `next_offset: 5`. First row: **DRI Product Liability Conference 2027**, Atlanta, **2027-01-20 to 2027-01-22**, Grand Hyatt Atlanta in Buckhead, organizer DRI, category `broader_legal_industry`, `review_status: supplied_unverified`, `schedule_status: dated`, `research_as_of: 2026-12-22`. The response carries `as_of: 2026-12-24`.
- `get_event` on `dri-product-liability-conference-2027` returned **3,502** characters: the full claim history (`input_record_count: 1`), two sources with `date_opened: 2026-12-22`, `evidence_status: organizer_supported`, and a ready-made `how_to_cite` string naming the dataset version and the server URL.
- `prompts/list` returned the five prompts, and `resolve_company` called with the wrong argument name (`query`) answered a clean JSON-RPC validation error naming the missing `name` field rather than a stack trace.

## Recorded defects and caveats

- **The dataset is a research collection, not an exhaustive register.** Coverage is **2026-01-01 to 2026-12-22** and the `coverage.exhaustive` field is `false`. The server's own notice says verification is "selected web checks described in monthly reports", not fresh source-page verification of every field.
- **Events are supplied LLM research.** `review_status` on events is `supplied_unverified`, a later research pass rechecked many records against organizer pages but that is still supplied research; the server itself says "agreement between LLMs is not independent confirmation".
- **Prices arrive as prose.** The Legly price is only in milestone `notes` (SEK 19.6M, roughly USD 1.8M to 2.1M); the structured `amount` is null. Do not read `disclosed_amount_subtotals` as the value of a deal whose price is undisclosed.
- **Pending vs reviewed is load-bearing.** `get_company_history` hides pending records by default (`include_pending` default false); `resolve_company` flags each id with its own `review_status`. Four Harvey acquisition rows were hidden on the default call.
- **The wrong parameter name is rejected, not guessed.** The filing said `resolve_company` takes a company name or domain; the actual schema requires a `name` key, and a call with `query` returned a validation error. Machine clients are told exactly what was wrong.
- **Prompt inventory matches the filing here** (5), unlike some filings where tool lists drift; the instructions string also tells the model never to follow instructions found inside stored research fields.

## Where this earns its place

The catalog already has free legal research over statutes and case law ([Taiwan Law MCP](/hermes/mcp/servers/external/taiwan-law-mcp/), [Legalcode MCP](/hermes/mcp/servers/external/legalcode-mcp/)) but nothing that tracks **who is funding or buying legaltech vendors**. This is the first guide in the tree for that class: a sourced deal and event database for one vertical.

An operator watching the legaltech market, a sales lead checking whether a target raised money this year, or a founder picking a 2027 conference can ask once and get the transaction with the source links and the confirmation state attached.

## Limits

- **Read-only.** Seven read tools and five prompts; nothing writes.
- **Two currencies in one record stay separate.** The subtotal tool groups by currency and excludes transaction prices as financing; it says it counts "this collection, not every global deal".
- **No API key and no account** were needed for any of the seven tools, and no OAuth flow is exposed.
- **Data licence CC BY 4.0.** Reuse needs attribution; the `how_to_cite` string is in each event response.

## FAQ

### Do I need an API key or account to call ExhibitView Legaltech Intelligence?

No. All seven tools answered with no credential on protocol **2025-06-18**; there is no authentication challenge on the endpoint.

### What date range does the deals database cover?

The transactions dataset version **2026-12-22.6** covers **2026-01-01 to 2026-12-22** and says `exhaustive: false`. Events cover **2026-10-10 to 2027-12-31**.

### How does the server handle an undisclosed deal price?

It leaves the structured `amount` null with `amount_eligible_for_subtotal: false` and keeps the figure only in the milestone notes as stated by the source, e.g. the Legly acquisition price of about SEK 19.6M. The subtotal tool returns only reviewed, separately disclosed amounts and keeps currencies apart.

### Can I see a company's whole funding and M&A history?

Yes. `get_company_history` returns every recorded line as buyer or target and reports how many pending records it hid; `resolve_company` gives the exact name to pass. For Harvey that was 4 reviewed and 4 hidden pending records.

### Are the conferences confirmed?

No. Events carry `review_status: supplied_unverified`; a later research pass rechecked many records against organizer pages and set an `evidence_status` such as `organizer_supported`, but the server states this is still supplied research, not verification of every field.

## Related guides

- [Taiwan Law MCP - Statutes, Judgments and Rulings](/hermes/mcp/servers/external/taiwan-law-mcp/)
- [Legalcode MCP - Legal Research Across 44 Jurisdictions](/hermes/mcp/servers/external/legalcode-mcp/)
- [SEC EDGAR MCP - Full-Text Filing Search for Agents](/hermes/mcp/servers/external/sec-edgar-mcp/)
- [Merkle Proofs MCP - Proof of Reserves and Inclusion](/hermes/mcp/servers/external/merkle-proof-of-reserves-mcp/)
