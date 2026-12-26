---
title: "Chroma Audio Suite MCP - VST Plugin Catalog and Chains"
description: "Keyless MCP catalog of 38 audio plugins: search VST3 and AU effects, build mixing chains, quote bundles and read SHA-256 proofs."
category: "Content"
stars: "0★ the MCP repository (created 2026-12-18); hosted keyless Streamable HTTP, read-only"
added: 2026-12-26
source: "mcp.so submission queue issue #10789 (Chroma Audio Suite, io.github.haidood/chroma-audio-mcp); POST initialize, tools/list and 12 tools/call requests on https://chroma-cdn.chromaaudio.workers.dev/mcp read 2026-12-26 between 18:05Z and 18:25Z; the repository github.com/haidood/chroma-audio-mcp (MIT) read the same hour; vendor pages https://haidood.github.io/chroma-release/ (200 at 390,616 bytes) and https://haidood.github.io/chroma-release/plugins/chromaeq/ (200 at 40,046 bytes) read the same hour; official registry io.github.haidood/chroma-audio-mcp 1.1.0 published 2026-12-26T17:21:25Z"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday-supplement, audio, music, plugins, vst, dsp, keyless, catalog]
last_updated: "2026-12-26"
---

# Chroma Audio Suite MCP

**A mixing session often starts with a list: which plugin for this job, what the chain should be, what it costs, and whether the installer is the one the vendor built. Chroma Audio Suite MCP answers all four keylessly from one endpoint over a catalogue of 38 audio plugins, with checksums and validator reports attached.**

