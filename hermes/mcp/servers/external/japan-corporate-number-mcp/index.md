---
title: "Japan Corporate Number and Invoice Check"
description: "Seven keyless tools that verify a Japanese corporate number and a qualified invoice issuer number against the National Tax Agency's published registers."
category: "Finance"
stars: "n/a (hosted, keyless; open source on GitHub)"
added: 2026-12-05
source: "https://houjin.mcp.sugu-kuru.co.jp/mcp probed on 2026-12-05 at 03:25 MST with a keyless initialize, tools/list and four tools/call calls (check-digit validation, a corporate number lookup, a name search and an invoice issuer lookup); registry jp.co.sugu-kuru/mcp-houjin-bangou read the same hour at 1.1.4 through 1.4.0; /.well-known/mcp/server-card.json answered 404; mcpservers.org listing sugukuru-co-ltd/mcp-houjin-bangou"
relevance: "★★★"
tags: [mcp, discovery, sweep, night, japan, corporate-number, invoice, kyb, registry, compliance, remote-mcp]
last_updated: "2026-12-05"
---

# Japan Corporate Number and Invoice Check

**Two Japanese registers in one server: the National Tax Agency's corporate number register, which says who a company is, and its qualified invoice issuer register, which says whether that company's T-number was valid on the date of the invoice. The second one is the question nobody else in this catalog can answer.**

The registries carried here read single countries and read one thing each. Ares reads the Czech register, Black Flag Alert scores England and Wales limited companies on their filings, FileClerk reports UK filing deadlines with the rule behind each one, French Company Enrichment resolves a SIREN or a SIRET, and The Company Atlas covers company registries across eight markets. Japan was the gap, and invoice-issuer status was a gap in every one of them, which matters because since Japan's qualified invoice system began a Japanese buyer can only claim input tax credit on an invoice from a registered issuer.

```
Server type:   Remote, Streamable HTTP, protocol 2025-06-18
Endpoint:      https://houjin.mcp.sugu-kuru.co.jp/mcp
Auth:          none (all seven tools answered keylessly in this pass)
Registry:      jp.co.sugu-kuru/mcp-houjin-bangou, versions 1.1.4 through 1.4.0, newest active
Endpoint:      @sugukuru/mcp-houjin-bangou 1.4.0, matching the newest registry record
Source data:   NTA corporate number bulk data and the qualified invoice issuer publication site
Data as of:    2026-10-30, returned on every response
Capabilities:  tools, resources, prompts and completions; MCP Apps UI cards (vendor statement)
Repository:    github.com/SUGUKURU-CO-LTD/mcp-houjin-bangou (MIT)
```

## The handshake, measured

A keyless `initialize` answers **200** as `@sugukuru/mcp-houjin-bangou` **1.4.0** on protocol **2025-06-18**, declaring `tools`, `resources`, `prompts` and `completions` with `listChanged: false` on each, a website at `sugu-kuru.co.jp/mcp/houjin`, an icon and an instructions string written in Japanese.

A keyless `tools/list` answers **200** with **seven** tools and full JSON Schema inputs, three of them with strict patterns: a corporate number must match `^[0-9]{13}$` and an invoice registration number must match `^T[0-9]{13}$`, so a malformed identifier is refused by schema rather than by a failed lookup.

The registry holds four versions of the same server, **1.1.4**, **1.2.0**, **1.3.0** and **1.4.0**, all active, with the endpoint's own reported version equal to the newest. The npm package `@sugukuru/mcp-houjin-bangou` carries a `DATA_SOURCE_MODE` environment variable whose documented value is `web-api`, which is the mode that queries the NTA's published data live rather than from a downloaded bulk file.

## The seven tools

| Tool | Arguments | What comes back |
|---|---|---|
| `lookup_corporate_by_number` | `corporate_number`, 13 digits | official name, kana, English name and address where published, legal type, registered address, assignment date, last change date and its label, status, close date and successor number, with `data_as_of` |
| `search_corporate_by_name` | `name`, optional prefecture | paged results of up to 20 with number, name, legal type, address and status, canonicalised for old kanji, katakana, Zengin kana abbreviations and registered Latin names |
| `lookup_invoice_issuer` | `registration_number` as `T` plus 13 digits, optional `reference_date` | publication facts: status, registration date, cancellation or expiry date, the full registration period history, and the published name, address and domestic or overseas classification |
| `verify_counterparty` | name, address, corporate number, T-number, reference date | one-shot check that returns the official name, registered address, whether the entity is active, closed or merged into a successor, and invoice-issuer status on the reference date |
| `enrich_corporate_batch` | `items`, 1 to 20 names or numbers | official name, kana, English name, postcode, address, legal type, dates and successor number per row |
| `validate_corporate_number` | `corporate_number` | offline format and modulus-9 check-digit validation, with an explicit note that it does not confirm the company exists |
| `normalize_company_name` | `raw_name` | local normalisation of full-width and half-width characters, the position of the (株) and 株式会社 forms, old kanji variants, Zengin half-width kana and punctuation |

