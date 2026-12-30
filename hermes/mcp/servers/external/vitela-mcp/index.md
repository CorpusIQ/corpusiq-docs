---
title: "Vitela MCP - Annual Accounts Across 119 Countries"
description: "Keyless MCP server over annual accounts of 28,308 companies in 119 countries: income statement, balance sheet, ratios and rankings in euros."
category: "Finance"
stars: "0 (alfonsoguv/vitela-mcp at read 2026-12-29; plugin MIT, data under separate terms)"
added: 2026-12-29
source: "chatmcp/mcpso issue #11002 filed 2026-12-29T19:37:24Z; keyless POST initialize, tools/list and eleven tools/call on https://vitela.ai/mcp 2026-12-30 04:10Z to 04:20Z (paises, buscar_empresas, cuentas_empresa, ranking, comparar_empresas, hechos_xbrl, search, fetch, metricas_disponibles); official registry ai.vitela/cotizadas 3.0.0 isLatest; GitHub alfonsoguv/vitela-mcp created 2026-12-29T19:29Z and its README read the same hour; vitela.ai/en/mcp/ and /en/metodologia/ answered 200"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, finance, company-accounts, annual-accounts, filings, esef, edgar, global, keyless, remote]
last_updated: "2026-12-29"
---

# Vitela MCP

**The annual accounts of 28,308 companies in 119 countries, taken from official filings - SEC EDGAR, ESEF, CNMV, CNINFO, DART, KAP, CVM, CNBV - and kept in euros, with revenue, balance sheet, cash flow, ratios, rankings and side-by-side comparison. Free, read-only, and no key.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://vitela.ai/mcp
Auth:          none (free, read-only, no sign-up, no key)
serverInfo:    ai.vitela/cotizadas 3.0.0, protocol 2025-06-18
Tools:         9 (all read-only)
Coverage:      119 countries, 28,308 companies (paises, measured 2026-12-30)
Registry:      ai.vitela/cotizadas 3.0.0 (Official MCP Registry, isLatest)
Repo:          github.com/alfonsoguv/vitela-mcp (0 stars at read, created 2026-12-29)
Vendor:        Vitela (hola@vitela.ai)
```

## The handshake, measured

A keyless `POST https://vitela.ai/mcp` with a JSON-RPC `initialize` answered **HTTP 200** on protocol **2025-06-18** as **ai.vitela/cotizadas** version **3.0.0**. The initialize instructions state the scope: annual accounts (income statement, balance sheet, cash flow, ratios) of 25,000+ companies in about 120 countries, historical figures only, no share prices, forecasts or advice, all amounts in euros and in units rather than thousands, and non-euro accounts converted at European Central Bank reference rates - the balance sheet at the closing date, flows at the average of the year. `tools/list` returned **9** tools.

| Tool | What it returns |
|---|---|
| `cuentas_empresa` | One company's accounts by fiscal year (up to 20): income statement, balance sheet, cash flow and ratios, by name, brand, ticker, ISIN, LEI or regulator ID |
| `buscar_empresas` | Company lookup by name, brand or ticker, or a country, market or sector listing, largest first |
| `ranking` | Largest or smallest companies by a line item or ratio in a fiscal year, worldwide or filtered by country, sector or market |
| `comparar_empresas` | 2 to 10 companies side by side, from one or several countries, in one fiscal year |
| `hechos_xbrl` | Any line item exactly as tagged in the filing (dividends, inventories, leases, R&D, segments), by tag fragment |
| `paises` | The countries covered, each with its company count and first and last fiscal year |
| `metricas_disponibles` | Line items and ratios with their definitions and the IFRS tags behind each |
| `search`, `fetch` | Search that returns id, title and a citable URL, and a full accounts document with its source link |

## Coverage, measured

`paises` returned **total: 119** countries. The largest counts at the read: China **5,874** companies (fiscal years 2010 to 2026), United States **5,216** (2018 to 2026), South Korea **2,738**, Norway **1,757**, Romania **1,246**, Colombia **1,037**, United Kingdom **889**, Lithuania **593**, Brazil **589**, Turkey **582**. `buscar_empresas` without a filter reported `total: 28,308`, fifty per page, largest first.

