---
title: "InfoFundos MCP - Brazilian Investment Fund Data"
description: "Keyless MCP for Brazilian investment funds: registration data, daily NAV, CDI-relative returns, monthly portfolios and portfolio changes."
category: "Finance / Investment Funds"
stars: "n/a (hosted remote Streamable HTTP; three funds and the CDI are keyless, the rest need an X-API-Key plan)"
added: 2027-01-01
source: "chatmcp/mcpso issue #11180 filing read 2027-01-02T04:01Z; POST https://www.infofundos.com/api/mcp initialize 200 and tools/list 9 tools, then 21 tools/call requests driven between 04:03Z and 04:08Z on 2027-01-02; registry.modelcontextprotocol.io com.infofundos/fundos 1.0.0; vendor pages infofundos.com/rest-api/ia and /rest-api read the same hour"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, brazil, investment-funds, fundos, cdi, nav, portfolio, keyless, finance]
last_updated: "2027-01-01"
---

# InfoFundos MCP

**A Brazilian fund's registration, its daily quota, its monthly portfolio and its return against the CDI live in three different places on the CVM data trail. InfoFundos puts them in one keyless MCP server: search by name or CNPJ, read the fund's file, compare return windows to the CDI, pull NAV history and inspect what the portfolio held and what changed between two months.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://www.infofundos.com/api/mcp
Auth:          none for three open funds and the CDI; X-API-Key header (or HTTP Basic) for a paid plan
Tools:         9, all read-only
serverInfo:    infofundos 1.0.0, title "InfoFundos", protocol 2025-06-18
Registry:      com.infofundos/fundos 1.0.0 (isLatest, published 2027-01-01T20:25:48Z)
Repository:    github.com/infofundos-com/infofundos-skills (MIT)
Vendor:        infofundos.com/rest-api/ia
```

## The handshake, measured

`POST https://www.infofundos.com/api/mcp` with a JSON-RPC `initialize` and no credential answered **HTTP 200** as `infofundos` **1.0.0**, title **InfoFundos**, on protocol **2025-06-18**, with the `tools` capability only.

The initialize `instructions` (Portuguese) state the data surface and the rule: data on Brazilian investment funds (registration, daily quotas, monthly portfolios) and the CDI; three funds are open without signup (Verde Master FIM, Tempo Capital Principal FIA, Sparta Cíclico FIM); a subscriber connects with a key and sees the funds the plan includes; call `buscar_fundo` first; **describe the data, do not recommend, do not rank and do not say whether it is worth investing; always cite InfoFundos and the data date.**

`tools/list` answered **HTTP 200** with **9** tools: `buscar_fundo`, `dados_cadastrais`, `desempenho`, `serie_historica`, `carteira`, `carteiras_disponiveis`, `comparar_carteiras`, `indices_disponiveis` and `serie_indice`.

## The nine tools

| Tool | What it returns | Key args |
|---|---|---|
| `buscar_fundo` | Search by fund name (3+ characters) or CNPJ; returns id, CNPJ, class, status | `consulta` |
| `dados_cadastrais` | Administrator, manager, class, status, registration date, net assets | `fundo` (id or CNPJ) |
| `desempenho` | Returns in standard windows against the CDI, volatility, worst drawdown, net flows, average net assets | `fundo`, optional `inicio` / `fim` |
| `serie_historica` | Daily, monthly or yearly quota, net assets, subscriptions, redemptions and unitholders | `fundo`, `inicio`, `fim`, `frequencia` |
| `carteira` | Portfolio holdings ranked by share of net assets, with concentration | `fundo`, `competencia` (YYYY-MM), `maiores` (1-50) |
| `carteiras_disponiveis` | Months with a published portfolio, the date received and whether positions were omitted | `fundo` |
| `comparar_carteiras` | Holdings that entered, exited, increased or decreased between two portfolios | `fundo`, `de`, `ate` |
| `indices_disponiveis` | Indices whose series can be read (CDI) | none |
| `serie_indice` | Index values by day, month or year with the accumulated return and its base date | `indice`, `inicio`, `fim`, `frequencia` |

## Driven: the three open funds

Keyless calls on 2027-01-02, data dated **30/12/2026** unless stated:

- `buscar_fundo` `"Verde"` matched **183** funds and returned one open record: **Verde Master FIM**, id **24671**, CNPJ **07.455.507/0001-89**, Multimercado, Em Funcionamento Normal. The other 182 are behind the Fundo plan and the answer says so.
- `buscar_fundo` `"Tempo"` matched **10** and returned **Tempo Capital Principal FIA**, id **13105**, CNPJ **11.046.362/0001-30**, Ações.
- `buscar_fundo` `"Sparta"` matched **86** and returned **Sparta Cíclico FIM**, id **25217**, CNPJ **07.552.643/0001-97**, Multimercado.
- `buscar_fundo` `"Itau"` matched **2,048** funds with **zero** rows returned and `isError: false` - a count without data, not an error. `"a"` was refused `isError: true` with `Informe pelo menos 3 letras do nome, ou o CNPJ com 14 dígitos.`
- `dados_cadastrais` on **24671**: full legal name VERDE MASTER FUNDO DE INVESTIMENTO FINANCEIRO MULTIMERCADO RESPONSABILIDADE LIMITADA, registered **24/02/2006**, administrator **INTRAG DTVM LTDA.** (CNPJ 62.418.140/0001-31), manager **VERDE ASSET MANAGEMENT S.A.** (CNPJ 19.749.539/0001-76), net assets **R$ 5.402.555.148,22**, `dadosAte` 2026-12-30.
- `indices_disponiveis` returned one index, **CDI** (id 1).
- An unknown id (`99999`) returned `isError: false` with the message naming the three open funds and the paid plan - again a message, not an error flag.

