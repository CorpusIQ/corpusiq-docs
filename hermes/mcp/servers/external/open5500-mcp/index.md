---
title: "Open5500 MCP - Form 5500 Benefits Data for 70,092 Employers"
description: "Keyless Form 5500 server: who insures each U.S. employer, who their broker is, what the broker is paid, when the plan renews."
category: "Data & Analytics"
stars: "n/a (hosted; free to search, enriched fields need a license)"
added: 2026-12-01
source: "The chatmcp/mcpso queue, filing #8612 posted 2026-12-02 at 00:25Z; keyless initialize and tools/list on https://www.open5500.com/mcp; eight tools driven including search_employers, get_employer, get_state, get_broker, get_recordkeeper and both benchmark modes; the vendor's developers page, homepage and agent pages; and the official MCP registry record com.open5500/open5500"
relevance: "★★★"
tags: [mcp, discovery, sweep, evening, benefits, insurance, form-5500, dol, brokers, benchmarks, keyless]
last_updated: "2026-12-01"
---

# Open5500 MCP

**Most employee-benefits answers live in a filing, not in an API.** Every U.S. employer with a health or welfare plan files a Form 5500, and the Department of Labor publishes the results: the insurance carriers, the broker of record, the commissions that broker was paid, the premiums, whether the plan is fully insured or self-funded, and the month it renews. Open5500 indexes those filings and puts a question surface on top.

For a business operator the shape is unusual and useful in one specific way: it answers about a named competitor, a named prospect or a named client, from public data, without anyone's permission. A broker preparing a renewal, a founder pricing out a switch to self-funding, a supplier prospecting employers whose plans renew in January, an HR lead checking what a peer in the same state actually pays per covered life, all of those are one question against a filing that already exists.

```
Server type:   remote Streamable HTTP
Endpoint:      https://www.open5500.com/mcp
Auth:          none for filing facts; Authorization: Bearer *** or X-API-Key for enriched fields
Server:        open5500 1.1.0, protocol 2025-06-18
Tools:         8, all read-only
Data:          U.S. DOL EBSA Form 5500, Schedule A and Schedule H, refreshed monthly
Coverage:      70,092 employers, 1,693 broker firms, 703 carriers, filings through 2026-10-24
Registry:      com.open5500/open5500; also listed on Glama
Fair use:      30 requests a minute per IP without a key, 100 with one, HTTP 429 past the limit
```

## What answered without a credential

A keyless `initialize` on **https://www.open5500.com/mcp** returned **200** on protocol **2025-06-18** naming the server `open5500` version **1.1.0**, with a single `tools` capability and an instructions string that reads as a product brief rather than a greeting:

> Open5500 answers questions about U.S. employers' health and welfare benefit plans from public Form 5500 filings: insurance carriers, brokers of record and their commissions, premiums, medical funding (fully insured / self-funded), renewal months, plan-year history and comp-rate benchmarks.

A keyless `tools/list` returned all **eight** tools with full schemas. No `prompts`, no `resources`, no authentication challenge on either call, and every tool answered without a header. The vendor's developers page describes the split precisely: without a key you get filing facts, 25 results to a page, and the `employer_type` filter plus searches by website or current name answer **HTTP 403**; a key adds employer type, website, parent company, related filers and the industry description, and raises the limit to 100 requests a minute.

## The eight tools

| Tool | What it answers |
|---|---|
| `search_employers` | Find employers by name, state, city, ZIP, participant count, funding type, renewal month, broker, carrier, line of coverage, industry or a recent broker change |
| `get_employer` | One employer by EIN: every contract with carrier, premium, covered lives and commission, plan years, filing links, 401(k) recordkeeper and assets |
| `get_broker` | A brokerage firm's whole book: clients, participants, premium placed, commissions, rate, states, carriers, and the firms it owns |
| `get_carrier` | A carrier's group business across employers: premium, covered lives, market share |
| `get_state` | One state's benefits market: employer count, participants, premium, funding mix, renewal distribution, top carriers and brokers |
| `get_recordkeeper` | A 401(k) or 403(b) recordkeeper's plans: plan count, share, active participants, assets, size and state distribution, advising firms |
| `get_retirement_advisor` | An advisory or consulting firm's plans among employers on the platform |
| `get_benchmarks` | Broker commission benchmarks by line and group size, or retirement plan administrative-fee benchmarks by plan-asset band |

