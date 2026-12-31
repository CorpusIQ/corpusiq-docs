---
title: "Niori MCP - Interactive Slides Written as React Code"
description: "Keyless MCP that writes interactive slides as React code on a 1280x720 canvas, with an 8-tool try endpoint and a 7-day share link."
category: "Productivity"
stars: "n/a (hosted; no public server repository)"
added: 2026-12-31
source: "chatmcp/mcpso issue #11135 filed 2026-12-31T17:25:20Z by ilakli (the maker); POST https://www.niori.app/api/mcp/try and https://www.niori.app/api/mcp initialized and driven keylessly 2026-12-31 18:05Z to 18:25Z (initialize, tools/list on both, getSlideGuide, getChartSyntax, getMediaSyntax, getMathSyntax, getDiagramSyntax, createPresentation, addSlides, replaceSlide, readDeck, readSlide, plus four refusals); niori.app, /mcp, /pricing and /llms.txt read the same hour; official registry app.niori/try and app.niori/niori 1.0.0"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, midday-supplement, presentations, slides, interactive, react, jsx, keyless, remote]
last_updated: "2026-12-31"
---

# Niori MCP

**Most slide tools pour your words into a template. This one writes each slide as a React component on a 1280x720 canvas, so a slide can hold a live chart, a slider, a clickable calculator or a diagram, and the deck link is readable as its own source code. No account needed to try it: eight keyless tools return a share link that opens for 7 days and the edit key for adding and replacing slides.**

```
Server type:   Remote, Streamable HTTP (SSE responses, no session id issued)
Try endpoint:  https://www.niori.app/api/mcp/try   (8 tools, no account)
Connected:     https://www.niori.app/api/mcp       (24 tools; private tools need a personal token or Google sign-in)
serverInfo:    niori-try 1.0.0 on /api/mcp/try, niori 1.0.0 on /api/mcp, protocol 2025-06-18
Registry:      app.niori/try 1.0.0 and app.niori/niori 1.0.0 (isLatest at read 2026-12-31)
Website:       niori.app (pricing, MCP guide at /mcp, agent spec at /llms.txt)
Docs:          niori.app/llms.txt describes the deck endpoints /api/decks/{id} and /api/decks/{id}.md
```

## The handshake, measured

`POST https://www.niori.app/api/mcp/try` with a JSON-RPC `initialize` answered **HTTP 200** with no credential and no `WWW-Authenticate` header, over `text/event-stream`, as **niori-try** version **1.0.0** on protocol **2025-06-18**. No `Mcp-Session-Id` was issued. The same call to `https://www.niori.app/api/mcp` answered **200** as **niori** **1.0.0** and `tools/list` returned **24** tools with no token.

The `instructions` string on the try endpoint is the product brief: a slide is one self-contained React component on a fixed 1280x720 canvas; React hooks come from `react`; chart components are imported from `recharts` but served by the app's own implementation; `import "font:Family Name"` loads a Google Font; `import "palette:Name"` declares the deck palette; Tailwind classes cover layout, spacing, sizing, typography and neutral colours while colours use inline styles; `notes` are speaker notes and `targetDuration` is the intended time on the slide.

`https://www.niori.app/api/mcp/connect` (the signed-in endpoint) answered **401** with a full `WWW-Authenticate` header: `Bearer error="invalid_token", error_description="Connect Niori to continue.", resource_metadata="https://www.niori.app/.well-known/oauth-protected-resource/api/mcp/connect", scope="presentations"`. The protected-resource document answered **200**: resource `https://www.niori.app/api/mcp/connect`, authorization server `https://www.niori.app`, `resource_name` Niori, `scopes_supported` `["presentations"]`, `bearer_methods_supported` `["header"]`. The authorization-server document answered **200**: `authorization_endpoint` `https://www.niori.app/connect`, `token_endpoint` `https://www.niori.app/api/oauth/token`, PKCE `S256`, `token_endpoint_auth_methods_supported` `["none"]`, `client_id_metadata_document_supported` true. The bare protected-resource route without the `/connect` suffix answered **404**, as did the `/api/mcp` suffix.

## Two endpoints, one slide model

**The try endpoint, 8 tools, no account.** Five read-only syntax guides (`getSlideGuide`, `getChartSyntax`, `getMediaSyntax`, `getMathSyntax`, `getDiagramSyntax`) and three write tools:

| Tool | Arguments | What it did |
|---|---|---|
| `createPresentation` | `title` 1-200 chars, `slides` 1 to 4 objects with `code` up to 40,000 chars | Returned a share link, the expiry date and an edit key |
| `addSlides` | `editKey`, `slides` 1 to 4 | Appended slides to the end, up to 20 in total |
| `replaceSlide` | `editKey`, `slideId` (0-indexed), `code` | Replaced one slide's source in place |

The four syntax references came back at **15,003** characters for `getSlideGuide`, **5,665** for `getChartSyntax`, **2,472** for `getMediaSyntax`, **6,335** for `getMathSyntax` and **11,497** for `getDiagramSyntax`. The slide guide names **8** palettes (Frost, Parchment, Canvas, Grove, Blueprint, Slate, Ember, Dusk), **10** layouts from Cover to Closing, the `<Frame>` component that provides the 48px safe area, kicker, hairline and running footer, and one accent moment per slide.