The vendor's own README is candid about the limits: coverage is uneven, Germany, Japan, India and Switzerland are thin, most unlisted companies are missing, and the figures are annual only. Sources named per country in the tool output: SEC EDGAR for the US and foreign filers there; ESEF for the EU, UK, Norway and Iceland; CNMV for Spain; CNINFO for China; DART for South Korea; KAP for Turkey; CVM for Brazil; CNBV and BIVA for Mexico.

## Worked examples, measured

- **`cuentas_empresa` Inditex** answered **2025** (closing 2026-01-31): revenue **39,864,000,000 EUR**, operating income **7,997,000,000**, net income **6,220,000,000**, total assets **35,638,000,000**, equity **20,395,000,000**, EBITDA approx. 11,267,000,000, basic EPS 1.996; ratios: operating margin **20.06%**, net margin **15.6%**, ROE **30.5%**, ROA **17.45%**, leverage 0.7474, liquidity 1.54, revenue growth 3.19%. The record carries LEI 549300TTCXZOGZM2EY83, ticker ITX.MC and six fiscal years (2021-01-31 to 2026-01-31).
- **`ranking` revenue worldwide 2025** returned Amazon **634,455,485,541 EUR**, Walmart **624,594,083,536** (closing 2026-01-31) and UnitedHealth **396,082,901,810**, with a source line citing SEC EDGAR.
- **`ranking` Spain net income 2025** returned Banco Santander **15,500,000,000**, BBVA **11,126,000,000**, Iberdrola **6,790,000,000** and Inditex **6,220,000,000**.
- **`comparar_empresas` Inditex and H&M** put them side by side in EUR: H&M (closing 2025-11-30) shows revenue **20,538,668,147 EUR** next to its reported-currency block `en_moneda_original` of **228,285,000,000 SEK**.
- **`hechos_xbrl` Iberdrola, Dividends, 2025** returned **9** facts, first `ifrs-full:DividendsPaidClassifiedAsFinancingActivities` **1,275,000,000 EUR** - the figure the vendor's own README quotes.
- **`fetch` on Inditex** returned a markdown table of seven fiscal years (2019-2025) with revenue, operating income, net income, assets, equity, cash flows, margins, ROE and ROA, and a page link to cite (vitela.ai/es/inditex/).
- **`search` "Inditex revenue 2025"** returned Inditex, Inditex Romania and Inditex Norge, each with id, title and URL.

## Reading the figures

- **Euros, in units.** Amounts are euros, not thousands. Non-euro filers are converted at ECB reference rates, with the main figures also in `en_moneda_original`.
- **Fiscal year rule.** The year is the closing date's year, except closings from January to May, which belong to the previous year. Inditex's year ending 31 January 2026 is its fiscal year 2025.
- **Net income includes minorities**, so it can differ from the attributable figure a company announces; the response also carries `resultado_atribuido`.
- **The source string travels with the answer**, naming the register and its non-endorsement line (the CNMV, SEC and similar do not endorse the page).
- **Spanish field names, English allowed.** Tool and field names are Spanish (`cuentas_empresa`, `ingresos`, `resultado_neto`); the `ranking` schema notes English metric names also work.

## Quirks measured

- **Unknown arguments are ignored, not refused.** `buscar_empresas` called with `{"q": "Inditex"}` returned the unfiltered first page (`total: 28,308`, top banks) instead of the three Inditex matches: the filter parameter is `texto`. Use the schema's names.
- **A missing or unknown company is a plain Spanish message, not JSON.** `cuentas_empresa` with no `empresa` answered `isError` with "Falta la empresa: indica su nombre, ticker, ISIN o LEI...", and an unknown name answered "No encuentro ninguna empresa que coincida con «...»".
- **Per-share XBRL facts scale oddly.** In `hechos_xbrl` for Inditex dividends, FY2025 per-share tags came back as **1,750,000** and **1,680,000** in `EUR/acción` where FY2024 read **1.54**; the euro totals look right. Check any per-share fact against the filing before quoting.
- **One shared per-minute request limit** across users, per the vendor README; a rate-limited call should be retried after a minute.

## Install

```json
{
  "mcpServers": {
    "vitela": {
      "url": "https://vitela.ai/mcp"
    }
  }
}
```

