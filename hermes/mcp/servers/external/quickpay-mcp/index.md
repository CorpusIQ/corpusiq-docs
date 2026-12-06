---
title: "QuickPay - Bolívar Payment Links, Batches and a Kitchen"
description: "Thirty-three Spanish-named tools for bolivar payment links, batches, receipts, settlements and a kitchen board, over OAuth, with no money-moving tool."
category: "Finance"
stars: "n/a (hosted, OAuth, merchant account required for production)"
added: 2026-12-05
source: "https://mcp.so/servers/quickpay read 2026-12-05 at 21:20 MST; https://docs.pagaconquickpay.com/developers/mcp read the same hour (tool table, test/production columns, authorisation flow, what the server cannot do); probe of https://mcp.pagaconquickpay.com/mcp answering 401 with a Spanish OAuth-or-x-switch-key body; https://mcp.pagaconquickpay.com/.well-known/oauth-protected-resource/mcp answering 200 with one scope, cobros"
relevance: "★★★"
tags: [mcp, discovery, sweep, evening, payments, payment-links, venezuela, bolivar, fintech, oauth, remote-mcp, restaurant, subscriptions, settlements]
last_updated: "2026-12-05"
---

# QuickPay

**A Venezuelan business that wants to collect has had no MCP surface at all: the payments entries in this catalog are global processors and US or European merchant accounts, priced in dollars and euros. QuickPay is the first one denominated in bolívares, and it is built the way a payment tool should be - the agent can create a link, price a batch of five hundred, verify a receipt and read a settlement, and there is no tool anywhere in it that moves money.**

The catalog already carries [Stripe](/hermes/mcp/servers/external/stripe-mcp) and [AurasPay](/hermes/mcp/servers/external/auraspay-mcp), both merchant-side payment surfaces in the dollar world. Neither answers the questions a bolívar business actually asks: what the bank reference on this payment is, whether the net has been transferred yet, which of my subscription customers are behind, and how many kitchen orders are waiting. QuickPay answers all four from the same connector, and it adds the one field most payment tools never publish - the commission and the net beside every transaction.

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://mcp.pagaconquickpay.com/mcp
Auth:          OAuth (sign in with the merchant email, authorise in the browser);
               an x-switch-key "<merchant>:<api_key>" header is the alternative
Scope:         cobros - one scope, declared by the protected-resource document
Tools:         33, Spanish names and Spanish titles
Modes:         test by default; production only on an approved merchant account
Moves money:   never - no send, pay, transfer or refund tool exists
```

## The handshake, measured

`POST https://mcp.pagaconquickpay.com/mcp` with a JSON-RPC `initialize` and no credential answered **401**, and the body is the most useful refusal message in this week's sweep:

```
{"error":"unauthorized","detalle":"Conecta QuickPay con OAuth (tu IA abre la
 autorización) o manda x-switch-key \"<comercio>:<api_key>\"."}
```

So the endpoint states its own two paths in Spanish, at the transport, before any tool list. The protected-resource document at `/.well-known/oauth-protected-resource/mcp` answered **200** and named the resource, the authorisation server on the same host, exactly **one** scope (`cobros`), `bearer_methods_supported: ["header"]`, the resource name `QuickPay` and the documentation URL. A client that follows the OAuth discovery flow can build the whole authorisation from that document; a client that cannot still has the merchant-key header as a documented fallback.

The authorisation itself is email-based rather than a password form: the client opens a QuickPay page, the operator types the merchant email, a single-use link arrives that expires in **15 minutes** and must be opened in the same browser, then the operator reviews what the AI may do, picks the merchant if there are several, picks test or production, and authorises. Production is only offered when the account is approved **and** the client is one of the known applications (Claude, ChatGPT, Cursor, or a command-line client such as Claude Code); an unrecognised application can connect in test mode only, and the page says why.

## The 33 tools, grouped by the job they do

