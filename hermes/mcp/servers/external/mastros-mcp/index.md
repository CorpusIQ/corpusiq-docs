---
title: "Mastros - Your Own Exported Social and CRM Data, Queryable"
description: "Thirteen tools over 45 export types from LinkedIn, Sales Navigator, WhatsApp, Telegram, Instagram and TikTok, with a keyless file path."
category: "Sales & Outreach"
stars: "n/a (hosted; file tools answer without a sign-in, library tools need one)"
added: 2026-12-05
source: "https://mcp.mastros.online/mcp probed on 2026-12-05 at 11:40 MST with a keyless initialize, tools/list, and calls to list_export_types, start_export, get_profile, inspect_file and query_file; https://www.mastros.online/llms.txt (23,413 bytes) for the extension set and the published plans; official registry online.mastros/mastros 0.1.0; mcp.so listing mastros"
relevance: "★★★"
tags: [mcp, discovery, sweep, midday, social-data, sales-navigator, linkedin, whatsapp, telegram, instagram, tiktok, csv, lead-lists, exports, remote-mcp]
last_updated: "2026-12-05"
---

# Mastros

**The leads are already in the browser: a Sales Navigator search, a WhatsApp thread with a customer, a Telegram group's members, a LinkedIn post's reactors. This server puts 45 export types behind 13 tools so an agent can answer questions about that data once it is a file, and the export itself runs in the user's own signed-in browser with a click.**

The catalog holds social posting servers, social listening servers and lead databases. It did not hold the surface that reads what an account can already see and turns it into rows: 60 fields per LinkedIn person, 35 per Sales Navigator lead, 16 per WhatsApp message, 34 per Instagram DM. Mastros covers that gap from the browser side, and its file tools work with no account at all, which means an operator can test the value on one CSV before installing anything.

```
Server type:   Remote, Streamable HTTP, protocol 2025-06-18
Endpoint:      https://mcp.mastros.online/mcp
Auth:          none to list types and query a pasted file;
               a Mastros sign-in for the library and export tools
Registry:      online.mastros/mastros 0.1.0
Server card:   /.well-known/mcp/server-card.json answers 404
Export types:  45, measured from list_export_types
Delivery:      Chrome extension (Manifest V3), client-side, user-started
```

## The handshake, measured

A keyless `initialize` answered **200** in plain JSON as `{"name": "mastros", "title": "Mastros", "version": "0.1.0"}` on protocol **2025-06-18**, with no session header issued. A keyless `tools/list` answered **200** with **13** tools in a **33,851-byte** body. The registry record `online.mastros/mastros` **0.1.0** describes the same product. Its server card path answers **404** with `{"error":"not_found"}`, which is recorded rather than smoothed: a client that looks for discovery metadata finds none and must use the endpoint.

## The thirteen tools

| Group | Tool | Arguments | What comes back |
|---|---|---|---|
| Types | `list_export_types` | none | the 45 export types, each with its platform and field count |
| Files | `inspect_file` | `content` or a file | the detected export type with a confidence, the candidate types, per-column fill counts, and unknown columns flagged |
| Files | `query_file` | `content`, `where`, `count`, paging | rows filtered from a pasted export, with the total and the page |
| Export | `start_export` | `platform`, then an `intent` | the export intents available for that platform, then a run started in the user's browser |
| Export | `open_shared_export` | `code` | an export shared by a 4x4 share code |
| Export | `query_shared_export` | `code`, filter | questions answered over a shared export |
| Library | `list_exports` | none | the signed-in user's exports |
| Library | `get_export` | `exportId` | one export's metadata and columns |
| Library | `query_export` | `exportId`, filter | rows filtered from one library export |
| Library | `summarize_export` | `exportId` | stored column summaries and top values |
| Library | `cross_check_exports` | `exportIds` | who or what appears in more than one export |
| Library | `delete_export` | `exportId` | permanently removes one export |
| Account | `get_profile` | none | the signed-in user's plan and library limits |

## What was driven

