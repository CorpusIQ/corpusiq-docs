---
title: "XO English Corpus MCP - 4.84M Timestamped English Lines"
description: "Four local tools search 4.84M timestamped TV, film, TED and book lines with register share, timestamps and phrase comparison."
category: "Content & Research"
stars: "chatmcp/mcpso issue #10331, December 20, 2026"
added: 2026-12-20
source: "chatmcp/mcpso issue #10331 (XO English Corpus, December 20, 2026 midday sweep); github.com/xoenglish/xoenglish-mcp cloned and driven over stdio on 2026-12-20 (initialize, tools/list, two tools/call); registry io.github.xoenglish/xoenglish-mcp 1.0.1 published 2026-12-20T12:42:31Z; the repository README read the same day"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, midday, english, corpus, language, education, stdio, local, npm, keyless]
last_updated: "2026-12-20"
---

# XO English Corpus MCP

**A local stdio server over a 4.84 million line English corpus: search across TV series, films, TED talks and speeches and classic books, with a four-register frequency split, exact episode timestamps and a side-by-side phrase register comparison. No key for the three corpus tools.**

```
Server type:   Local, stdio (Python 3.8+ stdlib, or Node 18+ via npx github:xoenglish/xoenglish-mcp)
Install:       python3 src/xoenglish_mcp/server.py, or node bin/xoenglish-mcp.mjs
Auth:          None for 3 tools; optional XO_API_KEY for playable scene streams
Tools:         4 (search_english_corpus, search_work_quotes, compare_phrase_registers, find_playable_scenes)
Registry:      io.github.xoenglish/xoenglish-mcp 1.0.1 isLatest (published 2026-12-20T12:42:31Z)
Category:      Content & Research
License:       MIT
```

## The handshake, measured

Starting `python3 src/xoenglish_mcp/server.py` from a clone of `github.com/xoenglish/xoenglish-mcp` and sending `initialize` over stdio returned serverInfo `xoenglish-mcp` version **1.0.0**. `tools/list` returned **4** tools:

| Tool | Key needed | What it does |
|---|---|---|
| `search_english_corpus` | No | Search the corpus with a morphological and pronoun-slot engine, returning the four-register frequency distribution, timestamped examples and links |
| `search_work_quotes` | No | Search dialogue lines with exact MM:SS timestamps inside one TV series, film, TED talk or novel |
| `compare_phrase_registers` | No | Compare 2 to 5 synonyms side by side across the four registers |
| `find_playable_scenes` | Optional XO_API_KEY | 15 to 180 second playable scenes, falling back to timestamped search without a key |

## What the corpus tools returned

- `search_english_corpus` for "give someone the benefit of the doubt": **40** attested lines; Register Diagnosis `Balanced multi-register expression (50% TV/Film, 5% Speeches, 45% Books)`; TV Series **18** lines (45.0%), Movies **2** (5.0%), Speeches & TED Talks **2** (5.0%), Classic Books **18** (45.0%). Examples carried exact timestamps: `Suits S03E09 @ 34:15` and `Ugly Betty S01E12 @ 05:52` among them, each with its line id and a link to the episode page.
- `compare_phrase_registers` for `["figure out", "ascertain"]`: `figure out` **4,150** hits (TV 1,806, Film 458, TED/Speeches 1,735, Books 151; 55% TV/Film, 42% Speeches, 4% Books), read as a balanced multi-register expression; `ascertain` **2,783** hits (TV 26, Film 11, Speeches 34, Books 2,712; 97% Books), read as predominantly literary and to be used sparingly in casual chat.
- Both calls answered in about 40 seconds from this host (40.5 s each, timed); the local server queries the corpus service at xoenglish.com, so a client timeout below a minute will fail.

## Limits, measured

- Two of the four tools (`search_english_corpus` and `compare_phrase_registers`) were driven; `search_work_quotes` and `find_playable_scenes` were listed but not called.
- Playable scene streams need an optional `XO_API_KEY`; without it `find_playable_scenes` falls back to the free timestamped search.
- Zero dependencies: Python standard library or Node 18+, no install step beyond the checkout or the npx command.
- The repository also ships an `.mcpb` bundle and an agent skill zip in its v1.0.1 release.

## Where this earns its place

The catalog carried no English-language corpus entry; its language entries are translation, terminology and writing tools. XO English is the first searchable corpus in the tree, and the thing it measures is the useful one for a writer or an editor: which register a phrase actually lives in, and real lines with episode timestamps behind it. The register study it cites is published with a CC BY 4.0 replication dataset (Zenodo DOI 10.5281/zenodo.25446315).

## Verification

- stdio `initialize` answered `xoenglish-mcp` version 1.0.0; `tools/list` returned 4 tools.
- Two keyless calls answered: `search_english_corpus` (40 lines, four-register split, timestamps) and `compare_phrase_registers` (4,150 against 2,783, 97% Books for the second).
- Official MCP Registry `io.github.xoenglish/xoenglish-mcp` 1.0.1, published 2026-12-20T12:42:31Z, isLatest; release v1.0.1 carries the `.mcpb` bundle and the skill zip.
- Repository github.com/xoenglish/xoenglish-mcp is MIT; no account was created and no key was set.

## Frequently asked

### Do I need an API key to search the corpus?

No. `search_english_corpus`, `search_work_quotes` and `compare_phrase_registers` answered without a key; a key is optional for the playable scene streams.

### Where do the sentences come from?

The server describes a corpus of 4.84M+ authentic, timestamped English lines across TV shows, movies, TED talks and classic books. Each example reads back as a title, a season and episode, a timestamp and the line text.

### What is the four-register distribution for?

It tells you whether a phrase belongs in conversation, film, speeches or literary prose. `figure out` came back 55% TV/Film against `ascertain` at 97% Books in the same call.

### Which runtime does it need?

Python 3.8+ with the standard library (no pip packages), or Node 18+ via `npx -y github:xoenglish/xoenglish-mcp`.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 20, 2026 (Midday)](/hermes/mcp/sweeps/sweep-december20-2026-midday)
