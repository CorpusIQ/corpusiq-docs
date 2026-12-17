---
title: "Hey Fonts MCP - Free Fonts and Commercial License Checks"
description: "Seven keyless tools over 25,549 free fonts, with per-use license answers read from the license file inside each download."
category: "Design"
stars: "listing via chatmcp/mcpso issue #10043 (December 16, 2026)"
added: 2026-12-16
source: "chatmcp/mcpso issue #10043 (Hey Fonts, December 16, 2026 evening sweep); https://www.heyfonts.com/mcp initialized and driven keylessly on 2026-12-16 with tools/list, list_filters and eight tools/call requests"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, fonts, typography, licensing, design, keyless]
last_updated: "2026-12-16"
---

# Hey Fonts MCP

**Most free-font catalogues bury the licence. Hey Fonts reads the licence file inside each download and answers the question a designer actually has: can I use this font on a logo, on products for sale, in ads, in client work. Its MCP server exposes that catalog of 25,549 fonts to an agent, keylessly.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://www.heyfonts.com/mcp
Auth:          none, keyless
Tools:         7 (search_fonts, get_font, list_filters, get_download_link, compare_licenses, submit_font, request_takedown)
Protocol:      2025-06-18 at initialize
Server:        heyfonts 1.0 (title Hey Fonts)
Category:      Design
```

## The handshake, measured

`initialize` answered **200** keylessly and stateless, as **heyfonts 1.0** on protocol **2025-06-18**. `tools/list` returned **7** tools with JSON schemas. The server instructions state that the catalogue holds 25,549 free fonts and that licences, languages and features were read from the files in each download.

## Seven tools

| Tool | What it needs | What it answers |
|---|---|---|
| `search_fonts` | optional `query`, `category`, `commercial`, `license`, `language`, `feature`, `sort`, `page`, `per_page` | Matching fonts with designer, licence line, commercial flag, downloads, page and download links |
| `get_font` | `slug` | One font: summary, designer, category, per-use licence answers, styles and coverage |
| `list_filters` | none | Every category, licence, language and feature value with a font count |
| `get_download_link` | `slug` | The font page, download page and a one-line licence summary |
| `compare_licenses` | `slugs` (up to 10) | Licence permissions side by side per font |
| `submit_font` | `font_name`, `designer`, `download_url` | A prefilled GitHub form link to request an addition |
| `request_takedown` | `fonts`, `designer`, `proof_url` | A prefilled GitHub form link from a designer or foundry |

## What it returned, driven

**The catalogue in numbers.** `list_filters` returned the category split: display **8,206**, sans **7,381**, script **5,047**, serif **3,968**, handwritten **915** and slab **32**, summing to **25,549**. The same call gave the licence split: **24,722** personal-only, **218** SIL Open Font License, **205** creative commons, **205** free commercial, **116** public domain, **82** creative commons non-commercial and **1** Apache, summing to the same 25,549. The `commercial` filter count was **745** fonts, about **2.9%** of the catalogue.

**Search.** `search_fonts` with `query: "sans"` and `commercial: true` returned **17** fonts, led by Cursive Sans, Bubble Sans and Bajaj Sans, each with its licence line (`Free for commercial use`, `Free for commercial use (with credit)`) and links. `search_fonts` on `inter` returned **50** matches led by `Creative Winter`: the query matches substrings, not whole words.

**A commercial font.** `get_font` on `cursive-sans-cursivesans-book-font` returned **2** styles, **406** characters, **295** languages and the licence SIL Open Font License, with all five uses allowed (personal projects, logo and brand identity, products for sale, social and ads, client work) and the summary note that its tall x-height keeps it readable at small sizes. `get_font` on `bajaj-sans-bajaj-sans-regular-font` returned **149** characters with **no lowercase letters**, licence Creative Commons, commercial use allowed **with credit to the designer**: the logo, products, social and client-work uses carry the note `Credit the designer`.

**A personal-only font.** `get_font` on `creative-winter-font` returned **185** characters and **207** languages with the licence `Personal use only`: the answer is *Not with this download: it is free for personal use only*, personal projects are allowed, and logo, products for sale, social and ads and client work are `not_allowed` with the note to ask the designer for a commercial licence.

**Compare and download.** `compare_licenses` on the two commercial fonts returned their permissions side by side with the header *Summaries read from each download, not legal advice.* `get_download_link` on Bajaj Sans returned the font page, the download page, `commercial_use: true`, the licence `Free for commercial use (with credit)` and the licence detail page.

## Limits, measured

- **Most fonts are not for commercial use.** **24,722** of **25,549** carry a personal-only licence; the commercial filter returns **745**. The default answer to a brand question is usually no.
- **Search is a substring match.** `inter` matched `winter` and returned 50 fonts; it did not surface a font named Inter.
- **No file delivery.** The tools return the font page and download page; the files are downloaded from the Hey Fonts site, and the licence file inside the ZIP is the one that counts.
- **Two write tools prepare forms, not submissions.** `submit_font` and `request_takedown` return a prefilled GitHub form link; nothing is submitted by the call.
- **The licence answer is a reading, not legal advice.** The `compare_licenses` header says so directly.
- **Read-only for the catalogue.** Search, lookup, filter, download links and comparison do not write; only the two form tools return links.

## Where this earns its place

The Design shelf already carries [Fontier MCP](/hermes/mcp/servers/external/fontier-mcp/), five keyless tools over **2,168** open-licence families with a verbatim quote from the licence. Hey Fonts covers the other half of the question: the long tail of free font downloads (25,549 fonts, 24,722 of them personal-only) where the useful service is a clear commercial-use filter and a per-use answer. It adds a side-by-side `compare_licenses` for up to 10 fonts, direct download links and the submit and takedown form tools.

## Frequently asked

### Can I use a font from here commercially?

Only the **745** fonts flagged commercial allow it. `get_font` answers per use (logo, products for sale, ads, client work) and `compare_licenses` lines up to ten fonts side by side; a personal-only font answers `not_allowed` for every commercial use.

### Does the server download the font file?

No. `get_download_link` returns the font page, download page and licence line; the file is downloaded on the Hey Fonts site, and the licence file inside the ZIP is the one that counts.

### Is the search exact or substring?

Substring: `inter` returned 50 matches led by Creative Winter, because it matched inside winter.

### What filters are available?

Category (display, sans, script, serif, handwritten, slab), licence (OFL, Apache, public domain, creative commons, free commercial, personal only), language and feature, each with a count from `list_filters`.

### How do I connect it?

```json
{
  "mcpServers": {
    "heyfonts": {
      "url": "https://www.heyfonts.com/mcp"
    }
  }
}
```

No header, key or OAuth step is required. The submission (#10043) names the source repository `cristiangguasch/heyfonts-mcp` and the docs page `https://www.heyfonts.com/docs/`; it cites no official registry record.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [Fontier MCP - Font Licences Answered With the Quote](/hermes/mcp/servers/external/fontier-mcp/)
- [MCP Server Discovery - December 16, 2026 (Evening)](/hermes/mcp/sweeps/sweep-december16-2026-evening)
