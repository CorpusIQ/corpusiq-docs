---
title: "SoupUp Food MCP - Additive and Recall Compliance"
description: "Six keyless food-compliance tools: FDA and EU additive status, allergen rules for three markets, OpenFDA recalls, barcode audits and nutrition panels."
category: "Compliance"
stars: "n/a (hosted remote; zero auth, no key)"
added: 2026-12-27
source: "chatmcp/mcpso issue #10886 (2026-12-28T00:26:27Z); keyless initialize, tools/list and eleven tools/call on https://food.soupup.ai/mcp read 2026-12-28 between 04:04Z and 04:06Z; https://food.soupup.ai read the same hour; official registry record io.github.weardo/soupup-food-mcp 1.1.0 (isLatest) against serverInfo 1.0.0"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, food, fda, efsa, fssai, allergens, recalls, compliance, keyless]
last_updated: "2026-12-27"
---

# SoupUp Food MCP

**Whether a food additive is banned in the EU, whether an ingredient list needs the Southampton warning, and which US recall is open against the brand. Six zero-auth tools answer across the US FDA, EU EFSA, UK FSA and India FSSAI rule sets, with a receipt id and a `checked_at` on every response.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://food.soupup.ai/mcp
serverInfo:    soupup-food 1.0.0, protocol 2025-11-25, titled "SoupUp Global Food Additive, Allergen & Recall Compliance MCP"
Auth:          none; zero auth, no key
Tools:         6 listed (vendor page says 5)
Registry:      io.github.weardo/soupup-food-mcp 1.1.0 (isLatest, published 2026-12-28T00:39:00Z)
REST:          POST https://food.soupup.ai/v1/audit
Discovery:     https://food.soupup.ai/.well-known/mcp.json
Filed:         chatmcp/mcpso #10886, 2026-12-28T00:26:27Z
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-11-25** as **soupup-food** **1.0.0**. A keyless `POST tools/list` answered **200** with **six** tools, each with a strict JSON Schema.

| Tool | Required input | What it answers |
|---|---|---|
| `check_food_additive` | `query` (E-number, INS code, CAS or name) | Regulatory status per market: US, EU, UK, IN |
| `audit_ingredient_list` | `ingredients` | A full ingredient statement scored per market for banned additives, warning labels and allergens |
| `check_food_recalls` | none (`query`, `status`, `classification`, `limit`) | OpenFDA Food Enforcement recall search by brand, product, firm or hazard |
| `validate_allergens` | `ingredients` | Hidden allergen derivatives against FDA Big 9, EU 14 and India FSSAI |
| `audit_product_barcode` | `barcode` | OpenFoodFacts product by EAN/UPC, then the full additive, allergen and recall audit |
| `calculate_nutrition_panel` | `recipe` | Per-100g and per-serving panel from raw quantities, US FDA and India FSSAI formats, optional SVG label |

## Calls driven

**Additive status is per market, not global.** `check_food_additive` on **E171** returned `verdict: BANNED` with `status` US APPROVED, EU BANNED, UK APPROVED, IN RESTRICTED; the note records the EU ban since August 2022 under Commission Regulation (EU) 2022/63 after EFSA could not rule out genotoxicity, the US 1% limit under 21 CFR 73.575, and the Indian category limits. CAS **13463-67-7**; EFSA opinion dated **2016-09-14** with its DOI. The same query by name, `Titanium dioxide`, resolved to the same record.

**E102 Tartrazine** answered `verdict: RESTRICTED`, status US APPROVED, EU WARNING_REQUIRED, UK WARNING_REQUIRED, IN RESTRICTED, with `warning_eu` reading *"May have an adverse effect on activity and attention in children"* and the US note naming FD&C Yellow No. 5 (21 CFR 74.705).

**Potassium bromate** answered `verdict: BANNED`, code **E924A**, status US RESTRICTED (21 CFR 137.155, "banned in California starting 2027"), EU, UK and IN BANNED, India since June 2016 by FSSAI.

**A label audit on a real ingredient list.** `audit_ingredient_list` on *"water, sugar, E102, milk, soy lecithin"* returned `verdict: REVIEW`: EU `status` WARNING_LABEL_REQUIRED with `warning_label_additives` ["E102"], US and IN `OK_CHECK_CATEGORY_CAPS`; summary **2** additives detected (E102, E322 Lecithins), **0** banned, **1** restricted or warning, **2** allergens, `vegan_compatible: NO`, `vegetarian_compatible: LIKELY_YES`.

**Allergen declarations per market.** `validate_allergens` on the same list returned **2** detected: milk (matching "milk") and soybeans (matching "soy" and "soy lecithin"), each `mandatory_in` US, EU, IN and `frameworks` US_FDA_BIG_9 / EU_14 / INDIA_FSSAI all true, with `suggested_declarations` for each market: *"Contains: Milk, Soybeans."*, *"Allergens (EU 14): Milk, Soybeans."*, *"Contains (FSSAI): Milk, Soybeans."*

