---
title: "StockDatum MCP - SEC Filings, Free With an API Key"
description: "Eight SEC tools over 629,816 filing rows: two keyless sample lanes and six data tools free with an email-verified API key (30 req/min burst, commercial use allowed)."
category: "Finance"
stars: "n/a (hosted; two keyless tools, six free with an API key)"
added: 2026-12-12
source: "mcpservers.org new-key wave of 2026-12-12 (canonical diff against mcpservers_canonical_20261212_0433.txt, key stockdatum-com, absent from the canonical); POST initialize, tools/list and nine tools/call requests against https://api.stockdatum.com/mcp read 2026-12-12 between 17:40Z and 18:02Z; the ABVEF 6-K accession cross-checked at sec.gov the same hour. Re-probed 2027-01-02 after the vendor reported x402 switched off on 2026-12-31: initialize 200 as com.stockdatum/sec-filings 1.0.4 and tools/list 200 with the same eight tools, the six data tools now advertising a free email-verified API key"
relevance: "★★☆"
tags: [mcp, discovery, sweep, midday, finance, sec-edgar, insider-filings, free-tier, api-key, keyless-sample]
last_updated: "2027-01-02"
---

# StockDatum MCP

**An insider sale is filed as a table inside a document nobody opens, and the number that matters is one row of that table.** Every business question that starts with "why did the stock move" or "is management buying" ends in EDGAR, and EDGAR answers in filings, not in answers. StockDatum is a hosted server over six extracted SEC datasets. Two lanes answer with no credential at all, and the six data tools run on a free API key once an email address is verified.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://api.stockdatum.com/mcp
Auth:          none for probe and sample; free email-verified API key (sd_free_) for the six data tools
Tools:         8 (2 keyless, 6 with an API key)
Protocol:      2025-06-18
Server:        com.stockdatum/sec-filings 1.0.4, "StockDatum SEC filings"
Datasets:      Form 4, Form 144, 8-K/6-K, 13F, fails-to-deliver, insider clusters
Limits:        no daily call cap once email-verified, 30 req/min burst, commercial use allowed
```

## The handshake, measured

`initialize` answered **200** in **201 ms** with no credential. The first read on 2026-12-12 saw **com.stockdatum/sec-filings 1.0.2**; the re-read on 2027-01-02 saw **1.0.4**, whose `instructions` field now reads: free, no daily call cap once email-verified (30 req/min burst), commercial use allowed, authenticate with a free API key (`sd_free_` prefix from the vendor's signup page) via `Authorization: Bearer <key>` or `X-API-Key: <key>`. `tools/list` answered **200** with **8** tools: `probe`, `sample`, `form4`, `eightk`, `form144`, `clusters`, `f13` and `ftd`. `probe` answered **200** in **49 ms** with `{"ok":true}`, and its own description is the most honest line on the server: it reports that the endpoint is answering and explicitly not that the data is covered or fresh.

## Six datasets, and the size of each

`sample` takes one dataset name and returns the **five newest rows that are at least 24 hours old**, with no key. Driven across all six on 2026-12-12, it reported these totals for the whole dataset:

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

## Pricing, corrected on 2027-01-02

The 2026-12-12 pass read a different billing model: the six data tools refused an unkeyed call with an **x402 v2** invoice inside an HTTP 200, priced per call in USDC on Base. StockDatum switched x402 off on **2026-12-31** and no longer accepts USDC. The server read on 2027-01-02 (**1.0.4**) advertises the free tier in its own `instructions`: no daily call cap once the email is verified, a **30 req/min burst**, commercial use allowed. The tool text adds that `initialize` and `tools/list` are not charged, a bad parameter is not charged and a valid call that returns zero rows is not charged. Paid subscription tiers are listed on the vendor's pricing page. `probe` and `sample` remain keyless.

## What the pass could not verify

The sample lane deliberately excludes the last **24 hours**, so the freshness of a live query needs a keyed call. The dataset totals are start-of-pass counts and will drift. The fails-to-deliver lane's newest settlement was **2026-11-13**, one month behind the read, which matches the SEC's own publication lag rather than a defect in the server.

## Where it fits for an operator

The three useful shapes are all joins the raw filings do not make: a **cluster** screen that flags several insiders buying inside 30 days with a value floor, a **Form 144** watch that pairs a proposed sale with the insider's recent activity, and an **8-K flag** sweep across a competitor set to catch restructurings and delisting notices on the day they land. Each is one call on the same free key, and `sample` is enough to validate the field names before asking for one.

## Connect it

```bash
# Claude Code / Cursor / Codex
npx add-mcp 'https://api.stockdatum.com/mcp'
```

`probe` and `sample` work with no credential. For the six data tools, get a free API key at https://stockdatum.com/signup (email-verified) and send it as `Authorization: Bearer <key>` or `X-API-Key: <key>`. Subscription tiers are listed on the vendor's pricing page.
