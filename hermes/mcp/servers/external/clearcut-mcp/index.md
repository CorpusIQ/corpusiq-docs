---
title: "Clearcut MCP - Grocery Label Truth, Brand Ownership"
description: "Five keyless tools that check a US food label against 21 CFR 101.4, name the conglomerate that quietly bought the brand, and return live FDA Class I and II recalls."
category: "Commerce and Supply Chain"
stars: "n/a (source at github.com/ethanalfert/clearcut-mcp; star count not measured this pass)"
added: 2026-11-28
source: "mcp.so listing createdAt 2026-11-29T02:39:15Z, updatedAt 02:42:09Z, last commit 2026-11-28T23:37:55Z; official registry record io.github.ethanalfert/clearcut-mcp 2.4.0 published 2026-11-29T02:54:12Z; endpoint https://clearcut.info/mcp answered keyless initialize and tools/list 200 and five tools were driven, plus a nonsense query and a store-tailored swap search"
relevance: "★★★"
tags: [grocery, cpg, food-labels, fda-recalls, brand-ownership, compliance, keyless, remote-mcp]
last_updated: "2026-11-28"
---

# Clearcut MCP

**A grocery brand is bought and the packaging does not change. The recipe keeps its eight ingredients, the label keeps its shelf position and the founder's story stays on the front, while the profit now travels to a conglomerate that reformulates on a two-year clock. Nobody tells the buyer, and no database an assistant can reach joins the three facts that matter: what the label actually contains, who owns the company today, and whether the product is under recall this week. Clearcut exposes exactly those three as a keyless MCP server, and the naming it chose is the argument: the tool that answers "is this product what it says" returns a verdict stamp that reads BOUGHT OUT.**

```
Server type:  Remote (Streamable HTTP)
Endpoint:     https://clearcut.info/mcp
Registry:     io.github.ethanalfert/clearcut-mcp 2.4.0, published 2026-11-29T02:54:12Z
serverInfo:   clearcut-truth-oracle 2.4.0 on protocol 2025-03-26
Auth:         none (keyless initialize, tools/list and tools/call all answered 200)
Tools:        5 (check_product_truth, audit_ingredient_label, who_owns_brand,
              find_clean_swap, check_fda_recalls)
Corpus:       471,613 primary USDA and OFF filings (the server's own description)
```

## The five tools

| Tool | Inputs | What it returns |
|---|---|---|
| `check_product_truth` | `query` (name, brand plus product, or 8 to 14 digit UPC), optional `store` | The verdict stamp, an honest label, a claims-versus-facts list, ownership with sibling brands, the parent's track record and any active recalls |
| `audit_ingredient_label` | `product_name`, `ingredients`, optional brand, sugars, protein, serving size | A deterministic 21 CFR 101.4 and 101.9 check of a back-of-box string, with a per-ingredient flag list and an honest label |
| `who_owns_brand` | `brand_name` | Whether the brand was acquired, by whom, the year and the deal size, plus sibling brands and the parent's label record |
| `find_clean_swap` | `query`, optional `store` | One-for-one swaps from the same category bucket, optionally matched to a named chain |
| `check_fda_recalls` | optional `query` (brand, firm or keyword) | Live FDA Breaking Recalls RSS plus openFDA Class I and II food and pet-food enforcement records |

The `store` enum is fixed at ten chains: **target, walmart, wholefoods, costco, kroger, traderjoes, aldi, erewhon, amazon, instacart**. A store outside the list is a schema error rather than a silent fallback, which is the right failure for a field a buyer will trust.

## What was driven, and what came back

Six calls, no key, no account.

**`check_product_truth` on Rao's Homemade Marinara** answered `verdict_stamp` **BOUGHT OUT**, `verdict_subtitle` *Owned by Campbell's*, `evidence_basis` `buyout_record`, and an honest label reading *"Clean Whole Peeled Tomatoes & Olive Oil Recipe - Now Owned by Campbell's (2024)"*. The record carried UPC **747479000215**, primary record **USDA #1855249**, and a claim-versus-fact pair naming the acquisition by **Campbell Soup Company via Sovos Brands, $2.7B, 2024**, with `sibling_brands` **Prego, Goldfish, Pepperidge Farm**. The parent's track record came back as **2,539 indexed products, average score 57, grade C, 35 percent clean, 1 percent caught for front-versus-back spin, 21 percent clearcut**.

