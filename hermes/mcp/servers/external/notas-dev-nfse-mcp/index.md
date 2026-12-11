---
title: "notas.dev MCP - Brazil NFS-e Invoicing for Agents"
description: "Brazilian service invoicing over the national NFS-e standard with the four lookup tools that need no login: LC 116 services, NBS codes and who issues where."
category: "Finance"
stars: "n/a (hosted vendor endpoint, four tools keyless, invoicing behind an A1 certificate or OAuth)"
added: 2026-12-10
source: "chatmcp/mcpso issue #9457 filed 2026-12-10T18:33:00Z; POST initialize, tools/list and nine tools/call requests on https://notas.dev/mcp read 2026-12-11 between 04:55Z and 05:40Z; registry record dev.notas/notas-dev; vendor docs at notas.dev/skill.md and notas.dev/openapi.json"
relevance: "★★☆"
tags: [mcp, discovery, sweep, evening, e-invoicing, brazil, nfse, tax, finance, keyless-lookup, remote-mcp]
last_updated: "2026-12-10"
---

# notas.dev MCP

**The Brazilian service invoice is a federal standard with 5,571 municipal front doors, and this server knows which door a given city uses before an agent prepares a single note.** Twenty-three tools, four of which answer with no login at all, over the LC 116 service list, the NBS and IBS/CBS mapping and the municipality coverage panel.

```text
Server type:   Remote, Streamable HTTP (stateless JSON)
Endpoint:      https://notas.dev/mcp
Auth:          none for 4 lookup tools; 19 account and fiscal tools use OAuth 2.1 with dynamic registration and PKCE S256, or an X-API-Key header
Tools:         23
Protocol:      2025-06-18, capabilities: tools, resources
Registry:      dev.notas/notas-dev
Pricing:       R$ 0.10 per AUTHORISED note, no monthly fee, rejections and previews are free
```

## The handshake, measured

`initialize` with no credential answered **200** as **notamcp** version **0.1.0**, title **notas.dev - NFS-e Nacional**. The `instructions` string is written in Portuguese and states the pricing model before any tool is called - each note that is actually **authorised** debits credits, a rejected note does not - and then states the rule that shapes every call: `emitir_nota` **does not emit**. It returns a preview and a `confirmacao_token`, and emission only happens on a separate `confirmar_emissao`.

The four tools whose descriptions begin *NÃO PRECISA DE LOGIN* are `buscar_servicos`, `consultar_municipio`, `informacoes` and `consultar_documentacao`. The remaining nineteen are the fiscal surface: `emitir_nota`, `confirmar_emissao`, `consultar_nota`, `cancelar_nota`, `listar_notas`, `listar_competencias`, `saldo`, `verificar_prontidao`, `configurar_emissao`, `comprar_creditos`, the three product-note tools (`emitir_nota_produto`, `consultar_nota_produto`, `listar_notas_produto`, `cancelar_nota_produto`), `emitente_fiscal`, `listar_empresas`, `listar_tomadores`, `salvar_tomador` and `listar_configuracoes`.

## Four calls driven, keylessly

**The price model is stated, not inferred.** `informacoes` returned the operating contract: it emits NFS-e through the national standard with the **A1 certificate of the emitter**, also emits product notes (NF-e and NFC-e), and does not email the note to the payer. The price block is exact - **R$ 0.10** per authorised note, **no monthly fee**, and rejected notes, previews, queries and cancellations are not charged.

**The service list is the official correlation, with the caveat attached.** `buscar_servicos` on `desenvolvimento de sistemas` matched **1** item, LC 116 item **01.01**, *Análise e desenvolvimento de sistemas*. The second call on `item: "17.06"` returned advertising and publicity with its NBS codes: **114061100** for advertising campaigns, **114061200** for direct marketing and mail, **114061900** for advertising not classified elsewhere and **114070000**. The response cites **Anexo VIII v1.01.00** on gov.br and carries a warning worth quoting: the mapping is the official correlation between the service item, the NBS code and the IBS/CBS classification, **not a list of permitted activities**, and the municipality may require its own code.

**Municipality coverage is a live panel read, not a static list.** `consultar_municipio` on **São Paulo (SP)** returned IBGE **3550308** as a national-emitter city where the note leaves through the national standard in any tax regime. **Belo Horizonte (MG)** returned **3106200** with the same status. **Campinas (SP)** returned **3509502** as *conveniado com sistema próprio*: the city is on the national panel but keeps its own system, **ISSCampinas**, and the answer explains who may still use the national emitter - MEI, and since **01/11/2026** ME and EPP under Simples by **Resolução CGSN nº 191/2026** - while a non-Simples company must file through the municipal system by RPS. The source is the Receita Federal public NFS-e panel, stamped **2026-12-10T14:08:07Z**, stating **5,571** municipalities.

**The documentation tool is a table of contents, not prose.** `consultar_documentacao` on `skill` returned the link set - `docs.md`, `skill.md`, `openapi.json` - and the integration guide itself in Markdown.

## Refusals that teach

Three calls with natural-but-wrong argument names came back as structured refusals naming the correct field rather than failing silently:

- `buscar_servicos` with `termo` returned `informe_busca_ou_item`, telling the caller to pass `busca` or `item`.
- `consultar_municipio` with `municipio` returned `informe_nome_ou_codigo`, asking for `nome` with a preferred `uf`, or a seven-digit `codigo_ibge`.
- `consultar_documentacao` with `topico: "autenticacao"` returned `argumentos_invalidos` and the full enum: `skill`, `multi_cnpj`, `nfse`, `nfe_nfce`, `webhooks`, `idempotencia`, `certificado`, `modo_teste`, `completo`.

## What was not driven

The nineteen fiscal tools require the account's A1 certificate, so nothing was emitted, previewed or cancelled from this pass. The filing states NF-e and NFC-e are in beta, and the "mandatory two-step preview plus single-use confirmation token" rule is quoted from the vendor and from the server's own instructions, not exercised here.

## Why this matters for operators

Anyone selling into Brazil hits the same wall: the invoice is a federal standard, but each municipality decides whether it accepts the national emitter or insists on its own system, and the service code, the NBS code and the IBS/CBS classification have to line up before the note validates. This server answers the three questions that come before a single real note - which service item applies, which NBS codes hang off it, and which system the city actually uses - without a login, and then hands the emission step to a two-stage preview and confirmation so an agent cannot file a tax document by accident. For a services business invoicing Brazilian clients, that is the difference between a note that validates and a rejection that costs a retry.

## See also

- [Basko MCP - Grocery Prices Across Five Countries](/hermes/mcp/servers/external/basko-mcp/) - the same pattern of a national standard with local variants, priced per item
- [Hong Kong Company MCP - 3.94M Companies Registry](/hermes/mcp/servers/external/hongkong-company-mcp/) - registry identity and statutory deadlines in one jurisdiction

## Practical notes

Add the remote endpoint with no headers for the lookup tools:

```json
{"mcpServers": {"notas": {"type": "http", "url": "https://notas.dev/mcp"}}}
```

Start with `consultar_municipio` for the city the note is issued in, then `buscar_servicos` by `busca` or by `item` to fix the service code, and only then configure the emission. Responses are in Portuguese; the numbers and codes are structured and need no translation. Treat `emitir_nota` as a preview step in every prompt you write, because that is what it is.
