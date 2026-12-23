---
title: "OpenGenogram Symbols MCP - 177 Genogram Symbols"
description: "Keyless MCP reference for 177 genogram symbols: meaning, how to draw each one, drawing rules, printable sheets and citations."
category: "Education / Health Reference"
stars: "0 (remote Streamable HTTP, keyless; five tools, all five driven)"
added: 2026-12-22
source: "chatmcp/mcpso issue #10506 (OpenGenogram Symbols, December 22, 2026 evening sweep); https://opengenogram.com/mcp driven 2026-12-22 over a keyless 2025-06-18 initialize, tools/list (five tools) and fifteen tools/call requests including four symbol searches, three symbol lookups, the drawing rules, the printable sheets and the citation block; opengenogram.com/notation and the official registry read the same day"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, genogram, social-work, healthcare, education, reference, cc-by, keyless, remote]
last_updated: "2026-12-22"
---

# OpenGenogram Symbols MCP

**Genograms are the family maps social workers, counsellors, nurses and family therapists draw to show who is in a household and how the relationships run. This server is the notation behind them: 177 symbols with how to draw each one, the eight layout rules, seven printable PDF sheets and ready citations, under CC BY 4.0 and with no key.**

```
Server type:   remote Streamable HTTP
Endpoint:      https://opengenogram.com/mcp
Server:        opengenogram, version 1.0.0, title "OpenGenogram Symbols"
Protocol:      2025-06-18
Auth:          none (no key, no account, no OAuth)
Tools:         5
Website:       https://opengenogram.com/notation/mcp/
Registry:      com.opengenogram/symbols 1.0.0 isLatest (published 2026-12-22)
Listed on:     the mcp.so submission queue as #10506
```

## The handshake, measured

`initialize` answered **200** keyless on protocol **2025-06-18** as **opengenogram** version **1.0.0** with `tools` capability only. `tools/list` returned **5** tools. The instructions string states the scope and the privacy rule in the server's own words: a reference for genogram symbols in Open Genogram Notation (177 symbols, CC BY 4.0), and "Do not send names or details of real families or clients: these tools only look up symbols."

## The five tools

| Tool | Required | What it returns |
|---|---|---|
| `search_symbols` | `query` | Symbols matched by name, meaning or how they look, each with id, group, meaning, how_to_draw and a URL |
| `explain_symbol` | `symbol` | One symbol in full: meaning, when_to_use, what_it_tells_you, common_mistake, an SVG link, four similar symbols and the license |
| `drawing_rules` | none | The eight layout rules, each with the reason |
| `printable_sheets` | none | Seven one-page PDF sheets, each with its PDF link and landing page |
| `cite_notation` | none | The notation's citation in APA, MLA, Chicago, AMA and BibTeX |

## Driven: five tools, fifteen calls

- `search_symbols` **divorce** returned **3**: Divorce (`relationship-divorce`, Couples, "A solid line with two slashes across it, with \"d.\" and the year"), Affair that became a couple and ended, and Remarried couple. **cut off** returned **2**: Cutoff (`emotional-estranged`, "A red line broken by two short vertical bars") and Deceased. **zigzag** returned **6**: Zigzag (heritage pattern), Hostile, Close and hostile, and the three abuse symbols. **adoption** returned **2**: Adopted child and Birth parents.
- `explain_symbol` **divorce** returned the full record: when to use ("Every marriage that ended in divorce"), what it tells the reader, the common mistake ("Erasing the marriage. The line stays, because the children still come from it."), `classic_symbol: true`, the SVG at `https://opengenogram.com/notation/svg/relationship-divorce.svg` and four similar symbols. Both the name **"Cutoff"** and the id **"relationship-divorce"** resolved to the same records, so lookup works by either form.
- `drawing_rules` returned the **8** rules with their reasons, from "One row per generation" and "Oldest child on the left" to "Never rely on color alone" and "Include a key", and a URL for the notation page.
- `printable_sheets` returned **7** sheets: symbols cheat sheet, relationship lines, couples and children, medical symbols, cultural symbols, how to read a genogram, and a blank three-generation template. The cheat sheet PDF answered **200** at **155,819** bytes and the divorce SVG **200** at **586** bytes.
- `cite_notation` returned all five formats. The citation names **GenogramAI**, Open Genogram Notation **Version 1.0.3**, Zenodo, **3 December 2026**, DOI **10.5281/zenodo.24801618**.

## Recorded defects

- **An unknown symbol resolves silently to another one.** `explain_symbol` with **"not-a-symbol-xyz"** returned no error and answered with **Distant** (`emotional-distant`) in full. A misspelled query therefore looks like a confident answer about a different symbol.
- **A one-character query returns zero results without a message.** `search_symbols` with **"a"** and `limit: 500` returned `count: 0` and an empty list.
- **An empty query is refused properly.** `search_symbols` with `query: ""` returned an `isError` result reading `"query" is required, as text.`

## Where this earns its place

This is the first guide in the tree for **genograms**. A search of the catalog index for `genogram` returns nothing. The dataset is also citable, which matters for the audience: social work programmes, counselling clinics and nursing schools need the notation and the reference list together, and the server returns the Zenodo DOI with the citation block.

The vendor page states the scope: **177** symbols (with **56** marked Classic), licensed **CC BY 4.0**, "in collaboration with GenogramAI", and the classic symbols follow the conventions in McGoldrick, Gerson and Petry. The registry lists two sibling records from GenogramAI (`com.genogramai/genogram-symbols` **1.1.0** isLatest) covering Genogram JSON validation and SVG rendering; this guide covers the symbol reference server only.

## Limits

- **Reference only.** There is no tool that draws, stores or validates a family's chart, by design: the instructions forbid sending names or details of real families.
- **Static dataset.** 177 symbols and 8 rules; the citation names notation version 1.0.3 while the server reports version 1.0.0.
- **Catalog breadth.** The useful surface is the symbol text and the PDFs, not an API over a live record.

## FAQ

### What is a genogram used for?

It is a family map drawn by social workers, counsellors, nurses and physicians to record household structure, relationships and health history. The server's drawing rules begin with one row per generation and the oldest child on the left.

### Do I need an account or a key?

No. `initialize`, `tools/list` and all five tools answered keyless.

### Can I reuse the symbols in my own material?

Yes. The notation is licensed **CC BY 4.0** and `cite_notation` returns the credit line in five formats with the Zenodo DOI.
