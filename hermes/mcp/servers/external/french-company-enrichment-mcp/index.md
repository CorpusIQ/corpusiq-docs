---
title: "French Company Enrichment MCP - SIREN to VAT in One Call"
description: "Three tools that turn a French domain, SIREN or SIRET into legal identity, financials, officers, LEI and VAT, with a free identifier check and a metered call."
category: "Data & Analytics"
stars: "n/a (hosted; keyless discovery, 0.05 USDC per enrichment)"
added: 2026-12-03
source: "The mcpservers.org twelve-sitemap capture written 2026-12-03 at 10:04Z; keyless initialize, a three-tool tools/list, two free validate_identifier calls and one refused enrich_company call on https://fr-company-enrichment-mcp.apiforge.workers.dev/mcp; the get_api_info manifest and its x402 v2 payment terms; the official MCP registry record io.github.corsair96/fr-company-enrichment 1.0.0; and the endpoint /health"
relevance: "★★★"
tags: [mcp, discovery, sweep, night, france, company-data, siren, siret, enrichment, x402, kyc]
last_updated: "2026-12-03"
---

# French Company Enrichment MCP

**France publishes one of the deepest company registers in Europe, and an agent has had no clean way to read it. This server takes a business domain, a nine digit SIREN or a fourteen digit SIRET and returns the legal identity, the address, the NAF activity, the financials, the officers, the LEI and the VAT number in one answer.**

It is the first French company-registry server in this catalog. The catalog holds UK Companies House, US federal contracting, and several US company-data vendors; the French register, which carries officers, financials and the LEI-VAT pair together, had no entry until this one.

```
Server type:   remote Streamable HTTP, 3 tools, keyless initialize
Endpoint:      https://fr-company-enrichment-mcp.apiforge.workers.dev/mcp
Auth:          none to connect; enrich_company is metered
Deposit:       x402 v2, 0.05 USDC on Base (eip155:8453), per enrichment call
Health:        /health answers 200, status ok, version 1.0.0
Registry:      io.github.corsair96/fr-company-enrichment 1.0.0 (isLatest)
Vendor:        apiforge workers.dev deployment, manifest base https://fr-company-enrichment.apiforge.workers.dev
```

## What answered without a credential

A keyless `initialize` returned **200** naming `fr-company-enrichment` version **1.0.0** on protocol **2025-06-18**, and issued a session id. A keyless `tools/list` returned **200** with **3 tools**: `enrich_company`, `get_api_info` and `validate_identifier`.

The server's own `instructions` string states the economics before anything is called: use `enrich_company` with exactly one of `domain`, `siren` or `siret`; the API is paid in USDC on Base via x402 v2; the first call returns a payment challenge, pay it with an x402 client, then call again with `payment_signature` set to the client's PAYMENT-SIGNATURE value; `validate_identifier` is free; `get_api_info` returns the price, network, asset, payTo address and links.

## The calls, driven

**`validate_identifier` with SIREN 383474814** returned `valid: true, kind: siren`. **`validate_identifier` with the domain string `https://www.airbus.com/contact`** normalised it to `airbus.com` and returned `valid: true, kind: domain`. **`validate_identifier` with `192.168.1.1`** returned `valid: false, error: invalid_input` and the reason in the payload: a domain must be a public domain name, and IP addresses and internal hosts are rejected.

That free call is the right first move for an agent: it settles the identifier shape before money is involved, and it refuses the two inputs that would otherwise be wasted calls.

**`get_api_info`** returned the health block (`status: ok`, `version: 1.0.0`) and the full x402 manifest. Two resources are metered, one keyed on `domain` and one on `siren`, and both accept the same terms:

```
scheme:            exact
network:           eip155:8453  (Base)
amount:            50000        (0.05 USDC, six decimals)
asset:             0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913  (USD Coin)
payTo:             0x5C153d500a2b781fc235cc2Bd91F148b16957166
maxTimeoutSeconds: 60
paymentFlow:       upfront
```

**`enrich_company` with `domain: airbus.com` and no payment** returned `isError` with a readable 402 in the content block and the same requirements in `structuredContent`: payment required, 0.05 USDC on Base, the asset and payTo address, and the instruction to pay with an x402 v2 client and retry with `payment_signature`. The challenge also carries a `bazaar` extension with a worked example of the response, including a SIREN value, which is how the payload shape is documented without a paid call.

The description on the registry record names the fields the answer carries: legal identity, address, activity, financials, officers, LEI and VAT. Nothing in this pass paid for a response, so no field beyond that description is claimed.

## Limits, measured

- **It is metered per call, and only in USDC on Base.** There is no free tier for `enrich_company`, no API-key alternative in the manifest, and no batch call. An agent that needs a hundred companies needs a hundred payments of 0.05 USDC, which is 5 USD, and an x402 client to make them.
- **Two example SIRENs are in play.** The tool schema uses 383474814 as its example SIREN, and the manifest's own example URL uses 552081317 and labels it Airbus. Both are quoted as the vendor serves them; the enrichment response would settle which is which, and it was not bought.
- **The deployment is a workers.dev host.** That is infrastructure, not a judgement: the health route, the manifest and all three tools answered on it, and the manifest names `https://fr-company-enrichment.apiforge.workers.dev` as the MCP server.
- **`dev.corsair/mcp` is a different product.** The registry returns it under the same search term, a connected-apps assistant at mcp.corsair.dev. Crossref on the word `corsair` alone conflates the two.

## Where it sits

Company enrichment is the core of a business-answer product, and France is the register that gives officers, accounts and the LEI-VAT pair in one read. The practical pairing is with the UK entry already in the tree: FileClerk for the Companies House register, this server for the French one, and a cross-source question that needs both.

Pay-per-call at 0.05 USD is a fair price for a single counterparty check and a poor one for a data pipeline; the entry is catalogued on that distinction.

## See also

- [FileClerk MCP - UK Company Deadlines and Filed Figures](/hermes/mcp/servers/external/fileclerk-mcp/) - the UK register, with a basis on every deadline
- [Royalty Clerk MCP - Texas Wells and Late-Interest Rules](/hermes/mcp/servers/external/royalty-clerk-mcp/) - US public records, driven keyless
- [External MCP Server Catalog](/hermes/mcp/servers/external/) - the full tree
