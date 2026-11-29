---
title: "calendar0 MCP - Google, Outlook and iCloud in One Chat"
description: "Every Google, Outlook and iCloud account behind one MCP server, free on every plan, with an API key path for clients that cannot do OAuth."
category: "Productivity"
stars: "n/a (closed product, no public repository; the mcp.so listing was submitted by Alessandro Afloarei on 2026-11-29 and records 21 tools)"
added: 2026-11-29
source: "mcp.so listing createdAt 2026-11-29T08:04:50Z; vendor docs, assistant reference and pricing pages read 2026-11-29; OAuth chain walked 2026-11-29: keyless initialize 401 with RFC 9728 metadata on the suffixed and the bare well-known route, authorization-server metadata 200 naming a Supabase issuer, dynamic client registration 201, authorize 200 rendering the connect page"
relevance: "★★★"
tags: [calendar, scheduling, oauth, api-key, multi-account, remote-mcp, meeting-notes]
last_updated: "2026-11-29"
---

# calendar0 MCP

**Most calendar connectors in this catalog answer the same question the same way: how does an assistant see one person's Google calendar. calendar0 answers a different one, and that is why it is here. It is a calendar client first, for Mac, Windows, Linux, iOS, Android and the web, and its MCP server hands an assistant every Google, Outlook and iCloud account the person has connected rather than the single provider account a native assistant connector is limited to. The connector is included on the free plan, it is documented for six different clients, and it has a static API key path for the apps that cannot complete an OAuth flow. The trade is at the consent boundary: the OAuth grant is account-level, the scope list is empty at discovery, and the vendor states plainly that its server does not enforce a confirmation before an app changes an event.**

```
Server type:  Remote (Streamable HTTP)
Endpoint:     https://www.calendar0.app/api/mcp
Auth:         OAuth 2.1 authorization code with PKCE, dynamic client registration
              static API key via X-API-Key or Authorization: Bearer
Issuer:       https://hjktapwzexabqzytohcz.supabase.co/auth/v1 (Supabase Auth)
Scopes:       none advertised by the resource; the issuer lists openid, profile,
              email, phone, offline_access only
Product:      calendar client with AI meeting notes, tasks, booking links
Pricing:      Free 0 on every connector; Pro 5 a month billed yearly (60 a year)
              or 8 month to month; founding lifetime 49 once
Directory:    mcp.so records 21 tools; the tool list is not readable without a token
```

## The connector is free on every plan

This is worth stating first because it is rare in this catalog. Most servers that gate a workspace put the MCP surface behind a paid tier. calendar0's documentation says the opposite in one line: *"It works on every calendar0 plan, the free one included."* The free tier is not a demo shell either. It connects **three** Google, Outlook or iCloud accounts, includes **three** meeting recordings with transcripts and AI notes, quick add, booking links, the desktop and mobile apps, and **100 assistant chats** with **100 tasks**.

The paid tiers buy capacity rather than access. **Pro** is **5 a month billed yearly (60 a year, a 37 percent saving over the month to month price of 8)** and adds every calendar account instead of three, unlimited assistant chats, transcripts on every recording, unlimited tasks and frames. A **founding lifetime** option at **49 once, down from 149, limited to the first 50 people** carries Pro plus a 14 day money back guarantee. The page states prices in euros with the same amounts in dollars, and lists a support address at `alessandro@calendar0.app`, which matches the name on the mcp.so submission.

## Three calendar providers under one grant

The comparison the vendor publishes against Claude's own connectors is the argument for the server, and it is checkable in the vendor's footnotes: the native Google connector takes **one** Google account, the native Microsoft connector takes accounts **one at a time**, a work account needs an administrator's consent, Team and Enterprise take no personal account at all, and **no native connector covers iCloud**. calendar0 covers all three providers, **three accounts on Free and every connected account on Pro**, with iCloud reached through an app specific password, and it adds navigation the native connectors do not have: querying booking links and their public URLs, and pulling meeting notes and transcripts into the conversation.

For an operator with a work Microsoft 365 account, a personal Google account and an iCloud family calendar, that is one connector and one week view instead of three partial ones.

## The OAuth chain was walked to the person

The server does not hide behind an opaque gate, so the chain was followed to the point where a human is required:

