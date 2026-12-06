---
title: "Fakten.io - European Data and a Claim Firewall for Agents"
description: "Hosted MCP over official European statistics with licence-gated evidence: catalogue search and German macro data keyless, claim audits need a key."
category: "Research"
stars: "n/a (hosted vendor endpoint; keyless data tier, key needed for claim audits)"
added: 2026-12-06
source: "the chatmcp/mcpso submission #9017 filed 2026-12-06T13:05:10Z; POST initialize, tools/list and tools/call on https://fakten.io/api/mcp/v1/b2b read at 10:2x MST; https://fakten.io/developers and https://fakten.io/.well-known/mcp/server.json named in the filing; the official registry entry io.fakten/official-data-mcp stated by the vendor as not yet published"
relevance: "★★★"
tags: [mcp, discovery, sweep, midday, statistics, europe, germany, fact-checking, claim-verification, official-data, oecd, ilostat, provenance, sanctions, remote-mcp, research]
last_updated: "2026-12-06"
---

# Fakten.io

**A statistics service and a claim checker on one endpoint. The statistics half answers from named official sources with the licence, the period and the transformation carried in the answer, and it refuses to serve a dataset that has no commercial release. The claim half takes a sentence or a document and returns an audit against those same sources - and that half is behind a key.**

The catalog carries verifiable-government-data surfaces ([Truth Bear GAUGE](/hermes/mcp/servers/external/truth-bear-gauge/), [Atlas Verified](/hermes/mcp/servers/external/atlas-verified-mcp/)) and official-statistics connectors for other regions. Fakten's difference is the licence firewall: the directory answers with `commercial_clean` and `zdr_enforced` on every payload, and an indicator without a commercial release is blocked rather than quietly served.

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://fakten.io/api/mcp/v1/b2b
Auth:          OAuth 2.1 with PKCE S256 and dynamic client registration, scope mcp:b2b (for the keyed tools)
Keyless tier:  catalogue search, official statistics, public-records lookup
Tools:         7 declared
Languages:     German and English queries
```

## The handshake, measured

`POST https://fakten.io/api/mcp/v1/b2b` with a JSON-RPC `initialize` and no credential answered **200** as `fakten-io-eu-b2b` version **1.0.0** on protocol **2025-06-18**, with `capabilities.tools.listChanged: false` and an instructions string that is itself a usage rule: use official European data for business research, search the catalogue before querying statistics, and preserve evidence hashes, units and source periods when reporting results.

`tools/list` answered **200** with **7** tools and no session id: `search_catalog`, `query_official_stats`, `search_public_records`, `verify_claim`, `audit_document`, `get_audit_job` and `geo_location_profile`.

## What the keyless tier answered

`search_catalog` on "unemployment rate Germany" returned the catalogue's own match structure - an `ilostat` protocol dataset at tier 3 plus OECD, Eurostat and national series, each with `indicator`, `label`, `unit`, `territory_level`, `dataset_id` and `license_spdx` - through a local FTS5 concierge, with `execution_mode: deterministic-de`, `commercial_clean: true` and `zdr_enforced: true` in the payload.

`query_official_stats` with `indicator: oecd_unemployment_rate_pct` returned Germany at **3.82 percent for 2025**, `estimated: false`, with a provenance block naming the source institution (OECD Data Explorer, Infra-Annual Labour Statistics, SDMX DSD_LFS), the dataset id `oecd_macro_annual`, the source URL, the licence `CC-BY-4.0` with its URL, an attribution string and a `changes_made` note. The harmonised OECD figure is lower than the national rate Germany publishes, which is a definition difference the payload does not hide: the indicator is labelled "Harmonisierte Arbeitslosenquote 15+ (OECD / ILO)".

`query_official_stats` in protocol mode with `indicator: ilostat:DF_UNE_TUNE_SEX_AGE_NB` returned three observations for DEU - **1,307.972 (2023), 1,490.605 (2024), 1,692.074 (2025)** - each carrying the full dimension set (`REF_AREA`, `FREQ`, `MEASURE: UNE_TUNE_NB`, `SEX: SEX_T`, `AGE: AGE_YTHADULT_YGE15`, `TIME_PERIOD`) and an `applied_defaults` block that names the keyless preview. The unit label is not in the payload, so the numbers are reported as the measure returns them.

## Where the licence firewall sits

A call to `query_official_stats` with a fuzzy indicator name (`unemployment`) did not fall back to a search. It answered HTTP **403** carrying `isError: true` and `LICENSE_FIREWALL_BLOCKED` with the message "Der Indikator hat keine kommerzielle Freigabe", `commercial_clean: false`, `shouldRetry: false` and `isAuthenticated: false`. So an uncovered indicator is refused at the tool boundary, and the refusal names the reason rather than returning an empty result. That is the behaviour an operator wants from a data layer they will quote in a report, and it is the reason this entry is filed under Research rather than under reporting.

## What needs a key

Three tools refused keylessly with `UNAUTHORIZED` and the message "Gültiger API-Schlüssel erforderlich" plus `infoUrl: https://fakten.io/auth.md`: `verify_claim`, `audit_document` and `geo_location_profile`. `get_audit_job` reads jobs "submitted by the same account", so it is account-bound by design. In practice the layer's headline product - auditing a sentence or a document against official sources and returning `official_value`, `official_period` and the indicator behind the verdict - is the part that requires a credential. The vendor's filing says the same thing: catalogue search and national German macro data work without a key, the rest does not.

## A defect recorded

`search_public_records` with `domain: sap.com` and `query: sanctions` returned `isError: null`, `structuredContent: null` and an empty text content block. A successful JSON-RPC envelope with no payload is neither a result nor a refusal, and a client cannot tell it apart from "nothing found". The tool is declared to resolve company filings with `corporate_facts` and to screen six sanctions lists, so the empty body is recorded as a defect until a keyed call shows the intended shape.

### What can you actually ask it?

Two things today. Ask for an official number - an unemployment rate, a VAT rate, a renewable build-out series - and the answer carries its source, period, licence and transformation. Or ask the catalogue what exists for a topic, and use the indicator ids it returns to make the next query. The claim-audit questions the product is built around are the questions the key unlocks.

## Connect it

```json
{
  "mcpServers": {
    "fakten": {
      "type": "http",
      "url": "https://fakten.io/api/mcp/v1/b2b"
    }
  }
}
```

Add the OAuth grant when you need the audit tools. The vendor documents the key path at `https://fakten.io/auth.md`, publishes pricing at `/preise` and states its registry entry as not yet published. Two limits worth knowing before wiring it into a reporting loop: the keyless preview is a preview by the server's own naming, and an indicator outside the commercial set will refuse rather than degrade.