| Group | Tools | Notes from the docs |
|---|---|---|
| Payment links | `crear_link_cobro`, `listar_cobros`, `ver_cobro`, `cancelar_link` | amount and concept, optional `moneda` (`VES`, `USD`, `EUR` - dollars and euros are converted at the BCV rate when the link is created), `expira_horas`, `expira_en`, `idempotency_key`, `success_url`, `metadata`; default expiry 24 hours |
| Batches | `crear_lote`, `listar_lotes`, `ver_lote`, `cancelar_lote` | up to **500** links per batch, one link per invoice, each with its own state |
| Payment truth | `verificar_comprobante`, `consultar_estado`, `listar_transacciones` | receipt codes in the form `QP-XXXXX-XXXXX`; transaction states `LIQUIDADA`, `ACEPTADA` (in process) and `RECHAZADA`; every transaction carries bank reference, commission, net, and whether its net has been transferred (`liquidacion_estado`, `liquidacion_referencia`, `liquidada_at`) |
| Money in | `listar_liquidaciones`, `ver_estadisticas`, `listar_bancos` | settlements, per-day stats (paid links, volume, average ticket, tips, commission, net, bank success rate), and the banks a customer can pay from |
| Account | `mi_conexion`, `listar_llaves`, `crear_llave`, `revocar_llave` | masked keys; test keys can be created and revoked from the AI, production keys are portal-only and the server answers **403 solo_desde_el_portal** |
| Webhooks | `listar_webhooks`, `ver_webhook`, `ver_entregas_webhook` | read-only, secrets withheld; registration and edits are portal-only |
| Test-only | `simular_cobro` | forces `pagado`, `rechazado` or `expirado` on a test link; refused in production |
| Restaurants | `crear_pedido_cocina`, `listar_pedidos_cocina`, `ver_pedido_cocina`, `ver_tablero_cocina`, `avanzar_pedido_cocina` | a kitchen board with received → preparing → ready → delivered, plus cancel; creating an order does not charge it, the link does |
| Subscriptions | `ver_morosidad`, `listar_suscripciones`, `ver_historial_suscripcion`, `listar_clientes`, `listar_planes`, `listar_productos` | read-only and **production-only**; in test mode they answer `solo_produccion` |

Two details in that table are worth more than the count. The restaurant block is a point-of-sale surface most payment connectors will never have: an agent can open a kitchen ticket, move it forward and leave the money to a link, which is exactly the split a small restaurant needs. And the settlement fields sit on the *transaction*, not in a separate reconciliation report - `liquidacion_estado`, `liquidacion_referencia` and `liquidada_at` beside `comision` and `neto` - so *did this payment reach my bank* is a field read rather than an exercise in matching two exports.

## What the server refuses by design

The documentation is unusually explicit, and it matches the MCP annotations: tools that can't be undone (`cancelar_link`, `simular_cobro`, `crear_llave`, `revocar_llave`, `avanzar_pedido_cocina`) are marked `destructiveHint: true` so a client can ask for confirmation, `openWorldHint` is always `false` because nothing leaves QuickPay, and the read-only ones carry `readOnlyHint: true`.

What does not exist on the server at all: any tool to send, pay, transfer or refund money; any way to read the bank balance or bank movements; any way to mark an order paid; any tool to change the merchant's account or bank details; any write path for webhooks; and in production, any path to create or revoke an API key. The docs add that QuickPay also rejects any other operation attempted with an AI's access outside the MCP, which is a server-side boundary rather than a prompt instruction. Customer identity is bounded the same way: the customer tools never return the cédula, phone number or email.

## Limits recorded

- **Nothing was driven.** A call needs a merchant account and an interactive email authorisation, both outside a sweep's authority; what was measured is the endpoint, the refusal, the discovery document and the publisher's own tool table.
- **The documentation is Spanish only.** An English-speaking operator will be reading tool names like `ver_morosidad` and responses with Spanish field values; the clients do not translate them.
- **Venezuela only.** This is a domestic collection rail - bolívar settlement, Venezuelan banks, BCV conversion - not a cross-border processor, and a business outside Venezuela has no use for it.
- **Test mode is the default** and production requires an approved merchant account; the subscription, customer, plan and product tools only answer in production, so a test-mode evaluation cannot see them.
- **One scope covers everything.** `cobros` is the only scope, so the OAuth grant does not separate read from write; the separation the operator relies on is the mode (test or production) and the per-tool annotations.

## Connect it

```
claude mcp add --transport http quickpay https://mcp.pagaconquickpay.com/mcp
```

```json
{
  "mcpServers": {
    "quickpay": {
      "type": "http",
      "url": "https://mcp.pagaconquickpay.com/mcp"
    }
  }
}
```

The first connection opens the QuickPay page for the merchant sign-in; after that the client reuses the grant. Test mode needs nothing but the merchant account; switching to production means disconnecting in **portal → Integraciones → Tus conexiones de IA**, removing the connector and reconnecting in the other mode.

**See also:** [Stripe MCP](/hermes/mcp/servers/external/stripe-mcp/), [AurasPay MCP](/hermes/mcp/servers/external/auraspay-mcp/), [Candor Finance MCP](/hermes/mcp/servers/external/candor-finance-mcp/)
