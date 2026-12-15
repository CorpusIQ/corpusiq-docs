---
title: "Label Clerk MCP: FDA Food Ingredient Inventories"
description: "Five keyless tools over 18 FDA food ingredient and packaging inventories with 16,155 records and source links."
category: "Compliance"
stars: "n/a (hosted; keyless trial, 30 calls a day per IP)"
added: 2026-12-14
source: "queue #9853 read 2026-12-14 at 21:00 MST; POST initialize, tools/list and three tools/call requests on https://labelclerk.com/mcp read 2026-12-14 between 04:10Z and 04:20Z; dataset counts from the returned list_datasets payload"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, fda, food-ingredients, gras, packaging, compliance, lab, keyless]
last_updated: "2026-12-14"
---

# Label Clerk MCP

**Whether a substance is cleared for food, how it was notified, and which FDA inventory recorded it are three different questions that usually end in a PDF hunt. Label Clerk puts 18 of the FDA's public food ingredient and packaging inventories behind five read-only tools: 16,155 records with the FDA status, the notice number and a source URL on every row.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://labelclerk.com/mcp
Auth:          none for trial use (30 calls a day per IP; optional free key, 1,000 calls a month)
Tools:         5 (all read-only)
Protocol:      2025-06-18
Server:        label-clerk 0.3.0
Category:      Compliance
```

## The handshake, measured

`initialize` answered **200** with no credential as **label-clerk 0.3.0**, titled *Label Clerk: FDA food ingredient & packaging inventories (unofficial)*, on protocol **2025-06-18** with the `tools` capability only, and issued a session header. The instructions state the limits and the disclaimer: unofficial, not affiliated with or endorsed by the FDA, **30** tool calls a day per IP without a key, a free key allows **1,000** calls a month, and every record should be confirmed against its linked FDA source.

## Five tools

| Tool | What it returns |
|---|---|
| `search_substances` | Search all **18** inventories by text, name, CAS number, GRAS notice number, dataset, notifier, FDA status or date range; 20 rows a page by default |
| `get_record` | Full detail of one record: unified fields, every original FDA column, linked documents, and extracted GRAS letter fields |
| `get_gras_notice` | One GRAS notice by number with substance, notifier, dates, FDA response, intended use and links to the notice and FDA letter |
| `list_datasets` | The **18** inventories with record counts, FDA page last-updated date and fetch time |
| `recent_changes` | Records added, changed or removed between refreshes, plus the 10 most recent GRAS decisions |

## What it returned, driven

**The inventory.** `list_datasets` returned **18** datasets totalling **16,155** records, fetched **2026-12-13T19:01Z** to **19:02Z**. The largest are `FoodSubstances` (**3,970**), `IndirectAdditives` (**3,646**), `ENV-FCN` (**1,803**), `FCN` (**1,768**), `GRASNotices` (**1,375**) and `CEDI` (**1,308**); the smallest are `AnimalCellCultureFoods` (**5**) and `GenomeEditedPlants` (**13**). The `FinalRules` and `GRASNotices` pages carry FDA update dates of **12/10/2026** and **12/4/2026** respectively.

**A search.** `search_substances` on `lactase` returned **13** total matches. The first is `FoodSubstances` record `LACTASEFROMSACCHAROMYCESFRAGILIS`: CAS **977090-10-0**, intended use **ENZYME**, inventory last updated **9/8/2026**, with a source URL on `hfpappexternal.fda.gov`. The second is `LACTASEPREPARATIONCANDIDAPSEUDOTROPICALIS` at CAS **977166-26-9**, with six alternative names in its `other_names` field.

**The dataset key.** The search filter takes exact dataset names, including `GRASNotices`, `FoodSubstances`, `IndirectAdditives`, `ColorAdditives`, `FCN`, `FCN-no-longer-effective`, `SCOGS`, `TOR`, `RecycledPlastics`, `NewPlantVarietyConsultations`, `NewProteinConsultations`, `Postmarket`, `FinalRules`, `FAP-CAP`, `CEDI`, `ENV-FCN`, `GenomeEditedPlants` and `AnimalCellCultureFoods`.

## Limits, measured

- **Trial quota is per IP.** Without a key the server allows **30** tool calls a day per IP; a free key raises that to **1,000** a month.
- **Unofficial and copied data.** The server says it is not affiliated with the FDA and that data may lag or contain errors; every record carries a `source_url` to confirm.
- **Stale pages are visible.** Several datasets carry old FDA page dates (`FCN-no-longer-effective` **01/06/2025**, `SCOGS` **2/13/2025**); the fetch time is separate from the FDA page date.
- **A literal search can miss statute prose.** The search matches record fields, not the text of the regulations; a term that exists only in a rule's wording may return zero.
- **One record per detail call.** `get_record` needs the exact `dataset` and `record_id` returned by a search.
- **Read-only.** No tool writes or changes an FDA record.

## Where this earns its place

For a food and beverage operator, a regulatory or quality team, or a formulator checking a substance before a label claim, the load-bearing questions are the substance's FDA status, its notice reference and its source page. This server answers those keylessly with the dataset, the status and the source link attached. It sits at **★★★★☆** on the compliance shelf beside MDR Ledger (FDA medical-device adverse events) and Meridian (cross-agency entity resolution): the food-ingredient and packaging inventories were the open seat.

## Frequently asked

### Do I need an API key?

Not for a trial. Without a key the server allows **30** tool calls a day per IP; a free key from `labelclerk.com` raises that to **1,000** calls a month.

### Which FDA inventories are covered?

**18** public lists: Food Substances, Indirect Additives, GRAS Notices, FCN, ENV-FCN, CEDI, Color Additives, SCOGS, TOR, Recycled Plastics, Final Rules, FAP-CAP, FCN-no-longer-effective, New Plant Variety Consultations, New Protein Consultations, Postmarket, Genome Edited Plants and Animal Cell Culture Foods.

### How many records are there?

**16,155** across the 18 datasets on the **2026-12-13** refresh, led by FoodSubstances at **3,970** and IndirectAdditives at **3,646**.

### Is the data official?

The records are copied from FDA's public inventories, but the server is unofficial and says so; each record carries an FDA source URL to verify against.

### Does it write anything?

No. Every tool is read-only.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