**Recalls.** `check_food_recalls` on *spinach* returned `match_count` **10**, `ongoing_matches` **7**, `class_1_matches` **6**, in rows that carry `recall_number`, status, classification, initiation date, recalling firm, product description, reason and distribution. The first row: **H-0253-2027**, Ongoing, Class I, 2026-10-30, ONCE UPON A FARM PBC, a choking hazard on a toddler snack bar carrying spinach. The response labelled this answer `verdict: FAIL`, so `verdict` reads as a flag on the queried subject and not as a request error.

**Barcode.** `audit_product_barcode` on **3017620422003** resolved **Nutella** (Ferrero), Nutri-Score **e**, NOVA group **4**, ingredient text quoted from OpenFoodFacts, additives tags ["E322"], then ran the cross-market audit: `verdict: REVIEW`, **2** additives, **3** allergens, `vegan_compatible: NO`.

**Nutrition panel.** `calculate_nutrition_panel` on *"200g paneer, 15ml mustard oil, 100g atta"* for 4 servings returned `verdict: PASS`, `label_format` INDIA_FSSAI, total weight **313.8 g**, serving size **78.5 g**, per-100g 316.1 kcal, 15.9 g protein, 18.5 g fat, 9.1 g saturated fat, 23.7 g carbohydrate, 3.4 g fibre; a US FDA panel block (250 kcal, 15 g total fat, 19% DV) and India FSSAI %RDA per serving (energy 12.4%, total fat 21.6%, saturated fat 32.7%), with ingredients ordered by weight (Paneer, Whole Wheat Flour, Mustard Oil).

## What the vendor publishes

The site states **3,970** US FDA regulated food substances, **600** E-numbers and INS additives, **29,717** US OpenFDA food recalls of which **1,055** ongoing, and the Big-9, EU-14 and FSSAI allergen rule sets, "synced 2026-12-28". Source dates are repeated in every response: the FDA substances list as of **2026-12-17**, the EFSA / Regulation 1333/2008 set as of **2026-12-28**. Every response carries a `compliance_notice` saying it is an informational primary-source lookup and that final labels and category ppm caps need a qualified food regulatory specialist.

## Recorded defects and limits

- **Vendor tool count does not match the endpoint.** The site says "5 Lean Tools (< 1,600 Context Tokens)" and the endpoint returned **6** tools.
- **Version drift.** Registry `io.github.weardo/soupup-food-mcp` **1.1.0** (published 2026-12-28T00:39:00Z, isLatest) against serverInfo **soupup-food** **1.0.0**.
- **`verdict` is a flag, not an error code.** `check_food_recalls` on a query with 10 matches returned `verdict: FAIL` with a full payload; read matches and counts, not the word FAIL.
- **Wrong argument name fails soft.** Calling `check_food_additive` with `additive` instead of `query` returned `verdict: FAIL` and `"reason": "Provide an E-number (E171), INS code, CAS number, or substance name."` in HTTP 200 with `isError: false`; use the schema names.
- **No vendor price list was found** on the site read at the call; the filing and the site describe the MCP as free with zero auth.
- **`check_food_additive` markets are US, EU, UK, IN only**; no other jurisdiction appears in the status block.

## FAQ

### Do I need an API key?

No. Keyless `initialize`, `tools/list` and eleven `tools/call` requests all answered **200** on 2026-12-28. The vendor page says "Zero Auth".

### What does it do that the Label Clerk guide does not?

[Label Clerk](/hermes/mcp/servers/external/label-clerk-mcp/) reads **18** FDA food-ingredient and packaging inventories (16,155 records) to answer what the FDA has on file about a substance. SoupUp Food answers a different question: whether the substance is approved, restricted or banned in the US, EU, UK and India, which warning text the EU label needs, which allergens are mandatory in three markets, and which OpenFDA recall is open. The two are complementary; this one is the compliance verdict and recall surface.

### Which markets are evaluated?

US, EU, UK and IN on additive status; US FDA Big 9, EU 14 and India FSSAI on allergens; US FDA 21 CFR and India FSSAI formats on the nutrition panel.

### Is the recall check a live FDA read or a copy?

The response cites "US OpenFDA Food Enforcement" with its own source block and a receipt id per call; the vendor advertises 29,717 recall records with 1,055 ongoing, updated the same day, and the recall rows returned for spinach included an initiation date of 2026-10-30.

## Related guides

- [Label Clerk MCP - FDA Food Ingredient Inventories](/hermes/mcp/servers/external/label-clerk-mcp/)
- [SoupUp KYB MCP - Company, Tax ID and Sanctions Check](/hermes/mcp/servers/external/soupup-kyb-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