**`who_owns_brand` on Siete** answered `acquired: true`, parent **PepsiCo, Inc.**, **2025, $1.2B**, siblings **Doritos, Poppi, Stacy's**, and a parent record of **5,994 products at an average 41, grade D, 18 percent clean, 7 percent caught**. It also returned a dossier URL, a ready-made citation string and the vendor's bulk cart door: `POST https://clearcut.info/api/agent/cart`, **40 items maximum**, **$0.05 per cart**, authenticated with an `X-Clearcut-Agent-Key` that the record says to request through a GitHub issues URL. The `verified_at` stamp on the answer read **2026-11-29T04:01:57Z**.

**`audit_ingredient_label`** was given a strawberry yogurt string with **18 g sugars, 5 g protein, 150 g serving**. It returned `verdict_stamp` **STRAIGHT UP**, `evidence_basis` `structural_decode`, an honest label that drops the additives (*"Cultured Pasteurized Grade A, Sugar, and Strawberries"*), and an ingredient table flagging **Sugar** as `REFINED SUGAR` and **Modified Corn Starch** as `HYDROLYZED STARCH`.

**`find_clean_swap` for Rao's at Whole Foods** named the bucket `marinara_pasta_sauce` and returned the **365 Whole Foods Market Marinara Organic Pasta Sauce** in two catalogue forms, with the ingredient justification attached.

**`check_fda_recalls` with the word cheese** returned `breaking_count` **7**, `total_ongoing` **949**, and records drawn from both feeds, including a **Listeria Monocytogenes** notice on Grand Strand Sandwich Company lunch-box biscuits and an openFDA **Class I** record **H-0229-2027**.

**A nonsense query** (`zzzznotafood123`) answered `found: false` with an instruction to pass verbatim ingredients to `audit_ingredient_label` instead of an empty result set. That is the correct behaviour and it is worth recording because most directory tools answer nothing at all.

## Three defects, all in the first pass

1. **The stamp and the summary contradict each other on the audit tool.** The yogurt answer stamped **STRAIGHT UP** and then said in the same object *"Padded with Modified Corn Starch, a refined starch left off the Added Sugars line."* A verdict field that reads clean while the prose describes padding is the one field a buyer will quote, so treat the `summary` as the finding and the stamp as decoration until it is fixed.
2. **Every swap link carries the vendor's affiliate tag.** The `url` fields returned by `find_clean_swap` are Amazon search links with `tag=clearcut09-20`. The tool is honest about the catalogue and monetises the click, but a retailer-ready answer should not hand a customer a tagged link without saying so.
3. **Bulk pricing sits behind a key with no in-product path.** The cart endpoint is published inside every response, priced at **$0.05** per cart of up to **40 items**, and the only documented way to obtain the key is a GitHub issues URL. That is a partner contract described as a tool.

## Where the data comes from, and how far it reaches

The corpus is stated as **471,613 primary USDA and OFF filings** with buyout records layered on top, and the answer shapes show the join: the product record carries the USDA primary key, the ownership block carries the acquisition, and the recall block carries live FDA rows. Two limits follow from that design:

- **Ownership is a curated graph, not a feed.** The buyout records are only as current as the last write. Rao's and Siete both reproduce widely reported deals, which is a good sign for the graph without proving its freshness.
- **The label audit is deterministic, so it explains itself.** `structural_decode` returns the statute and the ingredient-level reasoning rather than a score, and the same input twice returns the same verdict. That is the property worth having when the answer goes in front of a customer.

```json
{
  "mcpServers": {
    "clearcut": {
      "type": "http",
      "url": "https://clearcut.info/mcp"
    }
  }
}
```

## Where it belongs

Beside the CPG, retail and compliance entries in this catalog, and it earns the place on a question none of them answer: **is the brand on this shelf still the company that built it, and is the box under recall while the label is being rewritten.** For a retailer, a food broker or a brand strategist, that is one query today and three subscriptions otherwise. The recall half overlaps the existing FDA and CPSC monitors in this catalog; the label-truth and ownership halves do not, and the ownership half is the one with no substitute at any price, because the alternative is reading acquisition filings.