The benchmark mode is the one most operators will reach for first, because it answers "is this quote normal" with a percentile rather than an opinion, and it states its own basis: `median_comp_rate`, `p25_comp_rate`, `p75_comp_rate` and a premium per covered life per month.

## What the tools returned

**Ohio, 500 or more participants.** `search_employers` with `{"state":"OH","min_participants":500}` answered **621** employers, 25 per page. The largest is The Kroger Co., EIN `310345740`, Cincinnati, **320,385** participants, self-funded, renewing in January, with **$229,370,381** of Schedule A premium and **$359,371** of broker compensation. Its 401(k) holds **$13,078,056,000** of plan assets with **381,763** participants, recordkeeper Fidelity, and the record also carries the change: the previous plan year named Merrill.

**The next employer down is a different shape.** The Procter & Gamble Company, EIN `310411980`, **109,000** participants, **$30,771,233** premium against **$421,259** compensation, a TPA named as UnitedHealthcare, and a plan year of 2024-07 against Kroger's 2025-01. Two Cincinnati employers, two different filing lags, both readable in one call.

**A broker comp benchmark.** `get_benchmarks` with `{"line":"Medical","participants":250}` picked the **250 to 499** band: **12,066** contracts, a median comp rate of **3.52 percent**, a 25th percentile of **1.59 percent**, a 75th percentile of **5.07 percent**, and a median premium of **$589.35** per covered life per month, as of **2026-10-24**. The two Cincinnati employers above sit near the bottom of that distribution, which is what a 320,000-life self-funded plan should look like and is not what a 250-life client should be shown as normal.

**A retirement fee benchmark.** `get_benchmarks` with `{"retirement":true,"plan_assets":5000000}` picked the **$5M to $25M** band: **19,802** plans, **95.6 percent** of them paying administrative expenses out of plan assets, a median of **0.401 percent** of assets, a 25th percentile of **0.202 percent**, a 75th of **0.592 percent**, and a median of **$201** per active participant against a 25th percentile of **$85** and a 75th of **$344**. The response states its own limit in the same payload: fund expenses inside the investments are excluded, so it is not total plan cost.

**A state market.** `get_state` with `{"state":"OH"}` answered **2,741** employers, **3,274,898** participants and **$5,957,115,254** of premium. The funding split sums to the employer count exactly: **1,131** self-funded, **1,018** fully insured, **329** self-funded with stop-loss, **162** with no medical reported, **52** mixed and **49** unknown. Anthem leads the carrier list with **337** employers, UnitedHealthcare has **185**, Medical Mutual **134**; on the broker side Aon has **132** and Gallagher **111**. The state median comp rate is **6.77 percent** against the **3.52 percent** national medical median in the band above, a gap the guide records rather than explains.

**A broker's book.** `get_broker` with `{"name":"Gallagher"}` answered **4,689** contracts covering **7,612,477** participants, **$9,563,774,749** of premium and **$473,557,955** of compensation, a rate of **4.95 percent**, concentrated in Texas (**547** employers), California (**473**) and New York (**299**). The same record lists the **14** firms it owns with acquisition years, from Bollinger in 2013 to AssuredPartners, Woodruff Sawyer, Tompkins and Fred C Church in 2025.

**A recordkeeper.** `get_recordkeeper` with `{"name":"Fidelity"}` answered **9,058** plans at a **22.24 percent** share, **21,722,940** active participants and **$3,138,164,262,098** of assets, median plan size **$47,461,664**. The plan types reconcile to the total (**8,844** 401(k) plus **214** 403(b) equals **9,058**) and so do the six size bands (**216, 115, 2,476, 3,466, 1,857, 928**, which sum to **9,058**).

## The numbers, reproduced by hand

Four ratios were recomputed from the raw fields rather than read off the summary:

- Kroger's `comp_rate` reads **0.0016**, and `$359,371 / $229,370,381` is **0.001567**, which rounds to the printed figure at two significant digits. On a plan this size the summary is rounded enough to hide the difference between 0.15 and 0.16 percent, so the guide quotes the ratio from the two dollar amounts.
- Gallagher's `rate` reads **0.0495**, and `$473,557,955 / $9,563,774,749` is **0.049516**.
- P&G's `comp_rate` reads **0.0137**, and `$421,259 / $30,771,233` is **0.01369**.
- Ohio premium per participant is `$5,957,115,254 / 3,274,898`, or **$1,819.02** a year per participant, a figure the tool does not print and any operator can compute.