## `desempenho`: return windows against the CDI

`desempenho` on Verde Master FIM (series start 03/04/2006, data to 30/12/2026) returned this table:

| Window | Fund | CDI | % of CDI |
|---|---|---|---|
| No mês | 0.23% | 1.07% | 21.10% |
| No ano | 10.07% | 13.98% | 72.03% |
| 12 meses | 10.41% | 14.11% | 73.77% |
| 24 meses | 29.84% | 30.43% | 98.05% |
| 36 meses | 47.51% | 44.48% | 106.80% |
| 60 meses | 102.51% | 83.69% | 122.49% |
| Desde o início | 2,412.95% | 664.46% | 363.14% |

The same answer carries annualised volatility **7.92%**, the worst drawdown **-26.99%** from 16/06/2008 to 27/10/2008, net flows **-R$ 27.592.777.336,08** since inception, the 12-month average net assets **R$ 5.778.507.431,37**, **24** unitholders, and the note that fees and target audience are not in this base. It also prints the CVM boilerplate: past performance is no guarantee, and fund investments are not guaranteed by the administrator, the manager, any insurance mechanism or the FGC.

## Series, portfolios and portfolio changes

- `serie_historica` monthly for 2025 returned 12 rows: the quota went from **19.7363** (31/01/2025) to **22.8300229** (31/12/2025) while net assets fell from **R$ 7.213.976.027,37** to **R$ 5.758.280.893,96**.
- `carteiras_disponiveis` reported **248** portfolios, **04/2006 to 11/2026**, with a `posicoes_omitidas` flag per month: 2026-08 through 2026-11 read `sim` (positions omitted), 2026-07 and older read `não`. The November 2026 portfolio was received **2026-12-09**, net assets **R$ 5.585.905.280,65**.
- `carteira` for 11/2026 named **28** positions and said **10 categories were omitted, summing 43.04% of net assets**; the five largest named positions were **71.49%** and the ten largest **107.21%**. The top lines: **Investimento no Exterior 17.308%** (omitted), **Operações Compromissadas Cod. SELIC 760199 Venc. 15/05/2035 16.585%**, **Títulos Públicos Cod. SELIC 760199 Venc. 15/05/2035 16.477%**, **Cotas de Fundos 16.401%** (omitted), **Títulos Públicos 760199 Venc. 15/08/2040 13.538%**.
- Percentages that sum past 100 are explained by the answer itself: shares are measured against net assets, not as parts of a whole, so the positive lines summed to **161.62%** of net assets.
- `comparar_carteiras` with no dates compared **06/2026 to 07/2026** (skipping 08/2026-11/2026 because those portfolios omit positions) and listed entries such as **Operações Compromissadas 760199 Venc. 15/08/2030 +20.02 p.p.** and **Investimento no Exterior 3GRAAL - VERDE GRAAL FUND, LLC +17.35 p.p.**
- `serie_indice` for CDI annual 2026 read **3,572.46448927821935** at 31/12/2026 against **3,132.62460010729444** at 31/12/2025, accumulated **14.04%** over the year. The `desempenho` answer, dated 30/12/2026, showed the CDI "no ano" at **13.98%** - two surfaces one data day apart, recorded as measured.

## Limits, caveats and defects

- **Keyless scope is three funds and the CDI.** Everything else needs an `X-API-Key` (sent as `X-API-Key: <key>`) on a plan: **Fundo R$ 49/mês** (was R$ 199), **Série R$ 399/mês** (was R$ 699), **Carteira R$ 699/mês** (was R$ 999) per the vendor pricing page read 2027-01-02, billed via Stripe. Vendor FAQ: rate limit is the same on every plan, **300 requests a minute, 100,000 a day, 5 concurrent**; the API also accepts HTTP Basic with account email and password.
- The vendor page claims **25,000+ funds** coverage under CVM 175 and says the open test set is three funds "liberados para testes e validação gratuita da sua integração antes de assinar".
- **Count-without-data is not an error.** `buscar_fundo` for a broad name returns `total` with `fundos: []` and `isError: false`; an unknown fund id also returns `isError: false` with the plan message. A client that only checks `isError` will read an empty answer as an answer.
- **Recent portfolios omit positions.** The newest four months carried `posicoes_omitidas: sim` in this read; `carteira` and `comparar_carteiras` name what was omitted in the payload.
- Answers are in Portuguese; the vendor says the server "works best in Portuguese".

## FAQ

### Is InfoFundos free to use?

The MCP endpoint is keyless for **three funds** (Verde Master FIM, Tempo Capital Principal FIA, Sparta Cíclico FIM) and the **CDI** index. Any other fund needs a paid API plan and an `X-API-Key` header; the vendor lists Fundo at R$ 49/mês, Série at R$ 399/mês and Carteira at R$ 699/mês (read 2027-01-02).

### Where does the data come from and how fresh is it?

The answers carry a `dadosAte` date: registration data and performance read **30/12/2026** and the CDI series read **31/12/2026** on 2027-01-02. The repository describes the data as CVM-sourced; the vendor page cites CVM 175 coverage. Each answer ends with `Fonte: InfoFundos.`

### Can it tell me whether a fund is a good investment?

No, and the server's own instructions forbid it: describe the data, do not recommend, do not rank, cite InfoFundos and the data date. Answers also carry the CVM boilerplate that past performance does not guarantee future returns.

## See also

- [Observatorio de Taxas MCP - Brazil Economic Indicators](/hermes/mcp/servers/external/observatorio-de-taxas-mcp/) - keyless Brazilian macro series (Selic, dollar, credit, IBC-Br)
- [Exato Digital MCP - Brazilian CNPJ Risk Checks](/hermes/mcp/servers/external/exato-digital-mcp/) - Brazilian company registration and risk checks