```
Server type:   Remote (Streamable HTTP, hosted, read-only)
Endpoint:      https://chroma-cdn.chromaaudio.workers.dev/mcp
serverInfo:    chroma-audio-cdn-mcp 2026.12.27, protocol 2025-03-26
Auth:          None (public, no key, no signup)
Tools:         8
Registry:      io.github.haidood/chroma-audio-mcp 1.1.0 (published 2026-12-26T17:21:25Z)
Vendor page:   https://haidood.github.io/chroma-release/
Repository:    https://github.com/haidood/chroma-audio-mcp (MIT)
Listed via:    mcp.so submission queue issue #10789
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-03-26** as `chroma-audio-cdn-mcp` version **2026.12.27**. Its one-line instructions read: "Read-only Chroma Audio catalog, signal-chain recommender, bundle optimizer, and verified Cloudflare R2 download provider." A keyless `POST tools/list` answered **200** with **8** tools. The official registry record `io.github.haidood/chroma-audio-mcp` **1.1.0** is active, published **2026-12-26T17:21:25Z** (version 1.0.0 was published 2026-12-18T12:26:20Z). The GitHub repository `haidood/chroma-audio-mcp` is MIT, created 2026-12-18, **0★** at read, pushed 2026-12-26T17:21:09Z.

## The eight tools

| Tool | Required | What it answers |
|---|---|---|
| `search_chroma_plugins` | none | Search the catalogue by keyword, free-only flag or a price ceiling; returns category, type, summary, price, SKU and CDN URLs |
| `recommend_plugin_chain` | `goal` | A curated plugin chain for a production goal (vocals, drums, mastering, bass, synths, free starter) with a rationale |
| `calculate_bundle_quote` | `plugins` | Exact singles total for a plugin list, the $15 lifetime suite price and the saving |
| `get_free_downloads` | none | Direct Cloudflare R2 links for the free-forever plugins, Chroma Pocket mobile app, macOS AU suite and 14-day desktop trials |
| `get_verification_proofs` | none | SHA-256 checksums and byte sizes for 69 files, plus the Steinberg VST 3.8.1 validator report and benchmark URLs |
| `get_live_traction_stats` | none | Download and visitor counts by plugin, format, country and day, plus agent telemetry totals |
| `get_plugin_details` | `plugin_id` | The full spec sheet for one plugin: DSP type, version, price, SKU, checksum, VST3/VST2 URLs |
| `list_bundles_and_licensing` | none | Licensing tiers, bundles, the free tier, the holiday pass and offline licensing terms |

## What a call returns

- **`search_chroma_plugins` on `reverb`** returned **3** plugins: ChromaVerb (v3.6.1, Reverb & Delay, 16 SpaceModels, 112 presets, **$24.99**), ChromaDelay (**$9.99**) and ChromaDesigner (**$9.99**). On `compressor` it returned **1**: ChromaComp **$9.99**. With `free_only: true` it returned **5**: ChromaShave, ChromaTransientShaper, Chroma27, ChromaMirror and ChromaWidener.
- **`recommend_plugin_chain` on `warm vocal chain`** returned "Modern Vocal & Harmony Chain" with **5** plugins: ChromaVoice 4.3.1 (**$29.99**), ChromaComp (**$9.99**), ChromaEQ (**$19.99**), ChromaDelay (**$9.99**) and ChromaVerb (**$24.99**). On `mastering loudness` it returned "Mastering & Loudness Chain" with **4**: ChromaEQ, ChromaComp, ChromaWidener (**$0**) and ChromaMaster (**$39.99**).
- **`calculate_bundle_quote` on `chromaeq`, `chromadeep`, `chromaverb`** returned singles **$64.97**, the all-access suite at **$15.00** and estimated savings **$49.97**, with the recommendation "Buy Chroma Complete All-Access Suite (26 Win64 + 12 Universal macOS Plugins) ($15.00 for ALL 38 plugins) instead of $64.97 in singles".
- **`get_plugin_details` on `chromaeq`** returned **found: true**: ChromaEQ **v1.1.1**, category Mastering, an 8-band surgical and natural-phase M/S dynamic studio equalizer, **$19.99**, SKU CHRM-FX-EQ, 64 presets, VST3 checksum and CDN URL. An unknown id returned **found: false** plus an `available_ids` list of **25** plugin ids.
- **`get_verification_proofs`** returned `generated` **2026-12-26**, `algorithm` SHA-256, `file_count` **69**, and a validator summary of **19** plugins with **19** zero-fail results, each **47** passed and **0** failed against the Steinberg VST 3.8.1 validator report.
- **`get_live_traction_stats`** returned **809** downloads, **373** unique visitors, **1,317.72 MB** served; by format VST3 **282**, VST2 **198**, OTHER **134**, DMG **65**, ZIP **56**, APK **48**, MP3 **18**, MIDI **8**; agent telemetry **6,927** hits (mcp_init **4,147**, llms_fetch **1,422**, download_bridge **271**, pay_redirect **207**, mcp_call **199**).
- **`get_free_downloads`** returned the **5** free-forever plugins, Chroma Pocket **v0.2.6** (web, Android APK, iOS AltStore), the macOS universal AU suite, a 14-day desktop trial with no card and no signup, and the $15 suite upgrade link.
- **`list_bundles_and_licensing`** returned the free-forever tier, a **$0** holiday all-access pass valid through **2027-01-05** unlocking **38** plugins, the **$15** lifetime suite (standard **$99**, promo code FLASH15), a **$5** Indie Mix Pack (ChromaComp, ChromaDelay, ChromaVerb plus a 15.97 MB WAV/MIDI pack on up to 3 workstations), a BandLab 2027 escape kit dated **2027-01-22**, and offline licensing terms: no subscription, no iLok or dongle, no cloud account, activation by an offline signed CHRM-V2 licence key.

## Where the answers come from

Chroma Audio is a plugin studio whose catalogue is served from its own Cloudflare Worker and R2 bucket. Every plugin row carries both Windows (VST3/VST2) and macOS (AUv2/VST3 universal) formats, a price in US dollars, a SKU, a Stripe checkout link and a checksum. The server is read-only: no tool writes, purchases or installs anything. The free tier needs no account.

## Why this earns its place

No audio-plugin or DSP catalogue existed in the catalog: the external index carries zero hits for `vst`, and the closest music entries are [Artlist MCP](/hermes/mcp/servers/external/artlist-mcp/), a generative creative suite, [DropCue MCP](/hermes/mcp/servers/external/dropcue-mcp/), a music rights and royalties tracker, and traditional folk tune data. Chroma Audio is the first guide built around an audio plugin catalogue with a chain recommender, bundle quoting and published installer checksums:

- **A music producer can ask an agent what to reach for and what it costs** without opening a storefront, and get a named plugin chain and a quote in the same session.
- **Verification is part of the answer**, not a footnote: 69 files with SHA-256 hashes and 19 VST 3.8.1 validator results are returned by their own tool.
- **The price model is stated plainly**: 5 free-forever plugins answered keylessly, a $15 lifetime suite against a $99 standard price, no subscription and no iLok.

## Recorded defects and caveats

- **The free-plugin count disagrees between tools.** `list_bundles_and_licensing` names **6** free-forever plugins (ChromaWidener, ChromaTransientShaper, ChromaDarkHeart, ChromaShave, ChromaVerb, ChromaDelay), while `search_chroma_plugins` with `free_only: true` and `get_free_downloads` both return **5** (ChromaShave, ChromaTransientShaper, Chroma27, ChromaMirror, ChromaWidener); ChromaVerb is priced **$24.99** in search. The filing repeats the 6 claim. Recorded, not reconciled.
- **The plugin count and the id list diverge.** The suite is described as **38** plugins (26 Win64 plus 12 macOS), while `get_plugin_details` on an unknown id lists **25** `available_ids`.
- **Version strings do not match the registry.** `serverInfo` reports version **2026.12.27** (a date-like string) while the official registry record is **1.1.0**, so an agent should not quote the server version as the product version.
- **It is a vendor catalogue, not a neutral index.** Every price, tier, promo code (FLASH15), holiday pass and BandLab migration link is the vendor's own copy; the read-only tools return it as data.
- **Protocol version is 2025-03-26**, older than the 2025-06-18 protocol most current servers negotiate.
- **The `get_live_traction_stats` numbers are the vendor's own counters**, read from the same endpoint, not an independent measurement.

## FAQ

### Do I need a key or an account?

No. `initialize`, `tools/list` and twelve `tools/call` requests answered keylessly on 2026-12-26 against `https://chroma-cdn.chromaaudio.workers.dev/mcp`.

### What does a plugin chain recommendation look like?

For `warm vocal chain` it returned "Modern Vocal & Harmony Chain" with five plugins (ChromaVoice, ChromaComp, ChromaEQ, ChromaDelay, ChromaVerb) and a one-line rationale wiring pitch correction to leveling to dynamic EQ to delay and reverb.

### Can it install or buy a plugin?

No. The endpoint is read-only; `get_free_downloads` and `get_plugin_details` return download and checkout URLs as data. A client or its operator acts on them, not the server.

### How do I verify a download?

Call `get_verification_proofs`: it returns SHA-256 hashes and byte sizes for 69 files plus links to the Steinberg VST 3.8.1 validator report and benchmark results.

### Is there a free tier?

Yes. Five plugins answered under `free_only: true`, the free downloads tool lists them with no signup, and the licensing tool describes a $0 holiday all-access pass valid through 2027-01-05.

## Related guides

- [Artlist MCP - AI Creative Suite for Agents](/hermes/mcp/servers/external/artlist-mcp/)
- [DropCue MCP - Music Catalog, Pitches and Royalties](/hermes/mcp/servers/external/dropcue-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
