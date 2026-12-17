---
title: "A1 Gallery MCP - Real Website Design References for Agents"
description: "Twenty-three OAuth-gated tools over 1,500+ real websites with measured type, spacing, radius and colour tokens."
category: "Design"
stars: "listing via mcp.so feed, December 17, 2026"
added: 2026-12-17
source: "mcp.so /feed card /servers/a1-gallery (December 17, 2026 night sweep); https://www.a1.gallery/api/mcp answered HTTP 401 with a WWW-Authenticate resource_metadata pointer on 2026-12-17; protected-resource and authorization-server documents read 200; github.com/a1-gallery/a1-mcp README read the same day"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, design, web-design, references, oauth]
last_updated: "2026-12-17"
---

# A1 Gallery MCP

**Ask for a website reference and get structured JSON back instead of pasting screenshots. A1 is a hand-curated gallery of real websites, captured at full length, split into pages and sections, and measured off the rendered page: type sizes, spacing, radius, container width and palette.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://www.a1.gallery/api/mcp
Auth:          OAuth 2.1 with PKCE and dynamic client registration
Tools:         23 (21 read-only, 2 board tools)
Registry:      gallery.a1/a1-gallery (Official MCP Registry)
Category:      Design / Media & Design
```

## The handshake, measured

A keyless `initialize` at `https://www.a1.gallery/api/mcp` answered **HTTP 401** with `WWW-Authenticate: Bearer realm="A1 Gallery MCP", resource_metadata="https://www.a1.gallery/.well-known/oauth-protected-resource"`. The protected-resource document answered **200** naming the resource `https://www.a1.gallery/api/mcp`, the authorization server `https://www.a1.gallery` and the single scope `mcp`; the same document answered at the bare route and at the `/api/mcp` and `/mcp` suffixed routes.

The authorization-server metadata answered **200**: issuer `https://www.a1.gallery`, `authorization_endpoint` `/api/auth/authorize`, `token_endpoint` `/api/auth/token`, a `registration_endpoint` (`/api/auth/register`), `introspection_endpoint`, `jwks_uri`, `authorization_code` and `refresh_token` grants, PKCE `S256` only, token-endpoint auth `none`, `client_secret_basic` and `client_secret_post`, and the scope `mcp`.

The sibling route `https://www.a1.gallery/mcp` answered **405 Method Not Allowed** to a POST, so `/api/mcp` is the working transport URL.

## Twenty-three tools

The repository README lists them: **21 read-only** tools annotated `readOnlyHint: true`, plus two board tools (`save_to_board`, `remove_from_board`) that change only the signed-in person's own boards. The live tool list comes back from `tools/list` after OAuth.

| Group | Tools | What they answer |
|---|---|---|
| Brief | `get_design_brief`, `compare_websites` | One call for a brief like "dental clinic homepage": five real example sites with measured design, plus the type sizes, widths, radius, fonts and accent colours sites like it use. Compare 2 to 4 sites side by side. |
| Websites | `search_websites`, `browse_websites`, `get_website`, `get_similar_websites`, `get_recently_added`, `get_design_filters` | Keyword search with taxonomy aliases ("SaaS", "fintech", "brutalist"), filter-only browsing, one site's fonts, colours, styles, technologies, creator and measured summary, inspiration clusters and the full filter taxonomy with counts. |
| Sections | `search_sections`, `get_website_sections`, `analyze_section_content`, `analyze_design_tokens` | Search inside section copy, every section for a site, content patterns across sections, and aggregate measured values as p25 / median / p75 for heading size, body size, scale ratio, padding, container width, radius, common typefaces and accent colours. |
| Pages | `search_pages`, `get_website_pages` | One page type across the gallery (every pricing page, every about page), full-text searchable. |
| Fonts and creators | `browse_fonts`, `get_font`, `find_font_pairings`, `browse_creators`, `get_creator` | Fonts by classification, licence or the category of site using them; real pairings; designers and studios. |
| Boards | `list_boards`, `get_board`, `save_to_board`, `remove_from_board` | The signed-in person's boards, and saving or removing websites by slug. |

## What the gallery holds

Per the README: **1,500+** sites, **9,500+** captured sections, full-page captures, **680+** fonts, and the designers and studios who made them. Every site is captured at full length, split into its interior pages and its individual sections, then measured:

> You get the type sizes, spacing, radius, container width and palette taken off the rendered page - not guessed from a picture.

Aggregates report quartiles rather than averages, because design values are long-tailed: one site with a 180px hero heading would drag a mean somewhere useless. When a slice is thin the response carries `lowSample: true` and reports raw counts instead of percentages.

## Access and install

Access is free with an A1 account at **30 tool calls a week**; A1 Pro raises that to **2,000 a day** with a higher per-minute allowance. Your client opens a browser to sign in on first connect. Examples from the README:

```bash
claude mcp add --transport http a1 --scope user https://www.a1.gallery/api/mcp
codex mcp add a1 --url https://www.a1.gallery/api/mcp
```

```json
{
  "mcpServers": {
    "a1": {
      "url": "https://www.a1.gallery/api/mcp"
    }
  }
}
```

A Claude Code plugin and skills are published in the same repository (`/plugin install a1-gallery --marketplace a1-gallery/a1-mcp`; `npx skills add a1-gallery/a1-mcp`).

## Limits, measured

- **No anonymous access.** A keyless `initialize` is **HTTP 401**; every client needs the OAuth sign-in first.
- **Use `/api/mcp`.** The `/mcp` route answered **405** to a POST.
- **Weekly, not daily, on the free tier.** **30** tool calls a week on a free account; **2,000 a day** on A1 Pro.
- **Board limits on free.** `save_to_board` notes free plan limits apply; the repository README does not print the number.
- **Two write tools only.** The other **21** are read-only; `save_to_board` and `remove_from_board` touch only the signed-in person's boards.
- **Third-party content is flagged untrusted.** The tool descriptions mark site descriptions and section copy as untrusted external data.
- **The server is closed-source.** The repository holds the manifest and docs (MIT); the server is hosted at a1.gallery.

## Where this earns its place

The Design shelf already carries [Design Context Bridge MCP](/hermes/mcp/servers/external/design-context-bridge-mcp) (Figma-to-code), [CoDesign MCP](/hermes/mcp/servers/external/codesign-mcp) (editable design engine), Codepic (hand-drawn diagrams) and Mowgli (product canvas). A1 is the catalog's first reference gallery: real live websites with the values measured off the page, queryable as structured JSON, with aggregate quartiles and a `lowSample` flag rather than a table of links.

## Frequently asked

### Can an agent use it without signing in?

No. Keyless `initialize` returns **HTTP 401** with a `WWW-Authenticate: Bearer realm="A1 Gallery MCP", resource_metadata="..."` header, and the authorization-server metadata advertises a registration endpoint for dynamic client registration.

### What is the difference from a design-to-code tool?

A reference answers "what do sites like mine actually do": type scale, spacing, radius, container width, palette and pairings across real sites. A design-to-code tool converts a Figma file you already have.

### How many calls does the free account get?

**30** tool calls a week on a free A1 account; A1 Pro is **2,000** a day.

### What does "lowSample" mean?

For a narrow slice the aggregate reports raw counts instead of percentages and sets `lowSample: true`, so the agent can say "here are four examples" rather than inventing a norm.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [Design Context Bridge MCP - Figma-to-Code for Hermes](/hermes/mcp/servers/external/design-context-bridge-mcp)
- [MCP Server Discovery - December 17, 2026 (Night)](/hermes/mcp/sweeps/sweep-december17-2026-night)
