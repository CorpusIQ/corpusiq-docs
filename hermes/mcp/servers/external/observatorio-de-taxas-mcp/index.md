---
title: "Observatório de Taxas MCP - Brazil Economic Indicators"
description: "Keyless MCP for Brazilian official indicators: Selic, dollar, euro, credit and IBC-Br series with sources, history since 2015 and index adjustment."
category: "Finance"
stars: "6 (github.com/iosbilario/observatorio-taxas, MIT; BCB series under ODbL 1.0)"
added: 2026-12-28
source: "mcpservers.org servers/20 refill arrival iosbilario/observatorio-taxas, lastmod 2026-12-29T00:35:37.268Z; POST initialize, tools/list and fourteen tools/call requests on https://observatorio-taxas-mcp.onrender.com/mcp read 2026-12-29 between 04:15Z and 05:10Z (21:00 MST Dec 28 tick); official registry records io.github.iosbilario/observatorio-de-taxas 1.14.0 and 1.14.1 (published 2026-12-12T22:45:48Z and 2026-12-12T23:51:43Z) read the same hour; https://observatoriodetaxas.tec.br read the same hour"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, brazil, macro, selic, banco-central, sgs, indicators, keyless, portuguese]
last_updated: "2026-12-28"
---

# Observatório de Taxas MCP

**Serves Brazilian official economic series with the producer, the SGS code, the reference date and the collection time attached to every value: the Selic target at 13.75% a year on 2026-12-29, the dollar at 5.6691 BRL, the credit book at 7,516,601 million BRL. Part of the catalogue is suspended for licensing, which the tools state in the refusal.**

```
Server type:   Hosted remote (Streamable HTTP) on Render
Endpoint:      https://observatorio-taxas-mcp.onrender.com/mcp
serverInfo:    observatorio-taxas 0.1.1, protocol 2025-06-18
Auth:          none, read-only
Tools:         4 (get_latest_indicator, get_indicator_history, calculate_adjustment, compare_indicators)
Registry:      io.github.iosbilario/observatorio-de-taxas 1.14.1 (published 2026-12-12T23:51:43Z)
Repo:          https://github.com/iosbilario/observatorio-taxas (MIT code; BCB series ODbL 1.0)
Vendor:        https://observatoriodetaxas.tec.br (site states 49 series and 1,064 URLs)
```

## The handshake, measured

`POST initialize` to `https://observatorio-taxas-mcp.onrender.com/mcp` answered **200** as **observatorio-taxas** **0.1.1** on protocol **2025-06-18**, pointing `websiteUrl` at `https://observatoriodetaxas.tec.br/mcp/`. Its instructions, in Portuguese, describe Brazilian economic indicators published by Observatório de Taxas from the Banco Central SGS, with adjustment by the product of monthly variations, and say each reply names the producer. `tools/list` answered **200** with **4** tools; parameters and field names are in Portuguese.

| Tool | Required input | What it answers |
|---|---|---|
| `get_latest_indicator` | `indicador` (SGS code or alias) | The latest value with unit, reference date, collection time, producer, SGS code, source URL and licence |
| `get_indicator_history` | `indicador`, `data_inicial`, `data_final` | Points in a date range (500 per call, paginated), with series coverage |
| `calculate_adjustment` | `valor`, `indice`, `data_inicial`, `data_final` | Correction by the product of monthly variations, with accumulated rate, factor, final value and a month-by-month memory |
| `compare_indicators` | `indicadores` (two), `data_inicial`, `data_final` | Two series over one period; series of different nature are summarised separately with the reason |

## Calls driven

**`get_latest_indicator` for the working BCB series** returned, each with producer Banco Central do Brasil, an SGS code, a collection stamp of **2026-12-29T00:17:50-03:00** and an ODbL 1.0 licence block:
- `selic` (also `432`) - **Meta Selic 13.75% a year**, reference date **2026-12-29**, daily points.
- `dolar` (SGS 1) - **5.6691 BRL per USD**, reference date **2026-12-28**.
- `euro` (SGS 21619) - **6.0529 BRL per EUR**, reference date **2026-12-28**.
- `credito` (SGS 20539) - **7,516,601 million BRL**, reference month **2026-11**.
- `poupanca` (SGS 195) - **0.6399% in the period**, reference date **2026-12-24**.
- `ibc-br` (SGS 24363) - **109.21477 index**, reference month **2026-10**.

