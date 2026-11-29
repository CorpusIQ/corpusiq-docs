---
title: "BrightSide Streams MCP - Podcast Studio With a Draft"
description: "Three OAuth endpoints at one host: read-only, the full connector, and a variant that adds AI artwork, with edits landing on a draft and publishing waiting for approval."
category: "Media and Content Operations"
stars: "n/a (closed product, no public repository; the mcp.so listing carries datePublished 2026-11-28 under BrightSide Media LLC)"
added: 2026-11-28
source: "mcp.so listing datePublished 2026-11-28, brand plus vendor pages read the same day; the OAuth chain walked on 2026-11-28: keyless initialize 401 on all three addresses with RFC 9728 resource metadata, authorization-server metadata 200, dynamic client registration 201 with a client_id, authorize endpoint 200 rendering the consent page"
relevance: "★★★"
tags: [podcast, video, media, oauth, remote-mcp, publishing-approval, hosted-studio]
last_updated: "2026-11-28"
---

# BrightSide Streams MCP

**Almost every media connector in this catalog makes the same promise in the same shape: give the assistant the studio and let it act. BrightSide Streams ships the opposite default and it is the reason the entry exists. The connector is published three times at three addresses, the narrowest is read-only, the widest adds image generation, and the actions that leave the building - publishing, posting, scheduling, sending - are described by the vendor as waiting for the operator's yes, with every edit landing on a draft that can be undone. For an operator handing a chat client a podcast feed, that is the design decision that matters, and it is visible at the protocol layer: three endpoints, three different scope sets, one host.**

```
Server type:  Remote (Streamable HTTP), three addresses at one host
Endpoints:    https://brightsidestreams.com/mcp            the connector
              https://brightsidestreams.com/mcp/readonly   read only
              https://brightsidestreams.com/mcp/full       connector plus AI pictures
Auth:         OAuth 2.1, authorization code with PKCE S256, dynamic client registration
Scopes:       studio.read, studio.edit, studio.schedule, studio.publish, studio.crew
              (plus studio.create required by /mcp/full)
Product:      browser studio for podcasts and live shows, priced by studio time
Pricing:      30 minutes free, then 5 h $9.99, 12 h $19.99, 40 h $39.99, yearly -17%
Directory:    mcp.so lists 56 tools; the tool list is not readable without a token
```

## The three addresses are the product

Each address answered a keyless `initialize` with **401** and a different `scope` in its `WWW-Authenticate` header:

| Address | Scope demanded at the socket |
|---|---|
| `/mcp/readonly` | `studio.read` |
| `/mcp` | `studio.read studio.edit studio.schedule studio.publish studio.crew` |
| `/mcp/full` | `studio.read studio.edit studio.schedule studio.publish studio.crew studio.create` |

The vendor's own connect page names what the split is for. The connector covers **episodes, transcripts, clips, planner, destinations and show numbers**, and it states that *"edits land on a draft with undo; publishing, posting and sending wait for your yes."* The full variant adds **AI pictures, episode cover options, a background swap and effects on a draft**, and past the daily free allowance a picture **spends credits and waits for approval**. The read-only variant is aimed at teams and at anyone starting carefully. For a workspace where one person owns the feed and several people ask questions about it, that is three different grants rather than one switch.

## The OAuth chain was walked

The server does not hide behind an opaque gate, so the chain can be followed to the point where a person is required:

- **Keyless `initialize`** on all three addresses answered **401** with an RFC 9728 header naming `resource_metadata` for that address, the realm **BrightSide Streams**, and the scope string above.
- **`/.well-known/oauth-protected-resource/mcp`** answered **200** naming the resource `https://brightsidestreams.com/mcp`, the authorization server as the same host, **five** supported scopes, bearer in a header, and both a privacy and a terms URI.
- **`/.well-known/oauth-authorization-server`** answered **200** with a code-only response type, **S256** as the only challenge method, grants `authorization_code` and `refresh_token`, and four endpoints: authorize, token, register and revoke. Token authentication accepts `none`, `client_secret_basic` and `client_secret_post`.
- **A dynamic registration POST** to `/oauth/register` with a redirect URI, the code grant and `token_endpoint_auth_method: none` answered **201** and issued a `client_id` (`bsk_Hy46l0yyOQMC-a3sQ0QYAw`) with an issued-at stamp. A client can therefore self-register with no human and no vendor call.
- **The authorize endpoint** answered **200** rendering the consent page, whose title read **"Connect an app · BrightSide Streams"**. The token needs a person, and that is the boundary.

No account was created for this entry, so the 56-tool surface is the directory's figure and is not restated as a verified count. What is verified is the transport, the scope model, the registration behaviour and the consent page.

## One metadata defect worth knowing before you connect

**The base protected-resource document advertises five scopes and `/mcp/full` demands a sixth.** The document at `/.well-known/oauth-protected-resource/mcp` lists `studio.read`, `studio.edit`, `studio.schedule`, `studio.publish` and `studio.crew`; the socket at `/mcp/full` answers with `studio.create` appended. A client that builds its authorization request from the advertised document and then connects to `/mcp/full` has requested one scope too few at the moment of consent, and the failure will appear as a permission error after the operator has already approved. Connect `/mcp/full` with `studio.create` in the request, or read the scope string off the 401 header rather than off the discovery document.

## What the product is, in the operator's terms

The studio runs in the browser and runs live shows as well as recordings. The pricing page sells **studio hours**, not platform counts, on the stated grounds that nearly every show streams to two or three destinations and a platform count taxes the operator twice for the same hour. The published tiers are **30 minutes free with no card, 5 hours for $9.99, 12 hours for $19.99 and 40 hours for $39.99**, up to **240 studio hours a month**, yearly billing at **17 percent off**, and three commitments a podcast operator will check first: **full 1080p**, **your recordings are yours**, and **never cut off mid-show**. The studio carries an **AI director, backdrops, chapters and a finished episode**, which is the work the connector is meant to expose to a chat client: find a moment, tighten an episode on its draft, cut clips, book a recording, check the multistream destinations.

```json
{
  "mcpServers": {
    "brightsidestream-connector": {
      "type": "http",
      "url": "https://brightsidestreams.com/mcp"
    },
    "brightsidestream-readonly": {
      "type": "http",
      "url": "https://brightsidestreams.com/mcp/readonly"
    }
  }
}
```

## Where it belongs

Beside the video and podcast tooling already in this catalog, and it earns the place on **the grant, not the feature list**. A media operator's risk is not that the assistant cannot edit; it is that the assistant edits the published feed while nobody is watching. Three addresses with three scope sets, draft-with-undo semantics, and approval gates on the actions that leave the building are the shape this catalog keeps recommending and rarely finds shipped as the default. The honest limit is that everything past the transport is documented rather than driven here: no account was created, so tool names, tool count and the exact approval prompts come from the vendor's pages, not from a session.
