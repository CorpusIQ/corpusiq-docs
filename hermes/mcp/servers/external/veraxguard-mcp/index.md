---
title: "VeraxGuard - Official Company Registry for Agents"
description: "First company-registry surface here: two tools over French INSEE Sirene and INPI RNE records, discovery open, execution behind an X-API-Key."
category: "Business Data"
stars: "n/a (hosted vendor endpoint, key requested by email)"
added: 2026-12-06
source: "the chatmcp/mcpso submission #9036 filed 2026-12-06T17:34:03Z; POST initialize, tools/list and tools/call on https://api.veraxguard.com/mcp read 2026-12-06 at 18:02Z; the REST surface probed at https://api.veraxguard.com/v1/companies/search; the record shape, error table and licence from the vendor page at https://api.veraxguard.com/; the official registry entry com.veraxguard.api/company-registry read the same hour"
relevance: "★★★"
tags: [mcp, discovery, sweep, supplement, company-registry, kyb, company-verification, due-diligence, france, sirene, inpi, official-data, compliance, remote-mcp]
last_updated: "2026-12-06"
---

# VeraxGuard

**One company, one record, from the official French registries. Ask by name or by SIREN and get back whether the firm exists, whether it is active, closed or insolvent, its legal form, incorporation date, registered address and industry code, with the source registry, the licence and the fetch time attached.**

This is the first company-registry surface in this catalog. The vendor-registry and compliance entries here cover sanctions screening, filings and corporate facts inside other products; none of them is a direct read of a national business register under its own record format. For an operator doing supplier checks, KYB, invoicing or partner diligence, that is a distinct job: one authoritative record about one legal entity, with the provenance to quote.

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://api.veraxguard.com/mcp
Auth:          X-API-Key header or Authorization: Bearer, key by email request
Discovery:     initialize and tools/list answer without a key
Execution:     401 on every tools/call without a key
Coverage:      France (INSEE Sirene / INPI RNE), more countries stated as coming
```

## The handshake, measured

`POST https://api.veraxguard.com/mcp` with a JSON-RPC `initialize` and no credential answered **200** over `application/json` as `veraxguard` version **0.2.0**, `capabilities.tools.listChanged: true`, no instructions string and no session id. `tools/list` answered **200** with **2** tools, both carrying complete input schemas:

| Tool | Arguments | Notes |
|---|---|---|
| `search_companies` | `country` enum `["FR"]`, `query` minimum 2 characters, `limit` 1 to 25 default 5 | find by company name or part of it |
| `get_company` | `country` enum `["FR"]`, `registry_number` | one company by its registry number, the 9-digit SIREN, spaces allowed |

The enum is worth reading literally: the only accepted country is `FR`, which matches the filing's own statement that more European registries are being added. A client that sends `DE` or `GB` will be refused at the schema rather than served a partial record.

## Where execution stops

`tools/call` on `search_companies` with `query: "Renault"` and no credential answered HTTP **401** with a JSON-RPC error body: `{"error": "invalid_api_key", "message": "Send your key as Authorization: Bearer *** Get one at https://api.veraxguard.com"}`. The REST twin behaves the same way with different words: `GET /v1/companies/search?q=michelin&country=FR` answered **401** and `{"error": "invalid_api_key", "message": "Send a valid key in the x-api-key header."}`.

Two things follow. The gate is a key rather than an OAuth handshake - there is no `WWW-Authenticate` header and no protected-resource document to discover, so an agent cannot bootstrap the credential by itself and a human has to place it. And the two surfaces name two different headers (`Authorization: Bearer` on MCP, `x-api-key` on REST) for the same key, which the vendor's own docs and registry entry also do, so pin the header to the surface you are calling.

## The record shape

The vendor's own documented response for Michelin, quoted as the vendor's example rather than as a measurement of mine, carries the field set a diligence workflow needs:

```
id: FR:855200887
registry_number: 855200887, type SIREN
name: COMPAGNIE GENERALE DES ETABLISSEMENTS MICHELIN
other_names: ["CGEM"]
status: active, status_raw: "A"
legal_form: 5308, "Société en commandite par actions (SCA, partnership limited by shares)"
is_sole_trader: false
incorporated_on: 1955-01-01, closed_on: null
registered_address: lines, postal_code, city, region, country
industry: NAF_REV2, codes ["77.40Z"]
source: registry "INSEE Sirene / INPI RNE via API Recherche d'entreprises",
        licence "Licence Ouverte / Etalab 2.0", url, retrieved_at
```

Two details in that shape are the reason to use it rather than a web search. `status` is normalised to one of `active`, `closed`, `insolvent` or `unknown` whatever the country, while the registry's own value survives in `status_raw`, so a downstream rule can branch on four values instead of on per-country codes. And `source` carries the registry name, the licence (`Licence Ouverte / Etalab 2.0`), a URL and a `retrieved_at` timestamp, which is what makes a record quotable in a report. The REST errors the vendor documents are equally concrete: 400 for an unsupported country or a query under two characters, 401 for a missing or wrong key, 404 when no company has that number, with French SIRENs check-digit validated first, and 502 when the official registry does not answer.

## Getting a key, and what it costs

There is no self-serve signup and no published price. The vendor page ends with an instruction to email `ekayan@veraxguard.com` with a line about the intended use, and the registry entry lists the same site as the place to request one. So the honest entry is: free tier unknown, pricing unknown, key by request. The vendor's filing claims a free tier is not required for listing tools and says nothing about call pricing, so no figure is quoted here.

The official registry record was published **2026-12-06T17:20:56Z** as `com.veraxguard.api/company-registry` version **0.2.0**, `isLatest: true`, with one streamable-http remote at `https://api.veraxguard.com/mcp` and the `X-API-Key` header marked required and secret. A 0.2.0 version on the day of listing is worth noting for anyone wiring it into production: the schema may still move.

### What can you actually ask it?

"Does this supplier exist and is it still trading", "what is this company's legal form and incorporation date", "give me the registered address and NAF code for this SIREN", "check the five French companies in this invoice batch against the official register". That is a due-diligence and KYB loop, and it is the sort of question where a cached web page is not good enough: the record names the register, the licence and the time it was fetched. What it will not do: cover a country other than France today, search by address or by officer, return financial statements, or answer anything at all without a key placed by a human.

## Connect it

```json
{
  "mcpServers": {
    "veraxguard": {
      "type": "http",
      "url": "https://api.veraxguard.com/mcp",
      "headers": {
        "X-API-Key": "YOUR_API_KEY"
      }
    }
  }
}
```

The REST form takes the same key: `GET https://api.veraxguard.com/v1/companies/FR/855200887` with `x-api-key`. Because the key cannot be discovered through OAuth, plan for it as a configured secret per deployment rather than a per-user sign-in.