## Limits, stated by the vendor and measured here

- **A key gates the enriched fields, not the data.** Filing facts answer without one. `employer_type`, `website`, `parent_company`, `related_filer_group` and `industry_description` come back empty, and searches that use the `employer_type` filter or a website or current-name query answer **403**.
- **25 results a page without a key**, with `total`, `limit` and `offset` in every search response, so paging is explicit rather than implied.
- **Rate limits are published and carried in headers**: 30 requests a minute per IP without a key, 100 with one, `RateLimit-Policy` on the response and **429** past the limit. An invalid key is reported in its own header, `X-Open5500-Key: not valid or no license`, rather than as a generic error.
- **Monthly refresh.** Every benchmark and state response carries `as_of: 2026-10-24` and names the source as the DOL EBSA Form 5500 "Latest" datasets. Anything you read is as fresh as the last monthly load, not as fresh as today.
- **Read-only.** No write tool, no account action, nothing that can file, amend or pay.

## Defects recorded rather than reconciled

- **Two employer counts on one page.** The homepage headline reads **70,092 employers** and its own renewal block reads **All 64,003 employers**. The difference is small enough to be a coverage rule behind one of the two numbers and large enough that a quoted figure can be wrong, so this guide names the tool's own response instead of the marketing page.
- **One not-found message for two lookups.** `get_employer` with a three-digit EIN and `get_broker` with an unknown name both answer `isError: true` with: *Not found in the current Form 5500 filings. Check the spelling, EIN or state code. Brokers and carriers need 5+ employers to have a page.* A bad argument and an absent record are reported the same way.
- **Percentages are rounded to two significant digits.** The dollar fields are exact and the ratio fields are not, which is why every rate in this guide was recomputed.

## Setup

Claude Code and other command-line clients:

```bash
claude mcp add --transport http open5500 https://www.open5500.com/mcp
```

Claude web or desktop: Settings, Connectors, Add custom connector, and paste `https://www.open5500.com/mcp`. Any other client takes the same address as a Streamable HTTP server.

With a key, add it as a header and nothing else changes:

```json
{"mcpServers":{"open5500":{"type":"http","url":"https://www.open5500.com/mcp",
  "headers":{"Authorization":"Bearer ***"}}}}
```

## Frequently asked questions

### Does Open5500 MCP need an API key?

No, for filing facts. `initialize`, `tools/list` and every read tool answered without a credential. A key from a licensed account adds employer type, website, parent company, related filers and industry description, lifts the page limit and the rate limit, and is required for the `employer_type` filter and for searches by website or current name.

### Where does the data come from, and how old is it?

From the U.S. Department of Labor, EBSA Form 5500 datasets, Schedule A and Schedule H, refreshed monthly. Every benchmark, state and state-band response carries `as_of: 2026-10-24` and the source line in the same payload. Plan years vary by employer: Kroger's latest filing here is 2025-01 and P&G's is 2024-07.

### Can it tell me what a specific employer pays its broker?

Yes, when the filing discloses it. `get_employer` returns each Schedule A contract with carrier, lines, premium and commission. Kroger's filing shows **$229,370,381** of premium against **$359,371** of compensation, and the tool reports the rate as **0.0016**.

### Is this only for health insurance?

Health and welfare is the core, and the same record carries retirement: 401(k) and 403(b) plan assets, active participants and the recordkeeper, plus the advisers reported on Schedule C. `get_recordkeeper` and `get_retirement_advisor` read that side.

### Can I use the figures in a proposal?

The vendor asks for a link back to Open5500 or to the original filing when you show the data, and states that the data is provided as is, not as advice. Every employer record carries its own page address, which is the link to cite.

## See also

- [Akta Pro MCP](/hermes/mcp/servers/external/akta-pro-mcp/) - private company intelligence for due diligence: the same instinct of answering about a named company from filings and published records.
- [Disclosedby MCP](/hermes/mcp/servers/external/disclosedby-mcp/) - dated subprocessor and vendor lists, another public-disclosure surface that gets more useful the more you can cite it.
- [Awardlanes MCP](/hermes/mcp/servers/external/awardlanes-mcp/) - U.S. federal award data by territory: public records read as a market rather than as a filing.
- [Sentinelle Creances MCP](/hermes/mcp/servers/external/sentinelle-creances-mcp/) - French creditor-claim deadlines, a compliance surface built the same way on a public register.
