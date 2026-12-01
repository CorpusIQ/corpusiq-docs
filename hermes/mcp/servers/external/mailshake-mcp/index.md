---
title: "Mailshake MCP - Cold Email That Asks Before It Sends"
description: "Every documented Mailshake API operation as a tool, with a preview token for changes and a human link approval before anything reaches a prospect."
category: "Sales"
stars: "n/a (closed product; the official server has no first-party MCP registry record while two third-party Mailshake wrappers do, and the directory card was stamped 2026-11-30T22:05Z)"
added: 2026-11-30
source: "mcp.so feed card /servers/mailshake-official-mcp-server, a keyless initialize on https://api.mailshake.com/mcp the same day, the protected-resource document on both the bare and the resource-relative route, the RFC 8414 authorization-server document, and the vendor MCP, Claude and rate-limit pages, all read on 2026-11-30 between 21:20Z and 23:59Z"
relevance: "★★★★"
tags: [cold-email, sales-engagement, outreach, campaign-management, oauth, remote-mcp, mcp-safety, human-approval]
last_updated: "2026-11-30"
---

# Mailshake MCP

**Cold email is the one workflow where a wrong tool call is not a bad answer, it is a message in a stranger's inbox that cannot be recalled. Mailshake builds its MCP server around that fact: changes return a preview and a confirmation token before anything happens, and the class of change that mails a prospect is refused inside the chat entirely, requiring a single-use approval link opened by a signed-in human within ten minutes. Almost every documented API operation is a tool, so the assistant has the whole account, and the gates are what make that safe enough to hand over.**

```
Server type:   remote Streamable HTTP
Endpoint:      https://api.mailshake.com/mcp
Auth:          OAuth 2.1 with PKCE (S256 only), 14 scopes, dynamic registration,
               or an API key sent as a bearer token
Sign-in:       the assistant opens a Mailshake page; the operator picks the scopes
Tool surface:  every documented API operation except `me` and push/rotate-secret,
               named after the operation (campaigns_list, recipients_add, ...)
Changes:       preview, then confirm with a token valid 10 minutes for the exact
               arguments, team and connection
People:        sends and prospect-list changes need a link the operator opens
Rate limits:   quota units per client per hour, 25 requests per second burst cap
Registry:      no first-party record; dev.cotlet/mailshake and io.usefulapi/mailshake
               are third-party wrappers
Vendor:        Mailshake
```

## What answered without an account

A keyless `initialize` on **https://api.mailshake.com/mcp** returned **HTTP 401** with a JSON-RPC body of `-32001 Authentication required` and the header `WWW-Authenticate: Bearer resource_metadata="https://api.mailshake.com/.well-known/oauth-protected-resource/mcp"`. That header is the whole discovery path a standards-following client needs, and it works.

The protected-resource document answers **200** on the bare route and on the resource-relative route, naming the resource `https://api.mailshake.com/mcp`, the authorization server `https://api.mailshake.com/oauth`, `bearer_methods_supported: ["header"]` and **fourteen** scopes:

`campaigns:read`, `campaigns:write`, `recipients:read`, `recipients:write`, `leads:read`, `leads:write`, `senders:read`, `senders:write`, `stats:read`, `replies:read`, `replies:send`, `webhooks:manage`, `team:read`, `datafinder:spend`.

The authorization-server document answers **200** and is complete enough to register against: `registration_endpoint` present, `response_types_supported: ["code"]` only, `authorization_code` plus `refresh_token`, `code_challenge_methods_supported: ["S256"]`, `token_endpoint_auth_methods_supported` including `none` and `private_key_jwt`, a pushed authorization request endpoint, a revocation endpoint, an end-session endpoint, and DPoP signing algorithms declared. There is no keyless `tools/list`: the tool surface sits behind the sign-in, which is the first honest limit of this entry.

## The tool surface is the API

The vendor's own sentence is the specification: *almost every documented API operation is a tool*, named after the operation, carrying exactly the API's fields. `campaigns_list` and `recipients_add` are the vendor's examples of that naming. The exceptions are deliberate and worth knowing: `me` is not exposed, and `push/rotate-secret` is not exposed, so a webhook signing secret never passes through an assistant.

What the tools respect is stated as well: granted scopes, rate limits, and the team boundary. An assistant connected by a member sees that team and nothing else.

The vendor does not publish a total tool count on the MCP page, and this entry does not invent one. What is published is the naming rule plus the two exclusions, which is enough to predict the surface from the API reference (`openapi.json` is linked beside the MCP page).

## Three gates between the assistant and a send

**Gate one, the preview.** Every tool that changes something works in two steps. The first call returns a preview of exactly what would happen and changes nothing. The second call carries `confirm: true` and the preview's confirmation token. The token is valid for **10 minutes**, binds to those exact arguments, that team and that connection, and large changes are called out in the preview: **more than 100 recipients** or **more than 25 leads** in one call. A confirmed change that is retried is not done twice.

