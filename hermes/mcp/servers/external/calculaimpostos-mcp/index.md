---
title: "Calcula Impostos MCP - Brazil's 2027 Tax Reform Priced"
description: "Thirteen keyless tools over Brazil's IBS and CBS reform, with cClassTrib, NCM and NBS tables from the Receita Federal calculator and regime comparisons."
category: "Finance & Accounting"
stars: "n/a (hosted; free, no account)"
added: 2026-12-11
source: "chatmcp/mcpso filing #9542; POST initialize, tools/list and eleven tools/call requests on https://calculaimpostos.com.br/mcp read 2026-12-11 at 17:01Z"
relevance: "★★☆"
tags: [mcp, discovery, sweep, midday, finance, tax, brazil, ibs, cbs, lc214, keyless, remote-mcp]
last_updated: "2026-12-11"
---

# Calcula Impostos MCP

**Brazil replaces five consumption taxes with two in 2027, and the rate for the first of them was signed into law on 10 December 2026.** An assistant asked "what will my tax be under the reform" has no way to answer from memory: the tables are the Receita Federal's own calculator base, the rate moved this week, and the answer depends on a classification code most business owners have never heard of. This server answers with the code, the statute and the arithmetic, without an account.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://calculaimpostos.com.br/mcp
Auth:          none (keyless)
Tools:         13
Protocol:      2025-06-18
Server:        calcula-impostos 1.2.0
Data source:   Base da Calculadora de Tributos da Receita Federal, V0059 of 2026-09-30 (MIT)
Language:      Portuguese
```

## The handshake, measured

`initialize` answered **200** with no credential of any kind, as **calcula-impostos 1.2.0** on protocol **2025-06-18**, declaring `tools` and `resources`. The instructions are written for the model rather than the human: the tool names are in Portuguese, every simulation is declared an estimate with its premises stated in the result, and one paragraph pins the reference CBS rate with its resolution number so the model cannot invent a different one.

`tools/list` returned **13** tools.

| Tool | What it does |
|---|---|
| `aliquota_cbs_2027` | The current CBS reference rate for 2027, the TCU calculation behind it, the Senate resolution that fixed it, and the other published scenarios |
| `consultar_cclasstrib` | One IBS/CBS classification code: CST, treatment, reduction, buyer credit, documents, accepted NCMs and the statute article |
| `buscar_cclasstrib` | Codes by description or by three-digit CST |
| `consultar_cst` | What a tax situation code means and which cClassTrib codes begin with it |
| `ibs_cbs_nfse_por_item` | For one LC 116 service item: the accepted NBS codes with their operation indicator, CST and cClassTrib |
| `calcular_ibs_cbs_item` | IBS and CBS for one line, by the official calculator's own arithmetic |
| `simular_reforma` | Year-by-year consumption tax for a Lucro Presumido or Lucro Real company |
| `simples_por_dentro_ou_por_fora` | IBS and CBS inside the DAS against the regular regime, for 2027 |
| `comparar_regimes` | The same company in Simples, Lucro Presumido and Lucro Real, month by month |
| `consultar_nbs` | One NBS service code: official description, correlated LC 116 items, operation indicator |
| `consultar_ncm` | Whether a product NCM has zero rate, a reduction or the selective tax under LC 214/2025 |
| `calcular_simples_nacional` | The monthly DAS, effective rate, bracket and per-tax split |
| `simular_split_payment` | Automatic IBS and CBS withholding at payment, 2027 to 2033 |

## Six calls driven

**A rate that changed this week.** `aliquota_cbs_2027` answered with `referencia_vigente: 10.5`, `referencia_calculada_pelo_tcu: 11.3` (exact **11.3468**, process **TC 006.529/2026-7**, calculation dated **2026-10-28**), and a `fixada_pelo_senado` block: **Resolução nº 61, de 2026**, from **PRS 76/2026**, approved **2026-12-09**, signed **2026-12-10**, published **DOU 11/12/2026**, public-purchases reducer **39.7 percent**. It also separates what is charged from what is referenced: `cbs_cobrada_2027_e_2028: 10.4` with `ibs_de_teste_2027_e_2028: 0.1`. Four scenarios are returned side by side, including the fallback the law uses as a trigger (**8.8 + 17.7**).

**A zero rate with its statute.** `consultar_cclasstrib` on **200003** returned *Vendas de produtos destinados à alimentação humana (Anexo I)*, CST **200**, treatment *Alíquota zero*, reduction **100 percent** on CBS, IBS-UF and IBS-Municipal, the documents it belongs on (NF-e model 55, NFC-e model 65, Duimp model 96), **91** accepted NCMs, and **Art. 125** of LC 214 quoted in full. `buscar_cclasstrib` for `educação` returned **4** codes: **200025** (Prouni, zero CBS and 60 percent IBS), **200028** and **200041** (60 percent reduction), and **410007** (immunity).

**The arithmetic proves the classification.** `calcular_ibs_cbs_item` with a base of **10,000.00** on code **200003**, CBS at **0.104** and both IBS rates at **0**, returned `total_ibs_cbs: 0` with `aliquotaEfetiva: 0` on each tax, and named the method: the Receita Federal calculator's arithmetic, eight decimal places, banker's rounding.

**A product that gets nothing.** `consultar_ncm` on **84713012** (portable computers of chapter 84) returned `tratamento: tributacao_integral`, CST **000**, cClassTrib **000001**, and the sentence that matters: the NCM is not in the reduced, zero or selective-tax annexes of LC 214/2025, so full taxation applies unless an immunity, an export or a specific regime does.

**The question every Simples company will ask.** `simples_por_dentro_ou_por_fora` for Anexo III at **R$ 50,000** a month with **60 percent** of sales to companies returned `melhor: por-dentro` on hard numbers: inside the DAS, **R$ 5,280.00** with **R$ 44,720.00** left; outside, DAS **R$ 3,986.66** plus IBS/CBS **R$ 4,753.57** with **R$ 41,285.46** left. The break-even is **97.81 percent** of B2B sales, and the tool returned the decision windows with it (regular option **2026-09-01 to 2026-10-30**, Simples option to **2026-10-15**, cancellation to **2026-12-20**, next window March 2027), under Resolução CGSN **194/2026** and **196/2026**, plus the MEI ceiling of **R$ 110,000** for 2027 from LC 238/2026.

**Three regimes on one P&L.** `comparar_regimes` for services at **R$ 100,000** a month returned Simples **R$ 13,030.00** (13.03 percent), Lucro Presumido **R$ 22,049.38** (22.05 percent) in 2027, and Lucro Real at **R$ 23,702.60** in 2026, with `mais_barato` answering *simples* in 2026, 2027 and 2033, and the client-credit figure per R$ 100 falling from **9.25** to **2.16** inside the DAS.

**One honest empty.** `buscar_cclasstrib` with `cesta básica` returned `total: 0`. The term is in the prose of the statute but not in the code descriptions, so the search is literal: a model that paraphrases a legal phrase gets an empty list instead of a guess.

## Why this matters for operators

- **The rate is dated, and the tool dates it.** A model answering from training data would quote a rate that was superseded on 10 December 2026. This one returns the resolution number, the sign-off date and the publication date with the number.
- **Classification is the whole game, and the code is the answer.** The difference between zero and full tax is a cClassTrib code, so the useful output is "your product is 200003, Article 125, 91 accepted NCMs" and not "food may be exempt".
- **The arithmetic can be reproduced.** `calcular_ibs_cbs_item` states its method and returns the effective rate per tax, which is what an accountant needs to check the answer instead of trusting it.
- **The regime question is priced, not argued.** Two regimes across three years, plus the break-even percentage, is the shape of a decision a business owner can act on.

## Limits recorded

- **Estimates with declared premises.** The instructions say every simulation is an estimate whose premises are in the result and must not be presented as an official calculation; the figures above are the tool's output, not a tax filing.
- **Rates are inputs where they matter.** `calcular_ibs_cbs_item` used the rates I passed (**0.104** CBS, zero IBS), and returns `aliquotas_usadas: informadas na chamada`, so a stale rate in the prompt produces a wrong amount.
- **Portuguese only.** All thirteen tool names, descriptions and outputs are in Portuguese; there is no English surface and no language parameter.
- **Search is literal.** The `cesta básica` empty shows a description-level substring match; the full table is at the site, and a code lookup by number always works.
- **Not driven:** `consultar_cst`, `consultar_nbs`, `ibs_cbs_nfse_por_item`, `simular_reforma`, `calcular_simples_nacional`, `simular_split_payment`, and the `resources` surface, so their output shapes are quoted from the tool list and not from a call.
- **No persistence field.** Calls return data and nothing else; nothing in the responses claims a stored document, and nothing proves the absence either.
