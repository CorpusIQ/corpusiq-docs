---
title: "StockDatum MCP - SEC Filings, Free to Sample, Half a Cent"
description: "Eight SEC tools over 629,816 filing rows: two free lanes that return the newest samples, and per-call USDC pricing from half a cent with the invoice carried inside a 200."
category: "Finance"
stars: "n/a (hosted; two keyless tools, six priced per call)"
added: 2026-12-12
source: "mcpservers.org new-key wave of 2026-12-12 (canonical diff against mcpservers_canonical_20261212_0433.txt, key stockdatum-com, absent from the canonical); POST initialize, tools/list and nine tools/call requests against https://api.stockdatum.com/mcp read 2026-12-12 between 17:40Z and 18:02Z; the ABVEF 6-K accession cross-checked at sec.gov the same hour"
relevance: "★★☆"
tags: [mcp, discovery, sweep, midday, finance, sec-edgar, insider-filings, x402, keyless-sample]
last_updated: "2026-12-12"
---

# StockDatum MCP

**An insider sale is filed as a table inside a document nobody opens, and the number that matters is one row of that table.** Every business question that starts with "why did the stock move" or "is management buying" ends in EDGAR, and EDGAR answers in filings, not in answers. StockDatum is a hosted server over six extracted SEC datasets with an unusual commercial shape: the samples cost nothing and are honest, and every real query is priced per call in USDC with the invoice returned as data.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://api.stockdatum.com/mcp
Auth:          none for probe and sample; x402 payment per call for the six data tools
Tools:         8 (2 keyless, 6 metered)
Protocol:      2025-06-18
Server:        com.stockdatum/sec-filings 1.0.2, "StockDatum SEC filings"
Datasets:      Form 4, Form 144, 8-K/6-K, 13F, fails-to-deliver, insider clusters
Settlement:    x402 v2, USDC on eip155:8453 (Base), 60 second payment timeout
```

## The handshake, measured

`initialize` answered **200** in **201 ms** with no credential as **com.stockdatum/sec-filings 1.0.2**. `tools/list` answered **200** in **89 ms** with **8** tools: `probe`, `sample`, `form4`, `eightk`, `form144`, `clusters`, `f13` and `ftd`. `probe` answered **200** in **49 ms** with `{"ok":true}`, and its own description is the most honest line on the server: it reports that the endpoint is answering and explicitly not that the data is covered or fresh.

## Six datasets, and the size of each

`sample` takes one dataset name and returns the **five newest rows that are at least 24 hours old**, with no payment. Driven across all six, it reported these totals for the whole dataset:

| Dataset | Total rows | Newest row in the sample |
|---|---|---|
| Form 4 insider transactions | **206,455** | filed **2026-12-11** |
| Fails to deliver | **348,853** | settled **2026-11-13** |
| Form 144 proposed sales | **43,723** | filed **2026-12-11** |
| 8-K / 6-K filings | **24,564** | filed **2026-12-11** |
| 13F holding changes | **6,119** | period **2026-06-30** |
| Insider purchase clusters | **102** | run **2026-12-12 06:05:13Z** |

That is **629,816** rows behind an endpoint that answers in under 300 ms. Two of the samples are worth quoting in full because they show what the extraction adds to the filing.

**A 6-K with every event flag pinned to zero.** The newest 8-K/6-K row was **Above Food Ingredients** (`ABVEF`, CIK **1979484**), filed **2026-12-11** and accepted at **17:47:12Z**, with an empty `items` field and **23** boolean flags - `bankruptcy`, `cyber`, `delisting_notice`, `earnings_notice`, `merger_delisting`, `non_reliance` and the rest - all at **0**. The flags are the product here: an operator filtering a watchlist does not want to parse Exhibit 99.1 to find out whether the filing carried a going-concern paragraph.

**An insider sale priced at the seller's own valuation.** The newest Form 144 row was **VIVMARK RESIDENTIAL**, filer **David J. Neithercut** (`Director`), proposing to sell **50,000** units with an aggregate value of **USD 3,335,958.72**, against **774,798,545** units outstanding, through **Fidelity Brokerage Services**, window ending **2027-03-11**, status `OPEN`. The row carries `sold_past_3m_units: 100000`, which is the context a bare Form 144 does not give you.

**A 13F line with both quarters.** On FIGI `BBG000B9XRY4` (**AAPL**) the first row reported shares moving from **1,144,695,425** at **2026-03-31** to **1,162,996,939** at **2026-06-30**, value from **USD 290,512,251,859** to **USD 336,524,794,350**, `change: ADD` at **1.6%**. The value change is roughly double the share change, which is what a rising price does to a share count that barely moved.

**A cluster that names its own concentration.** The clusters table reported a latest run of **2026-12-12** generated at **06:05:13Z** over a **30 day** window from **2026-11-12**, **102** rows. The first row was **WINDWARD BIO GROUP AG** (`WWB`): **3** insiders, **3** buys, total value **USD 54,875,014**, top insider at **36.4%**, every transaction on **2026-11-16**.

## The paid line, drawn as an invoice

`form4` for `AAPL` with `limit: 2` was the payment probe. It returned **HTTP 200** with `result.isError: true` and a `structuredContent` block of `x402Version: 2`, an error string naming the price (**0.02 USDC on eip155:8453**) and the terms version (**2026-11-27**), plus an `accepts` array carrying `scheme: exact`, `amount: 20000`, the USDC contract `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`, the pay-to address `0x4aB98228FD419cE7Ca07d702000477D66b63C468` and `maxTimeoutSeconds: 60`.

Per-tool prices, read from the tool descriptions: `ftd` **0.005**, `f13` **0.01**, `form4` / `eightk` / `form144` **0.02**, `clusters` **0.03** USDC. At worst that is three cents for a query, and the free `sample` lane answers well enough to decide whether it is worth three cents.

The refusal is a defect worth naming for anyone writing a client: **the payment challenge arrives on HTTP 200**. A transport-level check on the status code sees success, and a client that does not read `isError` will parse an invoice as a result set with zero rows. The server is careful about this in its own tool text - "a valid call that returns zero rows is not settled" - but the wire contract still needs the body read.

## What the pass could not verify

The sample lane deliberately excludes the last **24 hours**, so the freshness of a live query cannot be proven without paying. The dataset totals are start-of-pass counts and will drift. The fails-to-deliver lane's newest settlement was **2026-11-13**, one month behind the read, which matches the SEC's own publication lag rather than a defect in the server.

## Where it fits for an operator

The three useful shapes are all joins the raw filings do not make: a **cluster** screen that flags several insiders buying inside 30 days with a value floor, a **Form 144** watch that pairs a proposed sale with the insider's recent activity, and an **8-K flag** sweep across a competitor set to catch restructurings and delisting notices on the day they land. Each is a paid call. The free `sample` lane is enough to validate the field names before a single cent moves.

## Connect it

```bash
# Claude Code / Cursor / Codex
npx add-mcp 'https://api.stockdatum.com/mcp'
```

A keyless client can drive `probe` and `sample` immediately. A metered client needs an x402 wallet with USDC on Base; the invoice names the asset, the amount and the pay-to address on every refusal, so no key exchange is required.