**The connected endpoint, 24 tools.** Beyond the same five syntax guides it carries `readDeck` and `readSlide` (public, no token), then the account tools: `listMyDecks`, `createDeck`, `insertSlideCode`, `createNewSlides`, `updateSlideNotes`, `updateSlideTargetDuration`, `updatePresentationTitle`, `deleteSlides`, `listComments`, `addComments`, `replyToComments`, then the brand tools `getBrand`, `startBrandUpload`, `updateBrandImage`, `removeBrandImage`, `removeBrandFont`, `updateBrandNotes`. Annotations are set: `readDeck` and `readSlide` are `readOnlyHint: true`, and the write tools carry `destructiveHint: true` where they overwrite (`insertSlideCode`, `deleteSlides`, `updatePresentationTitle`, `updateSlideNotes`, `updateSlideTargetDuration`, `removeBrandImage`, `removeBrandFont`).

Calling `listMyDecks` on the connected endpoint with no token answered HTTP **200** with `isError: true` and the text `Listing decks needs a personal token. Create one at https://www.niori.app/profile and send it as an "Authorization: Bearer ***" header.`

## Driven calls, measured

Every call below answered HTTP **200** on 2026-12-31 between 18:05Z and 18:25Z.

- **`createPresentation`.** Title "Niori probe deck" with one slide returned: `Made "Niori probe deck" with 1 slide.`, a link `https://www.niori.app/shared/iQfTzx6gsL0Pk-Va9uH68`, `Works until: 7 Jan 2027. Signing in on that page keeps a copy for good.` and an edit key prefixed `nioe_`.
- **`addSlides`.** With that edit key and one more slide: `Added 1. It has 2 slides now` plus the same link.
- **`replaceSlide` on slide 0.** `Replaced slide 1` plus the link.
- **`replaceSlide` out of range.** `slideId: 9` returned `isError: true`, `There is no slideId 9: this presentation has slides 0 to 1.`
- **A wrong edit key.** `addSlides` with a made-up key returned `isError: true`, `That edit key opens nothing: it is mistyped, or the link expired.`
- **Too many slides in one call.** `createPresentation` with 5 slides returned `isError: true`, `Input validation error: Invalid arguments for tool createPresentation: slides: Too big: expected array to have <=4 items`.
- **The share link itself.** `GET https://www.niori.app/shared/iQfTzx6gsL0Pk-Va9uH68` answered **200** at **25,276 bytes** of HTML. The slides render inside iframes, so the page HTML carries no slide text; the source is the read path.
- **`readDeck` on the connected endpoint.** With `{"link": "<share url>"}` it returned **2,125** characters of markdown: frontmatter `title: "Niori probe deck"`, `slides: 2`, `source: anonymous-share`, `present_url`, `json_url` and `expires_at: 2027-01-07T18:02:03.476Z`, then one fenced JSX block per slide; the first block carried the text written by `replaceSlide`.
- **`readSlide`.** With `{"link": "<share url>", "slideId": 0}` it returned `# Niori probe deck (slide 1 of 2)` with the slide's JSX and a version hash (`Version: 9cc4b5c2a8317dd8`), plus the rule that a write sends that version as `baseVersion` so a concurrent edit is refused instead of overwritten.
- **A wrong argument name.** `readDeck` with `{"url": ...}` instead of `{"link": ...}` answered `isError: true`, `Input validation error: Invalid arguments for tool readDeck: link: Invalid input: expected string, received undefined`.
- **A tool that exists only on the connected endpoint.** Calling `readDeck` on `/api/mcp/try` returned JSON-RPC `-32602` `Tool readDeck not found`: the try endpoint exposes 8 tools, the connected one 24.

## Slide format and the anonymity limit

The anonymous path is capped at **20** slides per presentation, in calls of up to **4**, each slide's source up to **40,000** characters. The share link works for **7** days and anyone who opens it can read it; `expires_at` came back as `2027-01-07T18:02:03.476Z` for a deck created 2026-12-31 at 18:02Z. Signing in on the page keeps a copy.

A slide imports `Frame` from `deck`, declares a palette (`import 'palette:Blueprint';` is the technical one) and any fonts it uses; the palette sets CSS variables that Frame, charts and diagrams read. Charts take the palette accent. Speaker notes and target durations are written through the connected endpoint's tools and are left out of a public share link: the `/llms.txt` spec says a shared link's markdown omits notes, while an owner's agent link (`https://www.niori.app/a/{token}`) includes them.

The deck link shapes the vendor documents are `/present/{id}`, `/shared/{token}` and `/edit/...`, with `/api/decks/{id}.md` and `/api/decks/{id}` returning markdown and JSON, and `Accept: text/markdown` on the deck link returning the markdown. Private or expired links answer **404**.

## Pricing and what a message is