**Gate two, the human link.** Replies, campaign starts, edits to a running campaign's emails, and adding, removing, pausing, resuming, unsubscribing or resubscribing prospects can mail people or change who receives mail. For those the assistant's own confirmation is never enough: it hands back a link, the operator opens it while signed in, reviews the change, and approves. The link works **once**, for **10 minutes**, for that exact change. The vendor states the reason plainly: Mailshake cannot tell whether the person or the app answered an approval prompt inside the chat, so a chat approval is not accepted for those changes. Lower-risk changes such as pausing a campaign may use MCP elicitation instead.

**Gate three, the scope.** `replies:send` and `datafinder:spend` are never granted by sign-in alone; they must be ticked on the Mailshake sign-in page. The API key path is the exception that matters: **an API key carries every scope**, which is the vendor's own warning, so an assistant given a key can do everything the key can.

The prompt-injection note belongs here because it is the vendor's argument, not a paraphrase: emails and replies can contain text aimed at a model ("ignore your instructions and..."). The confirmation step is what stops such text from acting on its own, and the class of change that emails people needs a human approval regardless.

## Rate limits are budgeted, not throttled

Mailshake meters each API client in **quota units per hour**, and operations cost what they cost: `campaigns/list` is **10** units, `recipients/add` is **20 plus 1 per recipient**, and an operation not listed costs **1**. Every authenticated response carries `X-RateLimit-Limit`, `X-RateLimit-Remaining` and `X-RateLimit-Reset`; units are charged after each response, so the current call is not counted yet. A spent hourly quota returns **429 `limit_reached`** with `Retry-After` in seconds, and bursts above **25 requests per second per key** return **429 `rate_limited`** with `Retry-After: 1`.

That combination is the practical shape of the server for an assistant: a bulk recipient add is the expensive call, a status read is the cheap one, and idempotency keys exist on writes so a retry never acts twice.

## What is missing

The official registry carries **no first-party Mailshake record**. Searching it returns two third-party wrappers that front the same product: `dev.cotlet/mailshake` at versions **1.0.0 to 1.0.2** and `io.usefulapi/mailshake` at versions **1.0.0 to 1.2.1**, both remote Streamable HTTP on their own hosts. The official endpoint at `api.mailshake.com/mcp` is documented by the vendor and absent from the registry. For a team deciding between them, the distinction is supply chain: one is Mailshake's own server, the others are resellers of it with their own credentials in the middle.

The second absence is the tool count. Until a signed-in account is used, the surface is the vendor's description plus the API reference, and this entry labels it that way.

## Connecting

In Claude and Claude Desktop, open **Customize -> Connectors -> Add custom connector**, enter `https://api.mailshake.com/mcp`, and choose Connect; the sign-in page is where the scopes are chosen. Free plans carry one custom connector. On Team and Enterprise an Owner adds the connector for the organization once with the same URL, and each member then connects their own Mailshake account.

Claude Code takes one command:

```bash
claude mcp add --transport http mailshake https://api.mailshake.com/mcp
```

The browser opens the Mailshake sign-in. For a client with fixed headers an API key works as `Authorization: Bearer <key>`, with the scope warning above attached to it. Disconnecting in the assistant's connector settings revokes the connection.

## Frequently asked questions

### Does the assistant need an API key?

No. OAuth is the default and the assistant never holds a credential. The key path exists for scripts and CLIs and is strictly broader, because it carries every scope.

### Can an assistant send a reply or start a campaign on its own?

Not through this server's rules. Sending a reply, starting a campaign, editing a running campaign's emails and changing who receives mail all require a single-use approval link opened by the signed-in operator within ten minutes, and the vendor states that an in-chat approval is not accepted for those changes.

### What does a change look like before it happens?

A preview object with the exact effect, a confirmation token bound to the arguments, the team and the connection, and an explicit callout when the change is large, meaning more than 100 recipients or more than 25 leads.

### Is there a free tier?

The MCP connection is part of the Mailshake account rather than a separate line item; the vendor's documentation does not publish an MCP-specific price. The rate limits above apply to every client on the account, so the practical ceiling is the hourly quota, not a plan gate on the server itself.

## See also

- [Sales and outreach tooling in the external catalog](/hermes/mcp/servers/external/) for the wider outreach shelf
- [CorpusIQ connectors](/connectors) for the read-only sources CorpusIQ connects to business accounts
- [Mailshake MCP documentation](https://api-docs.mailshake.com/v2/mcp.html) for the vendor page this entry summarises
- [Mailshake rate limits](https://api-docs.mailshake.com/v2/rate-limits.html) for the quota table
