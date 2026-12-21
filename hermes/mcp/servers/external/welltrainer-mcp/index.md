---
title: "Welltrainer MCP - 687 Tools for Brazilian Personal Trainers"
description: "Brazilian personal-trainer platform behind OAuth: 687 tools over students, workouts, assessments, schedule, messages and billing."
category: "Health & Fitness / Business Apps"
stars: "n/a (hosted vendor server, registry br.com.welltrainer/personal-trainer)"
added: 2026-12-21
source: "chatmcp/mcpso issue #10418 read 2026-12-21; https://api.welltrainer.com.br/mcp answered initialize 401 with a WWW-Authenticate resource_metadata pointer; the protected-resource and authorization-server documents answered 200; the vendor docs page and its machine-readable /mcp/docs.json read the same day (generated from the live tool catalog on December 21, 2026)"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, midday, fitness, personal-trainer, brazil, oauth, saas, vertical]
last_updated: "2026-12-21"
---

# Welltrainer MCP

**The Brazilian platform personal trainers use to run their business, exposed to an assistant: 687 tools over students, workouts, assessments, schedule, messages and billing, behind a two-scope OAuth grant.**

```
Server type:   Remote, Streamable HTTP, stateless (POST only)
Endpoint:      https://api.welltrainer.com.br/mcp
Auth:          OAuth 2.0 authorization code, PKCE S256; or a personal API key
Scopes:        2 (leitura, escrita)
Tools:         687 (260 read, 231 write, 196 sensitive write); 56 listed directly, 3 catalog tools reach the rest
Registry:      br.com.welltrainer/personal-trainer (Official MCP Registry)
Docs:          https://api.welltrainer.com.br/mcp/docs and /mcp/docs.json
Category:      Health & Fitness / Business Apps
```

## The handshake, measured

A keyless `initialize` at `https://api.welltrainer.com.br/mcp` answered **HTTP 401** with `WWW-Authenticate: Bearer resource_metadata="https://api.welltrainer.com.br/.well-known/oauth-protected-resource/mcp", scope="leitura escrita"` and a JSON error `unauthorized`.

The protected-resource document at that path answered **HTTP 200**: `resource` `https://api.welltrainer.com.br/mcp`, `authorization_servers` `["https://api.welltrainer.com.br"]`, `scopes_supported` `["leitura", "escrita"]`, `bearer_methods_supported` `["header"]`, `resource_name` "Welltrainer", and `resource_documentation` `https://app.welltrainer.com.br/dashboard/personal/conectar-ia`.

The authorization-server document at `https://api.welltrainer.com.br/.well-known/oauth-authorization-server` answered **HTTP 200**: issuer the same host, with `authorization_endpoint`, `token_endpoint`, `registration_endpoint` and `revocation_endpoint`; `response_types_supported` `["code"]`, `grant_types_supported` `["authorization_code", "refresh_token"]`, `code_challenge_methods_supported` `["S256"]`, `token_endpoint_auth_methods_supported` `["none", "client_secret_post", "client_secret_basic"]`, and `client_id_metadata_document_supported: true`.

The vendor docs page (generated from the live tool catalog on **December 21, 2026**) and its machine-readable `https://api.welltrainer.com.br/mcp/docs.json` answered **HTTP 200** and carry the tool catalogue.

## What the vendor documentation states, measured

