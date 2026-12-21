---
title: "LEX ARGO MCP - Argentine Case Law and Legislation"
description: "Three keyless Spanish-language tools search 1.55 million Argentine court rulings and 556,000 laws, with official links on every result."
category: "IP/Legal"
stars: "n/a (new listing, MIT repo with 0 stars, registry 1.0.0 published December 21, 2026)"
added: 2026-12-21
source: "chatmcp/mcpso issue #10370 read 2026-12-21; https://lexargo.com.ar/mcp answered keyless initialize 200 on protocol 2025-06-18 as lex-argo mcp-externo 1.0.0; tools/list returned 3 tools; three keyless calls driven 2026-12-21; registry io.github.lujanpedrojoaquin-spec/lex-argo-mcp 1.0.0 published 2026-12-21T05:24:38Z"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, legal, argentina, case-law, legislation, spanish, keyless]
last_updated: "2026-12-21"
---

# LEX ARGO MCP

**A keyless, read-only Spanish-language search over 1.55 million Argentine court rulings and 556,000 laws, with the tribunal, the docket number and an official link on every result.**

```
Server type:   Remote, Streamable HTTP, read-only
Endpoint:      https://lexargo.com.ar/mcp
Auth:          None
Tools:         3 (case law, legislation, corpus statistics)
Registry:      io.github.lujanpedrojoaquin-spec/lex-argo-mcp 1.0.0 (Official MCP Registry)
Category:      IP/Legal
License:       MIT (documentation and configuration; github.com/lujanpedrojoaquin-spec/lex-argo-mcp)
```

## The handshake, measured

A keyless `initialize` at `https://lexargo.com.ar/mcp` answered **HTTP 200** on protocol **2025-06-18** as `lex-argo` version **mcp-externo/1.0.0**, titled "Lex Argo (solo lectura)". `tools/list` answered **HTTP 200** with **3** tools. The server instructions state that the surface is read-only and that every result should be cited with its official link. No account was created and no key was set.

## Three tools

| Tool | What it returns |
|---|---|
| `buscar_jurisprudencia` | Court rulings: Mendoza resolutions with anonymised text, and Supreme Court (CSJN) summaries and records. With another province named, it queries that judiciary's official source live. Each result carries tribunal, date, caption, docket id, materia and an official link. Optional `materia` (civil, laboral, penal, tributario, contencioso); `limite` 1 to 10. |
| `buscar_normativa` | Legislation: Lex Argo's national and Mendoza legal digests (confirmed records only), the Mendoza Official Gazette loaded in the base, and national administrative-law records from Infoleg. Each result carries its label, status where known and an official link. `limite` 1 to 10 per base. |
| `estadisticas_corpus` | The site's corpus figures: the front-page counters (rulings and laws), per-jurisdiction and per-category counts, and the update date. Pass a jurisdiction to see its sources with links. |

## What the keyless calls returned

**The corpus.** `estadisticas_corpus`, updated **2026-12-13**: front-page counter **1,554,408** rulings, **556,758** laws, **2,111,166** in total. The measurement line carries `corte_mendoza` **2026-11-27**, **0** Mendoza rulings after the cut and **623** Mendoza gazette laws loaded. By jurisdiction the largest counts were Jujuy **383,654**, Buenos Aires **346,775**, Chubut **319,323**, CABA **92,111** and Mendoza **89,186**, down to Formosa **1,795**. By category: provincial court rulings **1,360,345**, national Infoleg records **399,592**, Supreme Court rulings **193,427**, provincial laws **128,867**, national laws **27,623**, national and federal chamber records **636** and additional provincial codes **53**.

**Case-law search.** `buscar_jurisprudencia` for `despido laboral` with `limite` 3 returned **3** results. The first is a Cámara del Trabajo de Mendoza (San Rafael, 1a Cámara) ruling dated **2023-02-15**, CUIJ **13-06844639-7**, caption "M. P. D. S. C/ B. S. P/ DESPIDO", materia laboral, submateria "Despido e indemnizaciones", with an anonymised passage and an official link to the Mendoza judiciary site. A second record carried a null date.

**Legislation search.** `buscar_normativa` for `IVA` returned the national tax digest (data to 28 November 2026): **Ley 23.349** (t.o. Dec. 280/1997) Impuesto al Valor Agregado, state "VIGENTE, con reformas 2024-2026", general rate **21%**, reduced **10.5%** and increased **27%** for certain services (art. 28), and Ley 24.196 art. 14 bis on the VAT refund for exploration, with official links to argentina.gob.ar and Infoleg.

## Limits and quirks, measured

- The surface is Spanish: queries, fields and responses are in Spanish.
- The server's own base holds Mendoza rulings (anonymised text) and national Supreme Court material; for other provinces the tool says it queries the official judiciary source live, so result counts there depend on that source.
- Every result carries `enlace_oficial`; the instructions ask that it be cited and that claims stay within the source.
- `buscar_jurisprudencia` caps `limite` at 10; `buscar_normativa` caps it at 10 per base.
- Some records have a null date (shown as "fecha no detectada").
- No account, key or payment was requested in any of the three calls.

## Where this earns its place

The catalog's legal shelf carried the [CourtListener MCP](/hermes/mcp/servers/external/courtlistener-mcp/) for U.S. case law and the [Legalize MCP](/hermes/mcp/servers/external/legalize-mcp/) for consolidated legislation, and [Índices AR MCP](/hermes/mcp/servers/external/indices-ar-mcp/) covers Argentine indexes. This is the first keyless server in the tree that searches Argentine case law and national and Mendoza legislation with an official link on every result.

## Verification

- `initialize` at `https://lexargo.com.ar/mcp` answered HTTP 200 on protocol 2025-06-18 as `lex-argo` mcp-externo 1.0.0; `tools/list` returned 3 tools.
- Three keyless calls answered: `estadisticas_corpus` (counters and per-jurisdiction figures), `buscar_jurisprudencia` (`despido laboral`, 3 results) and `buscar_normativa` (`IVA`, national digest record).
- Official MCP Registry `io.github.lujanpedrojoaquin-spec/lex-argo-mcp` 1.0.0, published 2026-12-21T05:24:38Z, isLatest.
- No account was created and no key was set.

## Frequently asked

### Do I need an API key or an account?

No. All three tools answered a keyless `initialize` and the calls above ran without a credential.

### What does the corpus cover?

Mendoza rulings with anonymised text and national Supreme Court summaries and records sit on the server; other provinces are queried live from their official source. On the statistics call the counter read 1,554,408 rulings and 556,758 laws at the 2026-12-13 update.

### Does every result include the official source?

Yes. Each result carries an `enlace_oficial` field, and the server instructions ask that it be cited.

### Is the ruling text complete?

The Mendoza records are anonymised text and the Supreme Court side carries summaries and records; the `naturaleza` field says which form a result is.

### Is this legal advice?

No. It returns source documents and records.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 21, 2026 (Night)](/hermes/mcp/sweeps/sweep-december21-2026-night)
- [CourtListener MCP - US Legal Research for Agents](/hermes/mcp/servers/external/courtlistener-mcp/)
- [Legalize MCP - Point-in-Time Legislation with Git Provenance](/hermes/mcp/servers/external/legalize-mcp/)
- [Índices AR MCP - Argentine Indexes an Agent Can Adjust](/hermes/mcp/servers/external/indices-ar-mcp/)
