---
title: "corpdex MCP - Supplier Checks Across 14 Registers"
description: "Verify a supplier in 14 national registers, GLEIF and EU VIES in one call: register status, insolvency, sanctions and a pass or warn verdict."
category: "Compliance"
stars: "n/a (free public registers, no key except UK Companies House)"
added: 2026-12-09
source: "chatmcp/mcpso issue #9308 filed 2026-12-09T07:54:51Z; npm corpdex 0.2.0 driven over stdio JSON-RPC on 2026-12-09 between 10:06Z and 10:07Z; registry io.github.b33nthere/corpdex read through registry.modelcontextprotocol.io; ARES, INSEE and GLEIF payloads quoted from the tool responses"
relevance: "★★★"
tags: [mcp, discovery, sweep, night, company-registry, kyb, supplier-due-diligence, vies, gleif, sanctions, insolvency, keyless, stdio]
last_updated: "2026-12-09"
---

# corpdex MCP

**One call answers the question a purchase order asks: does this supplier exist in the official register, is it still alive, is the name on the invoice the name on the register, and is it on a sanctions list.** Fourteen national registers, the worldwide LEI register and EU VAT validation sit behind seven tools, all on free public data with no account and no API key.

```text
Server type:   Local, stdio
Install:       npx -y corpdex mcp
Package:       corpdex 0.2.0 on npm (MIT)
Registry:      io.github.b33nthere/corpdex
Tools:         7
Protocol:      2025-06-18
Registers:     CH CZ EE FI FR GB IL LT LV NO PL RO SK TW, plus GLEIF LEI and EU VIES
Cost:          none; the UK register needs a free Companies House API key
```

## The handshake, measured

`initialize` with no credential answered as **corpdex** version **0.2.0** on protocol **2025-06-18**, declaring the tools capability. `tools/list` returned **7** tools, and every one of them reads a public register rather than a vendor database.

| Tool | What it does |
|---|---|
| `verify_company` | The whole supplier check in one call: register, status, insolvency, name match, VAT, sanctions, LEI, and a `verdict` |
| `lookup_company` | Full record for one national identifier: legal form, address, registration date, dissolution date, source URL |
| `search_companies` | Name search inside one register, returning ids to feed `lookup_company` |
| `lookup_companies` | Up to **50** companies in one call, across countries, with per-item failures |
| `check_vat` | EU VAT validation through VIES, returning the registered name and address |
| `lookup_lei` | Legal Entity Identifier lookup, or a name search across the GLEIF register |
| `list_countries` | The country, register, identifier type and whether an API key is needed |

`list_countries` returned the fourteen registers with their own identifier vocabulary: **UID** in Switzerland, **IČO** in Czechia and Slovakia, **Registrikood** in Estonia, **Y-tunnus** in Finland, **SIREN** in France, **Company number** in the UK (**the only one marked as needing a key**), **מספר חברה** in Israel, **Juridinio asmens kodas** in Lithuania, **Reģistrācijas numurs** in Latvia, **Organisasjonsnummer** in Norway, **KRS** in Poland, **CUI** in Romania and **統一編號** in Taiwan.

## Four calls driven

**A real supplier passes six checks and warns on the seventh for an honest reason.** `verify_company` on Czechia `26168685` returned `verdict: warn`, with `register` pass (*"Found in ARES"*), `status` pass (*"The company is active"*), `insolvency` pass (*"No ongoing insolvency proceedings in the Czech insolvency register (ISIR)"*), `name` pass, `vat` pass (*"VIES confirms CZ26168685 is a valid VAT number"*), `lei` pass (**LEI 3157008DY7NRFD22D743**, *ISSUED*), and `sanctions` warn: *"Not on the UN, OFAC sanctions lists (10,411 entities checked) (EU couldn't be downloaded)"*. The company block carried **Seznam.cz, a.s.**, legal form *Akciová společnost*, the Radlická 3294/10 address in Praha 5, registered **2000-04-05**, and the ARES source URL.

**A name that is close but wrong is a warn, not a pass.** The same identifier submitted with the name `Seznam s.r.o.` returned `name: warn` and *"The name is similar but not the same. Register: "Seznam.cz, a.s.""* That is the exact failure that lets an invoice be paid to the wrong legal entity while the registration number looks right.

