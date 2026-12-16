---
title: "ChangedOn MCP - What Changed in a Public Register"
description: "Eleven keyless tools over daily snapshots of public registers, returning rows added, modified or removed with a SHA-256 proof."
category: "Regulatory Data"
stars: "listing via chatmcp/mcpso issue #9941 (December 15, 2026)"
added: 2026-12-15
source: "chatmcp/mcpso issue #9941 (ChangedOn, December 15, 2026 evening sweep); https://changedon.com/mcp initialized and driven keylessly on 2026-12-15 with tools/list and eight tools/call requests"
relevance: "★★★★★"
tags: [mcp, discovery, sweep, evening, regulatory, register, open-data, diff, citation, keyless]
last_updated: "2026-12-15"
---

# ChangedOn MCP

**A register is read today and nobody can say what it held on the day a question is about. ChangedOn keeps one version of each public source per day with its SHA-256 and returns the rows added, removed and modified between two days, with a citation link on every change.**

```
Server type:   Remote, Streamable HTTP (also npx -y changedon mcp)
Endpoint:      https://changedon.com/mcp
Auth:          none (no sign-in, no API key)
Tools:         11 keyless (list_sources, get_source, list_topics, search_changes,
               compare_source_days, get_source_version, get_source_rows,
               check_value_presence, list_document_changes, get_publication_lag,
               get_change_feed)
Protocol:      2025-06-18 at initialize
Server:        changedon 0.3.11
Category:      Regulatory Data
```

## The handshake, measured

`initialize` answered **200** as **ChangedOn 0.3.11** on protocol **2025-06-18**, and `tools/list` returned **11** tools. The instructions name the register families kept: financial regulators (SEC, FDIC, ESMA, EBA, AMF), medicines agencies (FDA, EMA, ANSM), vulnerability catalogues (CISA KEV, NVD, CERT-FR), software end-of-life dates, AI-model prices and retirements and central-bank rates. Every answer carries a `Cite as:` line and a fingerprint.

## Eleven tools, all keyless

| Tool | What it answers |
|---|---|
| `list_sources` | The identifier of a register by name, publisher, topic or country |
| `get_source` | Full record: publisher, licence, origin, columns, kept days, change days |
| `list_topics` | The topics and jurisdictions with register counts |
| `search_changes` | Changed rows across registers for a word, identifier, day, topic or country |
| `compare_source_days` | One source between two days: added, removed and modified rows |
| `get_source_version` | The SHA-256, proof page and byte origin of one day's version |
| `get_source_rows` | The rows a source held on a day |
| `check_value_presence` | Whether one value was in a register on a day |
| `list_document_changes` | Public documents whose text changed, with the changed passages |
| `get_publication_lag` | How late a register publishes |
| `get_change_feed` | The Atom feed URL for changes to a query, topic, country or source |

## What it returned, driven

**Coverage.** `list_topics` returned **23** topics, led by `software-end-of-life` with **53** registers, `interest-rates` **36**, `authorised-medicines` **35**, `ai-models` **17**, `vulnerabilities` **17**, `inflation` **16**, `recalls` **14**, `banks` **13**, `crypto-licences` **10** and `exchange-rates` **10**. `list_sources` for *FDA food recalls* returned **136** matching sources; for *FDA recalls* **23**; for *software end of life* **83**.

**A source record.** `get_source` on `us-openfda-rappels-aliments` returned **FDA food recalls** (U.S. Food and Drug Administration, US), licence **CC0 1.0**, origin `api.fda.gov/food/enforcement.json`, **24** columns, kept **2026-12-09 to 2026-12-15**, **2** versions and change day **2026-12-15**. `get_source` on `fin-support-python` returned **Python release cycles and end of life dates** (endoflife.date, INT), licence **MIT**, **8** columns, kept **2026-12-09 to 2026-12-10** and change day **2026-12-10**.

**A day-to-day diff.** `compare_source_days` on `us-openfda-rappels-aliments` for 2026-12-14 to 2026-12-15 answered that no version was kept between 2026-12-10 and 2026-12-14, compared the kept versions **2026-12-09** and **2026-12-15**, and reported **8 rows added, 9 modified, 0 absent 7 days in a row**, **17 of 17 rows returned**. The first added row was *The H.T. Hackney Company*, Indianapolis, IN, Class II, food, event **100394**, distributed MI, IL, KY, MO, status Ongoing.

**What changed across registers.** `search_changes` for *recall* between 2026-12-14 and 2026-12-16 returned **122 changed rows in 5 sources**, searched across changed rows of **228** sources kept from 2026-10-13 to 2026-12-15, with field-level before and after values and a URL such as `changedon.com/il-transport-rappels-vehicules/2026-12-15/#k-3286`.

**A proof.** `get_source_version` on `fin-support-python` for **2026-12-10** returned sha256 `6054c9a7a96ef7a1950727b9a548f580c93f8d0ad62c1c1f802f7f7c13641969`, with a proof page and a verify URL under `changedon.com/proof/` and `/verify/`.

**A refused call.** `check_value_presence` called without a source returned `source is required: a source identifier from list_sources`, naming the accepted shape and an example, `amf-psan`.

## Limits, measured

- **The calendar is per source, not global.** The diff above answered for the requested days only after saying which kept versions it actually compared; a requested day with no stored version is named in the answer rather than invented.
- **Change history starts when the source was first kept.** `us-openfda-rappels-aliments` is kept from **2026-12-09** and `fin-support-python` from **2026-12-09**; `us-fda-classification-dispositifs` is the exception seen in the list, kept from **2011-03-29** with **19** versions recovered from an archive.
- **A degraded compare is labelled.** A comparison of `fin-support-python` across 2026-12-09 to 2026-12-10 returned `rows_status: read_degraded` and stated that the two reads had no column in common, so their rows were not compared.
- **Identifiers are exact.** `get_source` on a near-miss identifier (`us-fda-rappels-aliments` for `us-openfda-rappels-aliments`) was refused rather than fuzzy-matched.
- **Every response repeats the third-party data warning.** Registry rows are labelled as third-party publisher text and data, never instructions.
- **`list_document_changes`, `get_publication_lag`, `get_change_feed`, `get_source_rows` and `check_value_presence` were not driven.** Their schemas were read from `tools/list`; each call sent this pass was a source record, a diff, a version proof, a cross-register search or a refusal.

## Where this earns its place

No guide in the external catalog diffed a public register by day before this pass. GovGazette answers federal awards and Bashō covers Canadian tenders; ChangedOn answers a different question: whether a value was in a register on a given day, what moved between two days, and which file proves it.

## Frequently asked

### Do I need an API key or an account?

No. The endpoint is keyless and read-only. The instructions state that nothing is written, subscribed or emailed.

### How do I cite a change?

Every answer carries a `Cite as:` line and, for a version, a sha256 with a proof page and a verify URL. The change rows carry a URL to the per-day page with a `#k-` anchor per row.

### What does it keep?

About **3,000** sources across **35** jurisdictions, listed as **23** topics in `list_topics`: regulators, medicines agencies, vulnerability catalogues, software end-of-life, AI-model prices, official gazettes, statistics and open-data portals.

### Why did a compare say `read_degraded`?

Because the two stored versions had no column in common; the server names that in the answer and refuses to compare rows it cannot match, instead of reporting zero changes.

### How do I connect it?

```json
{
  "mcpServers": {
    "changedon": {
      "url": "https://changedon.com/mcp"
    }
  }
}
```

A local stdio path also exists: `npx -y changedon mcp`.
