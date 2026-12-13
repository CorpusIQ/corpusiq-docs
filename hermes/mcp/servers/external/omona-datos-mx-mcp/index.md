---
title: "Omona Datos MX MCP: 123 Official Mexican Sources"
description: "Five keyless Spanish-language tools that resolve a Mexican company across 123 official sources at once, with the licence and the date of every file named."
category: "Data & Analytics"
stars: "n/a (hosted; keyless, no account)"
added: 2026-12-13
source: "chatmcp/mcpso filing #9669 read 2026-12-13 at 10:12Z; POST initialize, tools/list and six tools/call requests on https://omona.tech/datos/mcp read 2026-12-13 between 10:15Z and 10:41Z; listar_fuentes, empresa on Grupo Bimbo, buscar on tequila and describir_fuente on sat-empresa driven"
relevance: "★★★☆"
tags: [mcp, discovery, sweep, night, mexico, company-data, open-data, compliance, sat, keyless]
last_updated: "2026-12-13"
---

# Omona Datos MX MCP

**Mexican company data is public, official, and spread across a hundred sites that do not share a key.** A supplier check means opening the SAT lists, the audit registry, the procurement platform and a dozen municipal licences by hand, in Spanish, each with its own cut-off date. Omona keeps 123 of those sources loaded and answers one company across all of them in a single call, naming the file and the date behind every row.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://omona.tech/datos/mcp
Auth:          none (keyless, no account, no key)
Tools:         5 (listar_fuentes, describir_fuente, empresa, consultar, buscar)
Protocol:      2025-06-18
Server:        tech.omona/datos-mx 0.1.0
Scope:         legal entities only - "nunca personas físicas"
```

## The handshake, measured

`initialize` answered **200** in **826 ms** with no credential as **tech.omona/datos-mx 0.1.0** on protocol **2025-06-18**. `tools/list` answered **200** in **51 ms** with five tools, all named and described in Spanish - which is the right choice for the corpus, and worth noting for a caller who expects English tool names.

The `instructions` string states the scope rule before any call: *"Datos públicos oficiales de México ... Solo personas morales; nunca personas físicas. Gratis y sin llave."* A personal-data boundary written into the server rather than into a policy page is the version that cannot be forgotten.

## What it returned, driven

**A directory of what is loaded, with counts and a cut-off per file.** `listar_fuentes` returned `total: 123` at `corte: 2026-12-12`, each entry naming the institution, the number of rows, the primary key, the tables served, the tables that exist but are *not* online (`tablas_no_servidas`), the licence, the official link and - usefully for an outsider - the **US equivalent** of the source. Four examples: federal budget from SHCP at **22,702** rows cut **2026-12-11** (equivalent: USAspending.gov), ASF audits **1999-2025** at **65,366** rows cut **2026-11-03** (GAO), federal concessions and permits at **8,583** rows under **CC-BY-4.0**, and one `sat-empresa` table that is one row per RFC across everything the SAT publishes.

**A company resolved across sixty sources in one call.** `empresa` on *"Grupo Bimbo"* returned `encontrado: true`, `razon_social: "GRUPO BIMBO SA DE CV"`, a `fuentes_consultadas` list of **60** registered sources, and three with rows: **inegi-denue 13 registros** including `grupobimbo.com` and four registry name forms, **profeco-quejas 2 registros** with the sector *Panadería*, and **cna-resoluciones 11 registros** cut **2026-12-11**. The response then says the thing most data products will not: *"No estar en una fuente no prueba nada: solo dice que ese archivo no trae la empresa en ese corte."* Absence is a statement about the file, not about the company.

**A word search across every text-bearing source.** `buscar` on `tequila` returned `total_aprox: 953` across three sources - `concesiones-permisos`, `sat-empresa` and `sat-lista-69` - with the top row scored **9.27** and the search rules spelled out: whole words, accents and case ignored, rare words weighted higher, plural and double-letter variants tried. The `sat-lista-69` hit is the important one: that is the SAT's list of entities with simulated operations, and a name search that reaches it is a supplier-risk check in one word.

**A source described honestly enough to cite.** `describir_fuente` on `sat-empresa` returned the licence as a quotation rather than a label: the SAT open-data page's own sentence *"puedes encontrar los resultados ... para facilitar el acceso, consulta, uso, reutilización y redistribución libre"*, read on **2026-12-11**, with the legal basis cited as **Ley General de Transparencia (DOF 20-03-2025), art. 3, fr. VIII**. A licence you can quote is a licence a compliance reviewer can accept.

## Defects and limits, measured

- **The RFC did not resolve.** `empresa` on a name returned `rfc: []` - an empty list - for a company that files under a known RFC. The name matched and the sources answered, so the RFC resolver in tool version **0.1.0** is either incomplete or not wired to the sources that carry it. A caller who keys on RFC gets nothing.
- **Version 0.1.0, and it reads like it.** Five tools, one of them a directory listing, one a schema description, one a generic filtered-row reader. The opinionated surface - `empresa` - is excellent; the generic one (`consultar`, filters without SQL) expects the caller to read `describir_fuente` first, and a caller who does not will send filters that do not exist.
- **Spanish only, in tool names and arguments.** Correct for the corpus, an obstacle for an English-language agent that has to map `empresa` and `buscar` to its own vocabulary on every call.
- **Official data lags.** Cut-offs run from **2026-03-31** (concessions) to **2026-12-12** (directory). A "current" supplier status is current to the file's date, and the server is careful to print it - but the user has to read it.

## Where this earns its place

The catalog's Mexican coverage is thin: one supplier-compliance surface ([Vigia Legal](/hermes/mcp/servers/external/vigia-legal-mcp/)) for SAT 69-B and REPSE, and otherwise nothing. This is the broader instrument: 123 official files, cross-referenced by legal entity, keyless, with the licence, the cut-off and the US equivalent attached to every source.

For an operator buying from, selling to, or lending to a Mexican company, the useful shape is the single call that returns the DENUE registrations, the consumer complaints, the anti-monopoly resolutions and the tax-blacklist hits together, each with its file date, plus an explicit statement that a missing row proves nothing. That is a due-diligence first pass in one chat turn, and the citations are strong enough to hand to a reviewer.

## Frequently asked

### Does Omona return data about private individuals?

No. The scope is legal entities only - the server's own instructions read *"Solo personas morales; nunca personas físicas"* - and the directory lists no personal-data source.

### Do I need an API key?

No. It is free and keyless, and every source in `listar_fuentes` carries its own licence, its cut-off date and a link to the official file.

## See also

- [Vigia Legal MCP](/hermes/mcp/servers/external/vigialegal-mcp/) - SAT 69-B, article 69 and REPSE for one RFC.
- [corpdex MCP](/hermes/mcp/servers/external/corpdex-mcp/) - supplier checks across 14 European registers.
- [Meridian by Mountain Wave MCP](/hermes/mcp/servers/external/meridian-mountain-wave-mcp/) - the US public-record equivalent, resolved onto one entity key.