**A dissolved company is reported as dissolved.** `lookup_company` on France `SIREN 552100554` returned **PEUGEOT SA**, legal form *SA à directoire (s.a.i.)*, registered **1955-01-01**, `status: inactive`, and `dissolvedOn: 2021-01-16`, with the INSEE annuaire-entreprises URL as the source. A supplier that stopped trading five years ago cannot come back as an active vendor through this tool.

**A malformed identifier is refused with the expected form.** `verify_company` on Czechia `99999999` returned `invalid-id`: *"This identifier isn't valid for this country. Expected IČO, e.g. 12345679."* The validation happens before any register call, so a typo costs nothing.

## Why this matters for operators

Supplier due diligence usually happens in a browser tab, one country at a time, or through a KYB vendor priced per check. This is the same evidence returned to the agent that is writing the purchase order.

- **The verdict is the product.** Seven checks collapse to `pass`, `warn` or `fail`, and each check carries the sentence that explains itself, so a `warn` is actionable rather than ambiguous.
- **Coverage crosses borders.** A Czech vendor, a Norwegian supplier and a Taiwanese manufacturer are one tool call each, and `lookup_companies` batches fifty.
- **The sanctions check is the one that matters legally.** 10,411 entities were screened in the driven call, and the tool reports which lists it could and could not reach instead of silently omitting one.
- **Free public data, no account.** No key is needed for thirteen of the fourteen registers, so an agent can verify a counterparty on first contact.

## Limits recorded

- **The UK needs a key.** Great Britain is the one register marked `needsApiKey: true`; set `COMPANIES_HOUSE_API_KEY` (free) or `lookup_company` on a GB number fails.
- **Two upstream services degrade honestly and it changes the verdict.** The first driven call warned that the EU sanctions list *"couldn't be downloaded"*; a later call in the same minute warned that VAT *"couldn't be checked right now (rate-limited)"*. A `warn` verdict therefore means either a real finding or a temporarily unreachable source, and the `detail` text is what distinguishes them.
- **GLEIF name search is not a company search.** `lookup_lei` with `name: "Anthropic"` returned **Defiance 2X ANT Short Daily ETF**, **Defiance 2X ANT Long Daily ETF** and **YieldMax ANT Option Income Strategy ETF** - substring matches on a three-letter token, not the company asked for. `Microsoft` returned *MICROSOFT CORPORATION SAVINGS PLUS 401(K) PLAN*. Use LEI-by-identifier, or the national register, when the name matters.
- **Fourteen registers is not the world.** Germany, Spain, Italy, the Netherlands and the United States have no entry; a US LLC is verified through its state registry, not here.
- **It reads registers, it does not file or order documents.** No write path exists, which is the right shape for a check that runs before every payment.

## FAQ

### Does corpdex MCP need an API key?

No for thirteen of the fourteen registers. `initialize`, `tools/list`, `search_companies`, `lookup_company`, `verify_company`, `check_vat` and `lookup_lei` all answered without one on 2026-12-09. Only the UK register (Companies House) requires a key.

### What exactly does the verify_company verdict mean?

It runs seven checks and returns the worst result: register presence, company status, insolvency proceedings, name match, VAT validity, sanctions screening and LEI status. A `warn` means at least one check either found something soft (a similar but non-identical name) or could not complete (a rate-limited source, a sanctions list that failed to download), and the `detail` string names which.

### Can it check a French or Czech company?

Yes, and the identifier is the local one: `SIREN` for France, `IČO` for Czechia and Slovakia, `KRS` for Poland, `UID` for Switzerland. `list_countries` returns the identifier type and an example for each of the fourteen registers.

### Does it check sanctions lists?

Yes, inside `verify_company`, against UN, OFAC and EU lists. The driven call screened **10,411** entities and reported that the EU list could not be downloaded at that moment rather than returning a clean pass.

## See Also

- [Korea Business Verify MCP - Live KYB Checks](/hermes/mcp/servers/external/korea-business-verify/) - the same job for Korean entities
- [Japan Corporate Number and Invoice Check](/hermes/mcp/servers/external/japan-corporate-number-mcp/) - Japanese corporate numbers and invoice registration
- [VeraxGuard - Official Company Registry for Agents](/hermes/mcp/servers/external/veraxguard-mcp/) - the same registry surface for France
- [Hong Kong Company MCP - 3.94M Companies Registry](/hermes/mcp/servers/external/hongkong-company-mcp/) - the Hong Kong statutory record, including filings and deadlines