## What was driven

**Check digit.** `validate_corporate_number` on **9340001026142** returned `is_valid_format: true` and `is_valid_check_digit: true`, computed offline.

**A corporate record.** `lookup_corporate_by_number` on the same number returned **スグクル株式会社**, registered address **鹿児島県霧島市国分中央１丁目２－３２ポーラビル３階**, postcode **8994332**, assigned **2023-12-15**, last change **2026-07-27** labelled as a change of domestic address, status **active**, published **data_as_of 2026-10-30**, with the NTA as the stated source and the vendor's processing named in the same field.

**A name search.** `search_corporate_by_name` on **Apple Japan** returned exactly **1** record: **3011103003992**, legal type **合同会社**, address **東京都港区六本木６丁目１０番１号六本木ヒルズ**, last update **2020-09-09**. One result for a name that a naive search would expect to return several is the useful detail: the register holds the legal entity, and a brand's other Japanese entities carry their own numbers.

**The invoice register, including the refusal.** `lookup_invoice_issuer` on a well-formed but invented number, **T1234567890123**, returned `status: not_found` with the caveat written into the response: an absence from the published data is not proof of non-registration, because a recent registration may not yet have been published. The same response carries the vendor's own boundary, that the tool confirms published facts and does not make the tax judgement reserved to a licensed tax accountant under 税理士法第2条.

## Why it earns an entry

Because it answers a compliance question at a date. `lookup_invoice_issuer` takes a `reference_date` and returns the registration history as periods, so an agent can ask whether a supplier's T-number was valid when the invoice was issued rather than whether it is valid today, which is the difference between a defensible filing and a guess. `verify_counterparty` folds the two registers into one call and returns the successor number when a company has been merged away, so a stale vendor master record surfaces as a merger rather than as a missing company. The batch tool caps at **20** and is deliberately limited to the corporate number register, excluding T-numbers, which is the right boundary for a name-matching surface.

## Limits recorded

- **The data is dated.** Every response carries `data_as_of: 2026-10-30`, so a registration made in the last month may be absent from the invoice register and a very recent address change may not appear.
- **Absence is not proof.** `not_found` on the invoice register means the number is not in the published set on that data date, not that the issuer is unregistered. The server says so in its own response and the guide does not upgrade it.
- **Batch is register-only.** `enrich_corporate_batch` takes names or corporate numbers, not T-numbers, and 20 items at a time.
- **Search behaviour differs by host.** The hosted search treats one and two character queries as prefix matches and three or more as substring matches, which the tool description states explicitly because it differs from the local NTA Web-API variant.
- **No server card.** `/.well-known/mcp/server-card.json` answered **404**, so the contract is read from the handshake and the tool schemas rather than from a card. The registry record carries the same identity, so nothing is missing that a client needs.
- **No credential was required in this pass and no paid tier was published on the endpoint.** Pricing beyond keyless access was not established here; if a tier exists, it was not visible on the surface that answered.
- **Japanese is the primary language.** Tool descriptions and most responses are bilingual, but the authoritative fields are Japanese: a client that renders only English may drop the address or the change label.

## Connect it

```
claude mcp add --transport http houjin-bangou https://houjin.mcp.sugu-kuru.co.jp/mcp
```

Or in a JSON client:

```json
{
  "mcpServers": {
    "houjin-bangou": {
      "type": "http",
      "url": "https://houjin.mcp.sugu-kuru.co.jp/mcp"
    }
  }
}
```

The hosted endpoint took no credential on any of the seven tools in this pass. The repository also ships a local package with a `DATA_SOURCE_MODE` switch for teams that would rather read a downloaded NTA bulk file than query the publication site.

**See also:** [French Company Enrichment MCP - SIREN and SIRET in One Call](/hermes/mcp/servers/external/french-company-enrichment-mcp/), [The Company Atlas MCP - Trade Data and Company Registries](/hermes/mcp/servers/external/company-atlas-mcp/), [FileClerk MCP - UK Filing Deadlines](/hermes/mcp/servers/external/fileclerk-mcp/)
