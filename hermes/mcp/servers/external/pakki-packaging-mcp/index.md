---
title: "Pakki MCP - US Flexible Packaging Brand Directory"
description: "Keyless MCP over four source-backed directories of 50 US consumer brands each, with packaging format, evidence, source URL and review date."
category: "Packaging / Brand Data"
stars: "n/a (hosted remote Streamable HTTP, keyless, 3 read-only tools)"
added: 2027-01-02
source: "mcpservers.org sitemap shard servers/21 addition read 2027-01-02T10:01Z (slug pakki-ai-mcp); POST https://pakki.ai/api/mcp initialize 200 as pakki-packaging-directory 1.0.0 and tools/list 3 tools; three tools/call driven the same hour; registry.modelcontextprotocol.io returned no record"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, packaging, flexible-packaging, brands, directory, evidence, keyless]
last_updated: "2027-01-02"
---

# Pakki MCP

**A small, honest source-backed directory: four lists of 50 US consumer brands each - pet food, coffee, compostable or recyclable, snacks - with the packaging format observed, the evidence sentence, the source URL and the date the source was reviewed. Every answer carries Pakki's own evidence labels and the boundary that a packaging observation is not a buying signal.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://pakki.ai/api/mcp
Auth:          none
Tools:         3, all read-only
serverInfo:    pakki-packaging-directory 1.0.0, title "Pakki Packaging Brand Directory"
Registry:      no record found on registry.modelcontextprotocol.io
Vendor:        pakki.ai (lists at pakki.ai/lists, docs pakki.ai/mcp)
```

## The handshake, measured

`POST https://pakki.ai/api/mcp` with a JSON-RPC `initialize` and no credential answered **HTTP 200** as **pakki-packaging-directory 1.0.0**, website `https://pakki.ai/mcp`.

The initialize `instructions` set the working rule: use `search_brands` to find brands, **always cite each result's `sourceUrl` and `reviewedAt`**, directory inclusion is not evidence of purchase intent, and call `get_evidence_policy` before drawing conclusions.

`tools/list` answered **HTTP 200** with **3** tools:

| Tool | What it returns |
|---|---|
| `list_directories` | Each directory's id, entry count, last update, web page URL and CSV download URL |
| `search_brands` | Brand search by name, category or packaging format (for example valve bag, stand-up pouch, compostable); every keyword must match; each row carries the evidence sentence and source URL |
| `get_evidence_policy` | The Observed / Derived / Inferred / Unknown labels and what public packaging evidence cannot prove |

## Driven: three calls on 2027-01-02

- **`list_directories` returned 4 directories, 50 entries each**: `us-pet-food-brands-flexible-packaging` (modified 2026-11-19), `us-coffee-brands-flexible-packaging` (2026-11-19), `us-compostable-recyclable-packaging-brands` (2026-11-19) and `us-snack-brands-flexible-packaging` (2026-12-29). Each carries a `pageUrl` on pakki.ai/lists and a `.csv` download URL. The response also carries a notice and a "moreFromPakki" pointer to the vendor's paid product.
- **`search_brands` `{"query": "coffee", "limit": 3}` matched 56 rows.** The first three: **1000 Faces Coffee** (specialty coffee roaster; "Branded coffee valve bags and retail pouches"; reviewed 2026-09-06), **Atomic Coffee Roasters** ("12-oz retail bags and 5-lb bulk coffee bags"), and a third roaster row - each with a `sourceUrl` on the brand's own site and a `directoryUrl` back to the list page.
- **`search_brands` `{"query": "compostable", "limit": 3}` matched 32 rows**, starting with **Baja Naturals** (kelp-based dog treats, "Compostable flexible pouch", reviewed 2026-08-21) and **California Dog Kitchen** (fresh-frozen dog food, "Compostable retail bags and durable shipping bags").
- **`get_evidence_policy`** returned four labels - **Observed** (the cited source directly supports the observation), **Derived** (calculated from inputs), **Inferred** (a reasoned interpretation needing confirmation), **Unknown** (the evidence does not establish the fact; unknown is not an observed mismatch) - and the boundaries: an observation date records when a source was reviewed, not when a brand adopted a format; packaging appearance does not establish laminate composition, barrier performance, certification, machine compatibility, order volume or purchasing intent; directories are curated examples, not a representative market sample; inclusion does not imply a partnership, endorsement or verified contact.

## Limits, caveats and defects

- **Curated, not a market sample.** The vendor says so itself: 4 lists of 50, "curated examples", counts should not be presented as adoption rates.
- **Evidence labels are coarse.** Some rows state a packaging format the source page shows; the label discipline is the guard, and every row links a `sourceUrl` and a `reviewedAt` date.
- **`search_brands` is an AND match over keywords.** The description says every keyword must match, so a two-word query narrows quickly.
- **The response advertises a paid product.** `list_directories` returns a `moreFromPakki` block pointing at pakki.ai/packaging-sales-intelligence for factory-fit scoring, dated buying signals and verified procurement roles - outside the MCP.
- Most list entries were last modified 2026-11-19; the snack list 2026-12-29.

## FAQ

### Is Pakki MCP free?

Yes. `initialize`, `tools/list` and the three `tools/call` requests answered **HTTP 200 without a credential**.

### What do the four directories cover?

US pet food brands, coffee brands, snack brands, and brands using compostable or recyclable flexible packaging - 50 entries each, with the observed packaging format and a source URL per brand.

### Can I treat a brand in the list as a lead?

No, and the server says so in its own notice: inclusion only confirms an official brand source showed flexible packaging on the observation date; it does not establish purchase intent, an open supplier search, order volume, laminate structure or a verified contact.

## See also

- [Pakki packaging lists](https://pakki.ai/lists) - the public list pages behind the directories
