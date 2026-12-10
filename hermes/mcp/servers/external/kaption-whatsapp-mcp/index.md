---
title: "Kaption WhatsApp MCP - Your Own Number, With Limits"
description: "Search, summarise and reply to personal WhatsApp through WhatsApp Web on your own computer, with paced sending, no bulk tools and a code-based sign-in."
category: "Communication & Email"
stars: "n/a (hosted endpoint; 30 days of Business free, then a credit allowance by plan)"
added: 2026-12-09
source: "the mcp.so /feed card for kaption-whatsapp-mcp created 2026-12-09T19:40Z and its detail page read at 21:25 MST; https://kaptionai.com/mcp/, https://kaptionai.com/whatsapp-mcp-safety/ and https://kaptionai.com/pricing/ read the same hour (capability, safety model, credits, prices); POST initialize on https://mcp.kaptionai.com/mcp answering 401 with a scope-bearing challenge; the protected-resource and authorization-server documents read at 200"
relevance: "★★"
tags: [mcp, discovery, sweep, evening, whatsapp, messaging, personal-number, oauth, send-limits, privacy, scheduling, remote-mcp]
last_updated: "2026-12-09"
---

# Kaption WhatsApp MCP

**The business case for reading WhatsApp with an assistant is easy and the risk case is easier: the tools that promise bulk messaging are the tools that get a number restricted. Kaption is built the other way round - it connects your own number through WhatsApp Web on your own computer, has no bulk tool, and stops sending before WhatsApp does.**

The product is a voice-note transcriber and WhatsApp assistant for Mac, Windows and the browser; the MCP server is a remote endpoint that exposes the same chats to Claude, ChatGPT, Cursor or any client, while Kaption is running. The stated limits are the design: paced sending, no broadcast, only chats where the other person has already written first.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://mcp.kaptionai.com/mcp
Auth:          OAuth 2.1 authorization code (PKCE S256), code delivered on WhatsApp
Issuer:        https://mcp.kaptionai.com
Scopes:        kaption:access
Price:         30 days of Business free; then credits - Free 100, Pro 1,000, Business 2,000 a month
```

## The handshake, measured

`POST https://mcp.kaptionai.com/mcp` with a JSON-RPC `initialize` and no credential answered **401** with `content-type: application/problem+json`, a scope-bearing challenge and a complete body to bootstrap from:

```text
WWW-Authenticate: Bearer realm="OAuth",
  resource_metadata="https://mcp.kaptionai.com/.well-known/oauth-protected-resource/mcp",
  scope="kaption:access"
{"error":"invalid_request","error_description":"Missing bearer token. Authorize via OAuth using the resource metadata URL.",
 "resource_metadata":"https://mcp.kaptionai.com/.well-known/oauth-protected-resource/mcp",
 "type":"https://mcp.kaptionai.com/docs/api#errors-authentication_required","status":401,"code":"authentication_required"}
```

The protected-resource document at that path answered **200** naming the resource `https://mcp.kaptionai.com/mcp`, the authorization server `https://mcp.kaptionai.com`, the one scope `kaption:access`, `bearer_methods_supported: ["header"]` and `resource_name: "Kaption AI"`.

The authorization-server document answered **200** with authorization code plus refresh-token grants, PKCE **S256** only, a dynamic **registration** endpoint, a revocation endpoint sharing the `/token` path, `token_endpoint_auth_methods_supported` of `client_secret_basic`, `client_secret_post` and `none`, `authorization_response_iss_parameter_supported: true` and `client_id_metadata_document_supported: false`. That is a complete flow - a client can register, authorise, refresh and revoke without a support ticket.

## What the connector can do

The publisher describes the surface; the endpoint publishes no tool list without a token, so this is declared.

| Area | What is available |
|---|---|
| Read chats | Search messages across chats, summarise a conversation or a group, read voice-note transcripts and translations the product already produced |
| Find people | Look up a contact, a number or the address someone sent last week |
| Schedule | Set a reminder, schedule a message to be sent later, snooze a chat |
| Send | One message, from your own number, after your confirmation - and only if sending from this computer is enabled |
| Reports | The tutorial set shows a daily briefing to Slack, a weekly WhatsApp report to Sheets and Notion, and a CRM sync to HubSpot, each composed by the assistant from chat data |

## The safety model, which is the reason to read this entry

The vendor's safety page is unusually explicit, and it is the part that matters for anyone connecting a personal number:

- **No bulk or broadcast tool exists.** There is no send-to-many surface to misuse, so the worst case is a bad single message rather than a campaign from a personal number.
- **Sending is paced, and the same text will not go to more than two chats in seven days.** That alone removes the pattern WhatsApp's own abuse detection looks for.
- **The connector only writes to chats where the other person has already written.** An assistant cannot open a conversation with a stranger from the number.
- **Nothing runs unless Kaption is open on your computer** with WhatsApp Web linked; scheduled tasks need the computer on.
- **Two switches decide the write path**: sending from this computer at all, and whether the assistant may act without you confirming. The tutorials ship with the assistant drafting and waiting for an OK.
- **Sign-in is a code sent on WhatsApp**, not a password typed into the assistant, so possession of the phone is part of the grant.

## Why this matters for operators

- **The alternative is the unofficial gateway pattern, and it is fragile.** A library that drives WhatsApp Web can read everything and send anything, which is exactly the profile that gets numbers banned. A connector with a smaller surface is a better answer for a business that answers customers from a personal number.
- **It is not the Business API.** [WhatsApp Business Tools MCP](/hermes/mcp/servers/external/whatsapp-business-tools-mcp/) is the official platform surface with templates and business verification; Kaption is the personal number you already answer, with no Business API and no verification step.
- **The useful work is triage, not sending.** "Which chats have I not answered since Friday", "find the address Maria sent last week", "summarise the sales group" - three questions that consume an operator's morning and need read access plus a summary, not a send tool.
- **The credit model makes cost legible.** Credits are the MCP calls, counted per plan, so a weekly report costs a predictable slice rather than an open-ended subscription.

## Limits recorded

- **Nothing was authenticated and nothing was driven.** The OAuth flow needs a phone, a WhatsApp account and the desktop app; the tool surface above is the publisher's, and the measured facts are the refusal and the two discovery documents.
- **The tool list is unpublished.** The mcp.so listing carries no tool table and the endpoint refuses enumeration, so no tool names or parameter schemas are claimed here.
- **A personal number remains a personal number.** The vendor is explicit that no WhatsApp MCP can guarantee a number will not be restricted; what this one does is avoid the behaviours that cause it.
- **It depends on your computer.** Cloud MCP has to be switched on in Kaption and the machine has to be awake for scheduled tasks, which rules out a fully hosted deployment.
- **Credits, not seats.** Free **100** a month, Lifetime local AI **100**, Pro **1,000** (**US$11.99** a month, **US$8.99** a month billed yearly), Business **2,000** with two numbers plus **1,000** per extra number (**US$19.99** a month, **US$14.99** billed yearly), Business Agent **4,000**; the first **30** days are Business with no cap.
- **Vendor figures are vendor figures.** The page reports **50,000+** users and **4.8** of 5 from **5,500+** Chrome Web Store reviews; neither was verified here.

## Connect it

```bash
claude mcp add --transport http kaption-whatsapp https://mcp.kaptionai.com/mcp
```

Or let Kaption do it: open AI Connectors (MCP) > Add an assistant > Claude or ChatGPT, which copies the address and opens the client. Sign in with the code Kaption shows, or with your phone number, then complete the consent screen.
