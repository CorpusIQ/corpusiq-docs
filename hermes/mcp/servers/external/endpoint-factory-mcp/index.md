---
title: "Endpoint Factory MCP - SEC 8-K Deadlines for Agents"
description: "Eight keyless tools over SEC 8-K listing deadlines, merger outside dates and reverse splits, plus a Python upgrade check."
category: "Finance"
stars: "0 (hosted service; no repository given, eight keyless tools, six driven)"
added: 2026-12-23
source: "chatmcp/mcpso issue #10578 (radargghq-ui, December 23, 2026 evening sweep); https://web-production-5b4f3753.up.railway.app/mcp driven on 2026-12-24 over keyless initialize, tools/list and six tools/call; registry io.github.radargghq-ui/endpoint-factory 1.2.0 and 1.2.1 read the same day; https://endpoint-factory.up.railway.app/v1/catalog read 2026-12-24"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, sec, edgar, 8-k, deadlines, mergers, reverse-splits, python, x402, keyless]
last_updated: "2026-12-23"
---

# Endpoint Factory MCP

**A delisting deadline, a merger's outside date and a reverse-split start date each sit in the prose of an 8-K filing, and the clock starts the day the filing lands. This server reads the filings hourly and returns the dates as queryable rows: 501 listing and trading deadlines, 343 merger outside dates, 847 merger term records and 167 reverse splits, alongside a Python upgrade check that compares two PyPI releases by signature.**

```
Server type:   Remote (Streamable HTTP, hosted, preview mode)
Endpoint:      https://web-production-5b4f3753.up.railway.app/mcp
serverInfo:    Endpoint Factory 1.0.0, protocol 2025-06-18
Auth:          none (preview mode; priced per call in USDC over x402)
Tools:         8
Registry:      io.github.radargghq-ui/endpoint-factory (1.2.0 and 1.2.1 read; endpoint reports 1.0.0)
Catalog:       https://endpoint-factory.up.railway.app/v1/catalog
Filing:        chatmcp/mcpso #10578 (2026-12-23T22:02:33Z)
Price:         $0.01 per SEC call, $0.005 per Python upgrade check (preview: free while in preview)
```

## The handshake, measured

`initialize` answered **200** with no credential on protocol **2025-06-18** as **Endpoint Factory** **1.0.0**, declaring `tools` only. Its instructions string reads: "Endpoints, datasets and model outputs for AI agents, priced per call in USDC (x402); every product has a free sample." `tools/list` returned **8** tools. Every call answered in `structuredContent` plus a text copy, with a `meta` block naming the product, `mode: preview`, a `data_as_of` timestamp, the source list and `price_usd`.

The catalog at `/v1/catalog` lists the eight products as `status: live`, `payment.mode: preview`, each with a parameter schema and a sample URL. The SEC products renew from **SEC EDGAR filings** (Form 8-K Item 3.01 for the listing deadlines; Form 8-K and its exhibits for the rest) and the Python product reads the **PyPI JSON API** and the published release files of both versions, static reading only (nothing installed or run).

## The eight tools

| Tool | What it returns | Rows at read |
|---|---|---|
| `sec_listing_deadlines` | Nasdaq and NYSE compliance deadlines read from 8-K Item 3.01: `deadline_type` (request_hearing, trading_suspension, regain_compliance), requirement, rule, notice date, source sentence, filing URL, later event | 501 |
| `sec_merger_outside_dates` | The date either side of a US merger or acquisition may walk away, with `change` (stated, amended), `status` and the defined term | 343 |
| `sec_merger_terms` | What one share of a merger or tender-offer target becomes: cash per share, currency, exchange ratio, CVR, proration, deal status | 847 |
| `sec_reverse_splits_upcoming` | The day a listed stock starts trading split-adjusted, ratio, date source, new CUSIP, symbol after, exchange | 167 |
| `python_upgrade_check` | Which functions, classes and arguments your code uses were removed or changed between two PyPI versions, with both signatures | n/a |
| `esports_match_forecasts` | Win probability for each team in pro CS2 matches (current coverage: PGL Major Singapore 2026) | n/a |
| `esports_forecast_history` | The CS2 forecasts with outcomes as a queryable dataset | n/a |
| `esports_model_track_record` | Graded accuracy: log loss, Brier score, accuracy and calibration bins | 39 graded |

Every SEC tool takes the same colonnade of filters: `ticker`, `exchange`, `status`, `since`/`until` on the date field, `columns`, `sort`, `limit`/`offset`, `format` (JSON or CSV) and `changed_since` for polling on the previous answer's `data_as_of`. `python_upgrade_check` takes `package`, `from_version`, `to_version` and either `code` (parsed, never run) or `names` as a dotted comma-separated list.

## Driven: six tools

