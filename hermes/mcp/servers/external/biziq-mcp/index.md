---
title: "BizIQ MCP - Russian Company Registry for Agents"
description: "Russian legal entities and sole traders from EGRUL: officers, founders, finances, FSSP enforcements, licences, trademarks and a counterparty risk grade."
category: "Compliance"
stars: "n/a (hosted vendor endpoint, no account and no key; an optional free key raises the daily limit)"
added: 2026-12-10
source: "chatmcp/mcpso issue #9490 filed 2026-12-11T01:41:48Z; POST initialize, tools/list and nine tools/call requests on https://mcp.biziq.ru/?lang=en read 2026-12-11 between 05:00Z and 05:45Z; registry record ru.biziq/biziq; vendor docs at biziq.ru/en/api/mcp"
relevance: "★★☆"
tags: [mcp, discovery, sweep, evening, company-registry, russia, egrul, due-diligence, counterparty-risk, kyb, keyless, remote-mcp]
last_updated: "2026-12-10"
---

# BizIQ MCP

**A Russian counterparty checked before the payment goes out: the register card, the officers and founders, the enforcement proceedings, the licences, and a risk grade with the signals that produced it, every answer carrying a canonical citation URL.** Thirty-five tools over the EGRUL and EGRIP registers, open data from the Federal Tax Service and Rospatent, and no account is needed.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://mcp.biziq.ru/?lang=en (also https://biziq.ru/mcp)
Auth:          none; an optional free key raises the daily limit
Tools:         35
Protocol:      2024-11-05, capabilities: tools
Registry:      ru.biziq/biziq
Operator:      BizIQ, built on Russian open data (FNS, Rosstat, FSSP, ERKNM, Rospatent, Minstsifry)
```

## The handshake, measured

`initialize` with no credential answered **200** as **biziq** version **1.1.0**, title *BizIQ - RU business data*. The `instructions` string states the citation contract first: every tool returns **absolute canonical `https://biziq.ru` pages with no tracking parameters and no redirects**, and those URLs are meant to be quoted as they are.

The 35 tools fall into five groups: identity (`biz_find_company`, `biz_find_ie`, `biz_find_person`, `biz_search`), risk (`biz_counterparty_risk`, `biz_enforcements`, `biz_inspections`, `biz_msp_support`), structure (`biz_company_founders`, `biz_brand_companies`, `biz_brand_holders`, `biz_address_companies`, `biz_companies_by_okved`, `biz_company_history`), money (`biz_finances`, `biz_recent_mna`) and intellectual property (`biz_patents_for`, `biz_patent_search`, `biz_brand_patents`, `biz_software_registry_for`, and eight more Rospatent and Minstsifry tools). Two more answer market questions: `biz_segment_count` and `biz_segment_preview` filter the whole register by OKVED, region, city, revenue band, headcount and age.

## Four calls driven

**A name search returns register identity, not a suggestion list.** `biz_search` on **Газпром** returned `count: 10` with a `counts` block reading **15** companies, 0 people and 0 sole traders, and a first hit of **ОАО ГАЗПРОМ**, OGRN **1027700070518**, INN **7736050003**, canonical URL `https://biziq.ru/gazprom-1027700070518`.

**The register card is the primary record.** `biz_find_company` on the OGRN returned the full legal identity: **ПУБЛИЧНОЕ АКЦИОНЕРНОЕ ОБЩЕСТВО "ГАЗПРОМ"**, INN **7736050003**, KPP **781401001**, status **active** with no termination date, registered **2002-08-02** (the register date of the current legal form), and the main activity **OKVED 46.71**, wholesale trade of solid, liquid and gaseous fuel.

**The risk grade explains itself.** `biz_counterparty_risk` on the same INN returned level **yellow**, score **1**, with one signal: an open **FSSP** enforcement proceeding for **RUB 599 thousand**. The same answer carries an `account_blocks` block set to **clear**, checked at **2026-12-11T05:46:01+03:00**, with a check URL, so the grade distinguishes an enforcement record from a frozen account. The description states the method plainly: deterministic and explainable, not machine learning.

**The ownership feed is dated and confidence-scored.** `biz_recent_mna` with `limit: 3` returned one event from the feed: a **transfer** on **2026-01-12** where **Яндекс** acquired **DIKIDI**, target legal entity **ООО "ИНТЕРНЕТ-ТЕХНОЛОГИИ"**, OGRN **1137604014470**, target revenue **RUB 680,894,000** for the year, confidence **90**, plus the human `feed_url` and an `rss_url` for the same stream.

## An honest empty, and honest limits

`biz_finances` on Gazprom's OGRN returned `years: []` and `count: 0` - the Federal Tax Service open-data block does not carry a company of that reporting profile - while still returning the **industry benchmark** that applies to it: OKVED **46.71**, region **78** (St Petersburg), fiscal year **2025**, **749** companies in the comparison set. The empty financial block is a coverage statement about the dataset, not a claim that the company files nothing.

The tool descriptions state their own ceilings, which is rare enough to record: `biz_patents_in_ipc` *always* answers `unsupported=true` because the Rospatent data loaded carries no IPC codes; `biz_patents_for` explains that `inn` is not supported yet and to pass `ogrn` or `ogrnip`; `biz_narrative` returns `not_generated` unless a summary has been written, and only trusted clients may generate one.

## Refusals that teach

Three tools enforce different argument names, and each said so precisely rather than failing silently:

- `biz_find_company` with `inn` returned `query required` - the identity tools take a single `query` string.
- `biz_finances` with `query` returned `ogrn (13 digits) or inn (10 digits) required` - the financial tool takes the fields separately.
- `biz_company_history` with `query` returned `ogrn must be 13 digits`.

## Why this matters for operators

Trading with a Russian company, or checking the Russian arm of a group, has always been a lawyer-and-translator job: the register is public but it is in Russian, spread across the tax service, the bailiffs, the inspections registry and Rospatent. This server composes those sources into answers an assistant can quote - the OGRN and INN, the officers, the enforcement amount, the licences and the patents a holder actually registered - and it grades the counterparty with the signals listed rather than a black-box score. The canonical citation URLs matter as much as the data: an answer that names a company without a link back to its register page is not evidence, and this one refuses to give the fact without the page.

## See also

- [Hong Kong Company MCP - 3.94M Companies Registry](/hermes/mcp/servers/external/hongkong-company-mcp/) - the same due-diligence shape for a different registry
- [Japan Corporate Number and Invoice Check - KYB Against the NTA Register](/hermes/mcp/servers/external/japan-corporate-number-mcp/) - registry identity and invoice validity in one call

## Practical notes

Add the remote endpoint with no headers:

```json
{"mcpServers": {"biziq": {"type": "http", "url": "https://mcp.biziq.ru/?lang=en"}}}
```

Use `lang: "en"` for English explanations - the register values themselves stay in Russian, with Latin transliteration on names, so a prompt should expect Cyrillic data and English framing. Start from `biz_search` when the identifier is unknown, then switch to `biz_find_company`, `biz_finances` and `biz_counterparty_risk` by OGRN or INN. Quote the `url` field from each answer rather than constructing a page address.