- **Counts, from `/mcp/docs.json`.** `total` **687**, `read` **260**, `write` **231**, `sensitive_write` **196**, `direct_on_default_endpoint` **56**.
- **Two endpoints and an area filter.** `/mcp` lists the 56 most-used tools directly plus three that reach the rest: `welltrainer_buscar_ferramentas` (find a tool), `welltrainer_consultar` (run a read tool) and `welltrainer_executar` (run a write tool). `/mcp/completo` lists all 687. `?areas=alunos,treinos` filters either endpoint.
- **26 areas, by tool count.** treinos 63, financeiro 62, alunos 50, avaliacoes 44, corrida 43, dieta 40, produtos 37, aulas 30, desafios 29, exercicios 28, mensagens 27, comunidade 27, contratos 23, formularios 22, pagina 22, posts 19, conta 18, leads 17, arquivos 17, anotacoes 16, agentes 14, agenda 11, metricas 11, automacoes 7, avisos 6, academy 4.
- **Tool names are Brazilian Portuguese.** Examples of the 56 listed directly: `aluno_listar`, `aluno_buscar`, `aluno_criar`, `aluno_relatorio_ver`, `treino_listar`, `treino_criar`, `treino_exercicio_trocar`, `modelo_treino_dar_a_alunos`, `cargas_do_aluno_evolucao`, `exercicios_achar_pelo_nome`.
- **Transport.** Streamable HTTP, stateless, JSON responses; POST only (GET and DELETE answer 405). A request without a valid token gets 401 with the metadata pointer. Limits: **300 requests** and **120 tool calls** per minute per connection.
- **Scopes and consent.** `leitura` (read) and `escrita` (write); the consent screen lets the trainer choose "Ver e alterar" or "Só ver", never more than the client asked for, and a read-only connection does not even list the write tools. Access tokens last **1 hour**, refresh tokens **60 days**. Disconnecting on the "Conectar com IA" page revokes all tokens at once. A personal API key (`Authorization: Bearer`) is the alternative for clients without OAuth.
- **Classification and approvals.** Every tool carries `readOnlyHint`, `destructiveHint`, `idempotentHint` and `openWorldHint`. Sensitive writes (messaging students, money, contracts, public pages, bulk actions) ask for confirmation; the riskiest create a pending request the trainer approves in the Welltrainer app before the tool runs once. Tools that notify a single student start waiting after **10** notices in **10** minutes. Deleted items go to a trash restorable for **30 days**.
- **Never exposed to assistants:** account login and deletion, the team, a student's CPF, money leaving the account (withdrawals, Pix keys, bank details, payout account), the subscription, API keys, and permanent deletion from the trash.
- **Who can use it.** Personal trainers with a Welltrainer account on the paid **Escala** plan; on other plans the trainer cannot approve a connection or call tools. The product is offered in Brazil, in Brazilian Portuguese; students do not use this server.

## The evidence tier

Measured live: the **401** on `initialize` with its `WWW-Authenticate` pointer, the **HTTP 200** protected-resource document and **HTTP 200** authorization-server document, and the vendor docs page plus `/mcp/docs.json` carrying the 687-tool catalogue, the 26-area split, the limits and the consent rules. Because the endpoint is OAuth-gated no live `tools/list` was read; the counts above are the vendor's own machine-readable catalogue, generated from the live tool catalog on the day of this pass. The filing is chatmcp/mcpso issue **#10418** (created 2026-12-21T16:58:56Z).

## Where it earns its place

The catalog's fitness-adjacent surface is [The Next Race MCP](/hermes/mcp/servers/external/the-next-race-mcp/) (endurance training plans wired to a watch) beside the health-cost lookups of [Sears William MCP](/hermes/mcp/servers/external/searswilliam-mcp/). Welltrainer is the first surface in the tree for a **fitness business back-office in Portuguese**: 687 tools over a trainer's own student list, workouts, assessments, billing and messages, with read-only versus read-write chosen at consent and a named in-app approval gate on the riskiest writes.

## Verification

- `initialize` at `https://api.welltrainer.com.br/mcp` answered HTTP 401 with `WWW-Authenticate: Bearer resource_metadata="https://api.welltrainer.com.br/.well-known/oauth-protected-resource/mcp", scope="leitura escrita"`.
- Protected-resource document HTTP 200: scopes `leitura` and `escrita`, resource_name "Welltrainer", documentation `app.welltrainer.com.br/dashboard/personal/conectar-ia`.
- Authorization-server document HTTP 200: authorize, token, register and revoke endpoints, S256, authorization code plus refresh token, `client_id_metadata_document_supported` true.
- Vendor docs page HTTP 200 (1,077,839 bytes) and `/mcp/docs.json` HTTP 200 (1,045,900 bytes): total 687, read 260, write 231, sensitive write 196, direct on default endpoint 56, 26 areas.
- Issue #10418 in chatmcp/mcpso; registry `br.com.welltrainer/personal-trainer`.
- No account was created, no consent was granted and no token was held.

## Frequently asked

### Do I need an API key?

No. OAuth 2.0 authorization code with PKCE is the primary path and discovery documents answer 200. A personal API key is offered for clients that cannot do OAuth.

### Can an assistant change the trainer's data?

Yes, within the trainer's own account and the scope granted: 231 write tools and 196 sensitive writes. A read-only consent hides the write tools entirely, and the docs say a sensitive write asks for confirmation, with an in-app approval for the riskiest.

### Is the MCP server in every plan?

No. The docs state it needs the paid Escala plan; other plans get a message pointing to the plan.

### What does it cover?

26 areas: workouts (63 tools), finance (62), students (50), assessments (44), running (43), diet (40), products (37), classes (30), challenges (29), exercises (28), messages (27), community (27), contracts (23), forms (22), page (22), posts (19), account (18), leads (17), files (17), notes (16), agents (14), schedule (11), metrics (11), automations (7), notices (6) and academy (4).

### Is it available outside Brazil?

The docs state the product is offered in Brazil, in Brazilian Portuguese; tool names, descriptions and responses are in Portuguese.