- `sec_listing_deadlines` (`limit: 4`) returned **501** total rows. Row one: **RIBB**, Ribbon Acquisition Corp., CIK **2035016**, Nasdaq, `deadline_type: request_hearing`, deadline **2026-06-11**, status `passed`, notice date 2026-06-04, filed 2026-06-05, form 8-K, with the quoted sentence "The Company's request for a hearing must be submitted no later than 4:00 p.m. Eastern Time on June 11, 2026." and a sec.gov filing URL plus a `later_event: regain_compliance` link. Row two: **GOCO**, GoHealth, Inc., trading_suspension 2026-06-16 under rule 5550(b)(2), requirement `market_value_listed_securities`.
- `sec_reverse_splits_upcoming` (`limit: 4`) returned **167** rows, including **LGVN**, Longeveron Inc., 1-for-10, split_date 2026-08-27, new CUSIP 54303L302, and **BRCC**, BRC Inc., 1-for-10 on the NYSE.
- `sec_merger_outside_dates` (`limit: 3`) returned **343** rows, including **SGN**, Signing Day Sports, outside date **2026-02-17** (`change: amended`, extended from 2025-12-31 per the quoted sentence) and **HIND**, Vyome Holdings, 2026-03-08 `superseded` with a `later_filing_url`.
- `sec_merger_terms` (`limit: 2`) returned **847** rows: **CMRC**, Commerce.com, Inc., cash **$4.15** per share (USD), filed 2026-12-23 in an Apollo merger; **PEN**, Penumbra Inc., election with $374.00 cash plus a 3.8721 exchange ratio.
- `python_upgrade_check` on `pandas` **1.5.3 to 2.2.3** with `names: pandas.read_csv,pandas.DataFrame.append` reported `removed: 1` (`pandas.DataFrame.append`, with the note that NDFrame has `__getattr__`), `signature_changed: 1` (`pandas.read_csv`, both signatures shown), covering 333 and 337 modules read from the two wheels.
- `esports_model_track_record` returned **39** graded forecasts for PGL Major Singapore 2026: log loss **0.6796** against a coin-flip **0.6931**, Brier **0.2421**, accuracy **0.6923**, and three calibration bins; `data_as_of` read `2026-12-13T18:11:08Z`.

The `meta` block of each SEC call carried `price_usd: 0.01`, `mode: preview`, and fresh `data_as_of` stamps around 2026-12-24T01:35Z to 03:31Z, so the feed is being refreshed hourly as advertised.

## Recorded defects and caveats

- **The registry and the endpoint disagree on the version.** The official MCP registry holds `io.github.radargghq-ui/endpoint-factory` at **1.2.0** and **1.2.1** while `serverInfo.version` reads **1.0.0**.
- **Preview is not a price commitment.** Every product reports `payment.mode: preview` with a null x402 protocol and no network; the catalog says per-call USDC pricing is planned. Treat "free now" as a preview state, not a contract.
- **Deadlines are parsed from filing prose.** Each row carries a `source_sentence` and a `filing_url` (sec.gov), but the extraction is the vendor's; the row is a pointer to the filing, not a legal deadline notice.
- **`status: passed` on the sampled rows.** The listings returned old deadlines (`passed`) on an unordered first page; sort or filter by `since` for the forthcoming ones.
- **No repository link in the filing.** The submission gives no GitHub repository; the only canonical site is the Railway host plus its `/v1/catalog`.
- **The esports model is a side product**, graded on 39 matches with a track record only slightly better than a coin flip (log loss 0.6796 against 0.6931).

## Where this earns its place

The catalog has SEC filing coverage ([SEC EDGAR MCP](/hermes/mcp/servers/external/sec-edgar-mcp/), [StockDatum](/hermes/mcp/servers/external/stockdatum-mcp/)) and one filing-deadline calculator ([SEC Filing Deadlines MCP](/hermes/mcp/servers/external/sec-filing-deadlines-mcp/)), which computes 10-K and 10-Q due dates from rule text. None of those returns **the dates a listed company was actually given** in its own 8-K: the Nasdaq hearing deadline, the merger outside date, the reverse-split start day. This is the first guide in the tree for that class: event dates extracted from corporate filings.

An operator doing diligence, a finance team watching a delisting clock, or an analyst checking whether a merger can be walked away from this month can ask once and get the date with the sentence that states it.

## Limits

- **Preview tier.** No x402 payment was exercised; the free sample lane is what was measured.
- **US filings only.** Nasdaq and NYSE listing rules, US merger agreements and US-listed reverse splits.
- **Extraction, not advice.** A parsed deadline is only as good as the source sentence next to it; `date_source` and `source_sentence` are required reading.
- **No write surface.** Eight read-only tools; nothing changes a filing or an account.

## FAQ

### Do I need an API key to call Endpoint Factory?

No. The endpoint answered `initialize`, `tools/list` and six `tools/call` requests with no credential while the catalog reports `payment_mode: preview`. Paid per-call pricing in USDC over x402 is announced but not active in this capture.

### What are the listing deadlines in `sec_listing_deadlines`?

The dates a Nasdaq or NYSE-listed company was given in its own Form 8-K Item 3.01: hear a notice, submit a compliance plan, request a hearing, or see trading suspended. Each row carries the exchange, the rule (for example 5550(b)(2)), the requirement, the notice date and the quoted sentence.

### How fresh is the data?

The `meta.data_as_of` stamps read between 2026-12-24T01:35Z and 03:31Z on the day of the probe, and the catalog states refresh per call for the Python check and hourly extraction for the SEC products.

### What does `python_upgrade_check` actually compare?

Two PyPI releases of one package, read without installing or running them. It reports removed names, changed signatures and deprecation signals for the names or code you send, and lists how many modules of each release were parsed (333 and 337 for pandas 1.5.3 and 2.2.3).

### Does `changed_since` return only new rows?

It filters on `changed_at` after the timestamp you send, intended to be the `data_as_of` of your previous answer. It is the supported way to poll on a schedule without re-reading every row.

## Related guides

- [SEC Filing Deadlines MCP - 10-K, 10-Q and Form 4 Due Dates](/hermes/mcp/servers/external/sec-filing-deadlines-mcp/)
- [StockDatum MCP - SEC Filings, Free to Sample, Half a Cent](/hermes/mcp/servers/external/stockdatum-mcp/)
- [SEC EDGAR MCP - Full-Text Filing Search for Agents](/hermes/mcp/servers/external/sec-edgar-mcp/)
- [Edgrapi MCP - SEC EDGAR Structured Data for Agents](/hermes/mcp/servers/external/edgrapi-mcp/)