**`get_indicator_history` for `selic`, 2026-06 to 2026-12** returned **212** points, first value **14.50** on 2026-06-01, and reported the full series available since **2015-01-01** with **4,381** observations.

**`calculate_adjustment` on 1,000 BRL from 2024-01 to 2026-11 with index `4390` (Selic acumulada no mês)** applied **34** months and returned factor **1.4159205680**, final value **1,415.92**, accumulated rate **41.59%**, with a month-by-month memory starting at 0.8% for 2024-02. `get_latest_indicator` for `4390` read **0.97%** for 2026-12. Passing `selic` as the index was refused: *"Meta Selic não é uma variação mensal; reajuste e correção usam índices mensais"* with the accepted codes **4390, 29543, 4449, 11428, 10844, 4466** - Selic acumulada no mês, Taxa Legal mensal, and four IPCA components distributed by the BCB.

**`compare_indicators` for `selic` and `dolar`, 2026-11 to 2026-12** answered with each series summarised separately (Selic first 13.75 and last 13.75 over 59 observations), since the two differ in nature, unit and periodicity.

**Suspended series refused with their source named.** `ipca` (SGS 433), `inpc` (SGS 188), `pib` (SGS 22109), `desocupacao` (SGS 24369), `cdi` (SGS 4389) and `igp-m` (SGS 189) each answered `erro: indicador_suspenso` with the reason *"Redistribuição automatizada ainda não confirmada com o produtor"* and a pointer to the producer and the BCB API URL. The tool schema itself warns that CDI, IPCA, IPCA-15, INPC, IGP-M, IGP-DI, desocupação and PIB may be suspended for licensing.

## Recorded defects and limits

- **Seven of the fifteen aliases tested are refused.** IPCA, INPC, PIB, desocupação, CDI, IGP-M and IPCA-15 answer `indicador_suspenso` until redistribution is confirmed with the producer (IBGE, B3, FGV). What answers are the BCB's own series (Selic, PTAX dollar and euro, credit, savings, IBC-Br) and BCB-hosted monthly indices such as 4390, 29543 and the four IPCA components.
- **`calculate_adjustment` needs a monthly index code, not an alias.** It refused `ipca` (suspended) and `selic` (*"não é uma variação mensal"*), and listed the six accepted codes in the error.
- **Version drift.** The registry carries **1.14.1** (and 1.14.0) while the endpoint reports **0.1.1**; the site release badge read **v1.11.0**.
- **Hosted on a Render free plan.** The first call can take a cold start; this pass measured 0.1 to 1.0 seconds per call once warm.
- **Not financial advice.** The site states the content is informative, without investment recommendation.

## FAQ

### Is Observatório de Taxas free and keyless?

Yes: `initialize`, `tools/list` and every tool call answered **200** with no key on `https://observatorio-taxas-mcp.onrender.com/mcp`, and each result carries its producer, source URL, ODbL 1.0 licence and collection time.

### Which indicators actually answer?

The BCB series answer: Selic target (13.75%), dollar (5.6691), euro (6.0529), credit book, savings return, IBC-Br, and the monthly index codes 4390, 29543, 4449, 11428, 10844 and 4466. Headline IPCA, INPC, CDI, IGP-M, PIB and desocupação are refused with `indicador_suspenso` while redistribution is unconfirmed.

### How fresh is the reading?

Every value carries `data_referencia` and `data_ultima_coleta`. On this pass the collection stamp was **2026-12-29T00:17:50-03:00**, the Selic reference date was the same day, and the dollar reference date was 2026-12-28.

### Can it adjust a rent or a contract value?

Yes with a monthly index code: `calculate_adjustment` on 1,000 BRL between 2024-01 and 2026-11 with index 4390 returned 1,415.92 and a 34-month calculation memory. Aliases for the suspended indices are refused with the accepted code list.

## Related guides

- [Exato Digital MCP - Brazilian CNPJ Risk Checks](/hermes/mcp/servers/external/exato-digital-mcp)
- [ExchangeRateHistory MCP - Official FX Rates Since 1971](/hermes/mcp/servers/external/exchangeratehistory-mcp)
- [InterestRateHistory MCP - U.S. Mortgage and Treasury Rates](/hermes/mcp/servers/external/interestratehistory-mcp)
- [FXMacroData MCP - Macroeconomic Data for FX](/hermes/mcp/servers/external/fxmacrodata-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