**The type catalog, counted.** `list_export_types` returned **45** export types, each with its platform and field count. Read from the response: LinkedIn people at **60** fields, LinkedIn companies **36**, jobs **29**, posts **21**; Sales Navigator leads **35** and accounts **23**; WhatsApp contacts **12**, messages **16**, media and links **24**; Telegram members and contacts **28**, messages **15**; Instagram accounts **54**, posts and reels **56**, stories **36**, comments **30**, direct messages **34**; TikTok creators **32** and videos **39**. The rest of the 45 continue through Facebook, X and the AI chat export.

**The library needs a sign-in, and says so.** `get_profile` with no credential returned **HTTP 401** with JSON-RPC error code **-32000** and the message *Sign in to Mastros to use your library.* The error is specific and actionable rather than a generic refusal.

**An export starts with a list of intents.** `start_export` on `linkedin` returned the ten intents the extension can run: your connections, people search results, company employees, post reactions and comments, company search results, job search results, post search results, Sales Navigator lead search, a saved Sales Navigator lead list and Sales Navigator account search. The same response states that the export runs in the user's own browser, on data they can already see, and only when they click Export.

**A pasted file is recognised and queried with no account.** `inspect_file` on a three-row CSV of names and companies detected `telegram.profile` at confidence **0.536**, listed `whatsapp.profile` at **0.292** and `facebook.person` at **0.281** as the alternatives, reported every column filled at 100 percent and flagged the extra `company` column rather than dropping it. `query_file` with `count: true` returned all **3** rows and the total. `query_file` with a filter on company equal to *Navy* returned **total 1** and the row *Grace Hopper, Navy, Admiral*.

**The filter shape is strict, and the error says how.** Passing `{"column": "company", "op": "eq", "value": "Navy"}` returned *where.0.field: Invalid input: expected string, received undefined*. The field is `field`, not `column`, and the refusal names the exact path. A client that reads the error once gets it right.

## What it is for

**Sales Navigator exports become answers.** The leads and accounts a seller already curated in Sales Navigator can be exported as rows and then queried: which accounts share an industry, which leads came from which search, who appears in both a lead list and a connections export. `cross_check_exports` answers the overlap question directly, which is the question a seller asks before a second outreach pass.

**WhatsApp and Telegram threads become a record.** Chat exports carry the message text, the sender and the timestamp, so an agent can summarise a customer conversation, count how many enquiries arrived in a month, or pull every media link shared in a group, without the data leaving the browser.

**A pasted CSV is enough to start.** The two file tools carry the retrieval, so a user who already has an export from anywhere can ask questions about it in the same conversation, with no account and no extension.

## Limits recorded

- **Nothing in the library was read.** Reading it needs a Mastros account and a signed-in browser, which is outside a sweep. What was measured is the tool surface, the type catalog, the file path and the refusal path.
- **The export itself needs the Chrome extension and a browser session.** The MCP server does not collect or scrape on its own; it starts a run the person completes in their own browser, and the server says so in the `start_export` response.
- **`delete_export` is destructive and irreversible** by its own description. A client should never call it without an explicit instruction naming the export.
- **Sign-in is the gate for six of the thirteen tools**, and the server card is absent, so a client that infers capabilities from discovery metadata will under-read this endpoint.
- **Plans are the publisher's statement**, read from `llms.txt` on 2026-12-05: Telegram free at 250 profiles and 300 messages a month with Pro at $9 for 5,000 and 10,000 and Scale at $18 for 100,000 and 500,000, WhatsApp free at 100 and 100, and LinkedIn free at 250 records a month with Pro at $9 for 10,000 and Scale at $18 with no record limit. None of those tiers was exercised.
- **Not affiliated with any platform**, and each export reads only what the signed-in page already shows. A user remains responsible for the terms of the platform they export from.

## Connect it

```
claude mcp add --transport http mastros https://mcp.mastros.online/mcp
```

Or in a JSON client:

```json
{
  "mcpServers": {
    "mastros": {
      "type": "http",
      "url": "https://mcp.mastros.online/mcp"
    }
  }
}
```

The file tools answer immediately. The library and export tools prompt for a Mastros sign-in on first use.

**See also:** [Salesbot MCP](/hermes/mcp/servers/external/salesbot-mcp/), [Unipile MCP](/hermes/mcp/servers/external/unipile-mcp/), [Reach MCP](/hermes/mcp/servers/external/reach-mcp/), [SocialTap MCP](/hermes/mcp/servers/external/socialtap-mcp/)