Niori's pricing page lists three plans: **Free $0**, 20 messages to start and no card; **Plus $10 a month**, 150 messages a month; **Pro $20 a month**, 450 messages a month. "A message" is one thing you ask Niori in chat, whether it changes a word or writes ten slides; editing by hand, presenting and sharing do not use messages, and unused messages do not carry over. The vendor's MCP FAQ states plainly that MCP tool calls do not use the AI message allowance, because the work runs on the user's own AI client's model. Every plan has every feature and plans differ only in message volume.

The vendor also publishes an `AI Profile` per account: the slide guide, when called with a personal token, appends the user's brand colours, fonts, logos and audience notes. Brand images and notes are readable through `getBrand` and changeable through the `updateBrand*` tools. A personal token is created at `https://www.niori.app/profile` and revoked from "Agent access" there.

## The shelf reading

The catalog carries one presentation-shelf guide: `magicslides-mcp`, a hosted connector that fills 70+ templates from a prompt and exports PPTX or PDF. The December 24 evening pass held an AI presentation maker named Slide on that shelf, and the December 7 evening pass recorded `slide` as covered by MagicSlides. Nothing in the tree treats a slide as executable code, accepts React/JSX source, renders live charts and diagrams from that source, or lets an agent read a deck link back as markdown. Niori is the first interactive-slide server in the catalog, and the keyless try endpoint is what makes it measurable: eight tools driven without an account, three of them writes to a real deck that was then read back.

## Limitations

- **Anonymous decks expire in 7 days.** The link works for anyone, the edit key is the only write credential, and a copy is kept only if someone signs in on the page.
- **20-slide cap anonymously.** Longer decks need an account and the connected endpoint.
- **Two endpoints with different tool sets.** `readDeck` and `readSlide` exist only on `/api/mcp` (24 tools); `/api/mcp/try` has 8 tools and answers `Tool readDeck not found`.
- **Private tools need a credential.** With no token the connected endpoint lists all 24 tools but `listMyDecks` answers `isError: true` with the message to create a personal token.
- **One admin surface is broad.** The connected endpoint can rename, delete slides, rewrite notes and change brand images and notes; slide writes accept `baseVersion` conflict checks, which is the guard against overwriting a teammate's edit.
- **Message limits apply to the chat, not to MCP.** A Free account's 20 messages do not cap MCP tool calls, per the vendor FAQ.
- **No public server repository.** The registry holds two entries, `app.niori/try` and `app.niori/niori`, both 1.0.0, with no repository listed.

## FAQ

### Does the Niori MCP server need an API key or an account?

No. `POST https://www.niori.app/api/mcp/try` answered `initialize` **200** with no credential as `niori-try` **1.0.0** on protocol 2025-06-18, and the eight try tools drove a real deck (`createPresentation`, `addSlides`, `replaceSlide`) without a token. The connected endpoint also lists its 24 tools with no token; only the account tools need a personal token or Google sign-in.

### What is an interactive slide in Niori?

One self-contained React function component rendered on a fixed 1280x720 canvas. The source imports `Frame` from `deck` and a palette, then plain JSX; charts come from `charts` (`BarChart`, `Bar`, `XAxis`, `YAxis`, `Grid`), formulas through a `Tex` component (KaTeX), and diagrams through `DiagramRenderer`. `createPresentation` takes 1 to 4 slides per call with code up to 40,000 characters each.

### How long does a presentation made without an account last?

Seven days. `createPresentation` returned `Works until: 7 Jan 2027` for a deck made 2026-12-31 and the deck markdown's `expires_at` read `2027-01-07T18:02:03.476Z`; signing in on the share page keeps a copy.

### How does an agent read a deck back?

`readDeck` with `{"link": "<deck url>"}` on the connected endpoint returns markdown: title, slide count, source, `present_url`, `json_url`, expiry and one fenced JSX block per slide. `readSlide` with `link` and `slideId` returns that one slide with a version hash. The vendor also documents `/api/decks/{id}.md` and `/api/decks/{id}` for direct reads, and `Accept: text/markdown` on the deck link.

### What happens if a teammate edits a slide while an agent is writing?

Slide reads return a version hash and writes accept `baseVersion` (or `baseVersions` for multi-slide operations). Niori refuses the write and returns what changed instead of overwriting it, as the vendor's MCP FAQ states.

### Do MCP tool calls spend the plan's message allowance?

No. The pricing page defines a message as one thing you ask Niori in its chat; the vendor FAQ says reading, writing and answering comments through MCP run on the user's own AI client's model and do not use Niori chat credits. Plans differ only in message volume: Free $0 (20 messages to start), Plus $10 a month (150), Pro $20 a month (450).

### Which clients does it work with?

Any Streamable HTTP MCP client. The vendor documents Claude, Claude Code, Cursor and ChatGPT: Claude Code adds it with `claude mcp add --transport http niori https://www.niori.app/api/mcp/try`, and ChatGPT reads a presentation through a read-only agent link turned on in the Share menu.

## Related guides

- [MagicSlides MCP - Presentation Generation](/hermes/mcp/servers/external/magicslides-mcp)
- [Mowgli MCP](/hermes/mcp/servers/external/mowgli-mcp/)
- [FigureDeck MCP - FHFA Loan Limits and Mortgage Math](/hermes/mcp/servers/external/figuredeck-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