No authentication step: add the URL and call a tool. The vendor guide is at vitela.ai/en/mcp/.

## Why This Matters for Operators

Ask about another company and the answer is either memory or a filing. Vitela's design choice is to make the filing the answer: every company carries the register its accounts came from, every source string names the regulator or register, amounts are normalised to euros so entities can be compared across countries, and `hechos_xbrl` returns a figure under the exact tag it was filed with.

The practical value is that comparisons stop being apples-to-oranges: a Spanish listed company, a Swedish retailer and a US filer can be placed side by side in one currency, with the fiscal year defined by closing date, and line items traceable back to the filing.

## Business Relevance

- **Operators evaluating suppliers or competitors** can pull the filed accounts of a rival or a customer by name, ticker or LEI.
- **Finance teams** get a cross-border peer set in one currency without a terminal subscription.
- **Consultants and analysts** can run ranked lists by revenue, margin or ROE, worldwide or in one country, and cite the page URL.
- **M&A and business development** can screen companies by size and growth in countries a US-only filing search would miss.
- **Accountants** can pull one line item, such as dividends or inventories, exactly as tagged in the filing.

## Integration with CorpusIQ

CorpusIQ connects the operator's own systems - Stripe, QuickBooks, GA4, the CRM - for the business answer drawn from live records. Vitela adds the outside view of the same question from official filings: a competitor's filed revenue, a supplier's balance sheet, a market ranking. Both are read-only: CorpusIQ retrieves from external sources without storing data, and the Vitela README states its hosted server is free, read-only and keyless. The difference matters for trust: a figure that comes from a filing can be checked against the filing, which is the answer discipline CorpusIQ argues for.

## Limitations

- **Brand new.** The GitHub repository was created 2026-12-29T19:29Z, the same day as this filing, with **0** stars at read; the hosted server reports version 3.0.0, the same as the registry's latest record.
- **Coverage is uneven**: per the vendor README, Germany, Japan, India and Switzerland are thin and most unlisted companies are missing.
- **Annual only** - no quarterly reports, no share prices, no forecasts.
- **Hosted and closed source**; the repository carries a plugin (MIT) but not the server, and the data terms live in the vendor's legal notice, not the repository licence.
- **One shared request limit per minute** for all users.
- **Spanish-first responses**: source strings, notes and error messages are in Spanish.
- **A per-share scaling quirk in XBRL facts** (above) needs a check before quoting.

## FAQ

### Is Vitela MCP free?
Yes. The vendor README and the endpoint agree: free, read-only, no sign-up and no API key.

### How many companies and countries does Vitela cover?
`paises` listed **119** countries on 2026-12-30 and `buscar_empresas` reported **28,308** companies, fifty per page. The vendor says "more than 25,000 companies in about 120 countries"; coverage is uneven, with Germany, Japan, India and Switzerland called thin.

### What currency are the figures in?
Euros, in units rather than thousands. Non-euro accounts are converted at European Central Bank reference rates, and the response keeps the main figures in the reporting currency under `en_moneda_original`.

### Which fiscal year is a January year-end?
The year of the closing date, except closings from January to May, which belong to the previous year. Inditex's year ending 31 January 2026 reads as fiscal 2025.

### Can I get a figure exactly as tagged in the filing?
Yes, with `hechos_xbrl`: pass the company and a tag fragment such as `Dividends` or `Inventories`. It returned 8 dividend facts for Inditex and 9 for Iberdrola; per-share values carried a scaling quirk that year.

### Does Vitela include unlisted companies?
Partly: the Inditex search returned Inditex Romania and Inditex Norge as well, but the vendor says most unlisted companies are missing.

## Related guides

- [Clarifo - Source-Cited SEC and Nordic Filings for Agents](/hermes/mcp/servers/external/clarifo-mcp)
- [The Company Atlas MCP - Trade Data and Company Registries](/hermes/mcp/servers/external/company-atlas-mcp)
- [SEC EDGAR MCP - Full-Text Filing Search for Agents](/hermes/mcp/servers/external/sec-edgar-mcp)
- [FileClerk MCP - UK Company Deadlines and Filed Figures](/hermes/mcp/servers/external/fileclerk-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