- **Keyless `initialize`** answered **401** with `WWW-Authenticate: Bearer realm="mcp"` carrying a `resource_metadata` pointer, and a body of `{"error":"Authentication required","hint":"Connect calendar0 from your AI app to sign in."}`
- **`/.well-known/oauth-protected-resource/api/mcp`** answered **200** naming the resource `https://www.calendar0.app/api/mcp`, the issuer as a Supabase Auth host, bearer in a header, and a `resource_documentation` link to the connect page. The **bare** well-known route without the `/api/mcp` suffix answers the same document, which is not universal across this catalog.
- **The authorization-server metadata** at the Supabase issuer answered **200** with authorize, token, jwks, userinfo and **registration** endpoints, a code-only response type, `authorization_code` plus `refresh_token` grants, **S256** and plain PKCE, and token authentication of `client_secret_basic`, `client_secret_post` and `none`.
- **A dynamic registration POST** to `/oauth/clients/register` answered **201** with a public `client_id` and `registration_type: dynamic`, so a client can self-register without a vendor call.
- **The authorize endpoint** answered **200** rendering a page titled **"Connect an app | calendar0"**, which then asks for the sign-in. The token needs a person, and that is the boundary.

No account was created for this entry, so the **21 tools** are the directory's figure and are not restated as verified. What is verified is the transport, the discovery documents, the issuer, the registration behaviour and the consent page.

## Two gaps a client author should know before connecting

**The resource document advertises no scopes at all.** There is no `scopes_supported` in the protected-resource document, and the issuer's list carries only the generic OIDC scopes `openid`, `profile`, `email`, `phone` and `offline_access`. Nothing in discovery states that the grant covers reading calendars, writing events and reading meeting notes. Compare BrightSide Streams and Caloroo in this catalog, which publish `studio.read`, `studio.edit` or seven product scopes at the same layer: there, a client can ask for the smallest grant the job needs. Here there is one grant and it is the account, so the honest reading of an approval is "this app now acts as me on every calendar I show". The vendor says as much on its own page: *"once approved, it acts as you."*

**Confirmation before a write is a convention, not a control.** The documentation is explicit: *"Apps are asked to confirm with you before they change, move or delete an event, but whether they ask is up to the app."* Nothing at the socket refuses an unconfirmed delete. That is a normal shape for a calendar server, and it is the reason the API key path below matters for anyone who wants a hard stop rather than a polite one.

Two smaller behaviours worth having in the prompt rather than discovering in production: a **hidden calendar is not read**, so hiding a calendar is the per-calendar permission switch; and if no time zone was ever saved in Settings, the app is told so and has to ask, which is where vague scheduling answers usually come from.

## What an app can do, in the vendor's own list

The connect page enumerates the surface: see events and free time across the calendars you show, **search and read meeting notes and transcripts**, suggest meeting times, list booking links with their public URLs, create events including repeating ones, block focus time, change, reschedule and delete events, add guests, and make the same change across many events picked by date, title or guest. New events land on the default calendar unless another one is named. Guests receive the provider's usual invitations, so an agent created event looks like any other invitation to the people on it.

## The API key path is the control surface

An app that cannot complete OAuth can still connect. **Settings, then AI and apps, then API keys, then Create key** issues a key that is shown once, works only against this one address, and can be sent as `X-API-Key: <key>` or `Authorization: Bearer <key>`. Up to **10 keys** can exist at a time, each row lists when it was created and when it was last used, and **Revoke** takes effect on the next request. Every app approved through OAuth can be disconnected the same way, immediately, with no confirmation prompt.

For an operator this is the difference between a revocable credential and an identity grant: a key can be scoped to one automation, rotated on a schedule, and killed without touching the others.

## Connecting it

```json
{
  "mcpServers": {
    "calendar0": {
      "type": "http",
      "url": "https://www.calendar0.app/api/mcp"
    }
  }
}
```

The vendor documents six paths, and they differ only in the command: the Claude connector directory, the ChatGPT plugin directory, a custom connector at `grok.com/connectors` with the address pasted, `claude mcp add --transport http calendar0 https://www.calendar0.app/api/mcp` in Claude Code, `codex mcp add calendar0 --url https://www.calendar0.app/api/mcp` in Codex, and a `~/.cursor/mcp.json` entry as above in Cursor. Any other app that supports OAuth with dynamic client registration over streamable HTTP can register itself, and the vendor notes the approval page will say it does not recognise that app, so approval should follow a request the person actually made.

## Where it belongs

Beside OneCal and Secure Calendar in the scheduling group, and it earns the place on **account coverage and access terms rather than tool count**. The pattern this catalog keeps looking for is a connector that does not charge for the privilege of being connected, that names the multi-account reality most operators live in, and that gives a revocable credential when OAuth is too blunt. calendar0 does all three. The honest limits are the account-level grant, the empty scope list at discovery, and a write confirmation that lives in the client rather than the server, so the entry is filed for operators who want their calendars readable by an assistant and who are willing to hold the write side with a key and a prompt instead of a permission.
