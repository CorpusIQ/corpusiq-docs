---
title: "RendReal Print Shop - Quotes and Orders in the Chat"
description: "41 keyless tools that price business cards, flyers and booklets in chat: real quotes, volume ladders and artwork specs."
category: "Commerce & E-Commerce"
stars: "n/a (hosted; keyless read and configure, account needed only to pay)"
added: 2026-12-03
source: "The mcp.so feed card at 15:06Z on 2026-12-03; keyless initialize and tools/list on https://mcp.rendreal.ai/mcp/; six tools/call responses driven across session_start, catalog_search, catalog_view_products, catalog_get_schema, catalog_configure_product, order_get_quote and order_get_variant_quotes; the official MCP registry records ai.rendreal/design-and-print 1.0.0 and 1.0.1; and the vendor page https://rendreal.ai"
relevance: "★★"
tags: [mcp, discovery, sweep, midday, commerce, print, quotes, pricing, keyless, smb]
last_updated: "2026-12-03"
---

# RendReal Print Shop

**Most commerce servers in this catalog either read a store you already own or scrape prices from merchants you cannot buy from. RendReal prices a real print job inside the conversation: pick a product, configure it against the shop's own schema, get a quote with production-day options, and ask what five other quantities would cost before deciding.**

That is a different shape from [eshopMCP](/hermes/mcp/servers/external/eshopmcp/), which searches a membership hive of Czech shops, and from [Edwin](/hermes/mcp/servers/external/edwin-mcp/), which reads merchant feeds for price comparison. Here the tool is the shop's own quoting engine, and the answer is a price you can act on.

```
Server type:   remote Streamable HTTP, 41 tools, keyless through quoting
Endpoint:      https://mcp.rendreal.ai/mcp/
Auth:          none for catalog, configure and quote
Server:        Compass Orchestrator 0.1.0 on protocol 2025-06-18
Registry:      ai.rendreal/design-and-print 1.0.0 and 1.0.1 (1.0.1 latest)
Behind it:     RendReal, a print distributor catalogue (SKUs carry distributor MIXAMCOM)
```

## What answered without a credential

A keyless `initialize` returned **200** naming the server **Compass Orchestrator** version **0.1.0** on protocol **2025-06-18**, with a website of `https://rendreal.ai`. A keyless `tools/list` returned **41 tools**, and they group into five jobs rather than one flat shelf:

| Group | Tools | What they do |
|---|---|---|
| Session and units | `session_start`, `session_set_units`, `poll_job` | Open a session that every other call needs, choose imperial or metric for the customer's sizes, poll the asynchronous jobs the shop returns |
| Catalogue | `catalog_search`, `catalog_view_products`, `catalog_get_schema`, `catalog_configure_product` | Find products by plain words, show them as cards, return the strict JSON schema for one SKU, and configure it into the cart |
| Design | `design_start_for_order`, `design_generate_candidates`, `design_pick_candidate`, `design_adapt`, `design_chat`, `design_status`, plus four upload tools | Generate design candidates with the shop's own designer, adapt a design to the product chosen, attach a customer's own logo or photograph through presigned uploads |
| Pricing | `order_get_quote`, `order_get_variant_quotes`, `order_view_cart`, `order_remove_line`, `order_get_artwork_spec` | Price the cart, price up to five variants of one line side by side, and read the trim size, bleed and safe margins that artwork must hit |
| Ordering | `order_create`, `order_attach_design`, `order_create_payment_link`, `order_get`, plus artwork uploads | Create the order, pin a design to it, and produce a Stripe checkout link only when the customer asks to pay |

The server also ships a knowledge base index on `session_start` (about, privacy, support, artwork, shipping topics) and instructs the model to read the relevant entry before answering a policy question rather than inventing one.

## The calls, driven

Six calls answered without an account, and every figure below is the server's own output.

**`catalog_search` with `query: "business cards"`** returned five products with SKUs: **Business Cards**, **Loyalty Cards**, **Postcards**, **Brochures** and **Flyers**, each with a product image and `designable: true`.

**`catalog_view_products`** requires `skus` rather than a free-text query. Called with the Business Cards SKU it returned the single card; called with a `query` argument instead it refused cleanly with a pydantic validation message naming `skus` as the missing keyword argument. The refusal is a defect in ergonomics, not in the data, and it is recorded here because the two sibling tools take different shapes.

**`catalog_get_schema` with `product_sku`** returned the full JSON schema for Business Cards: 8 substrate options (100lb, 110lb and 130lb Cover in Satin and Gloss, plus 100lb and 120lb Uncoated, each with its gsm), a lamination enum of **NONE, GLOSS, MATT, SOFT**, front and back colour options of **PROCESS, GRAYSCALE, NONE**, portrait or landscape orientation, and a quantity range of 1 to 100,000 defaulting to **1,000**. Only one size exists in the schema, and the server states it as **2.01" x 3.5"**, which is a tenth of an inch wider than the trade-standard 2" x 3.5" business card and is recorded as the shop's own spec rather than corrected.

**`catalog_configure_product`** takes the customer's words and returns a completed configuration. Asked for "1000 business cards, 130lb Cover Gloss paper, gloss lamination front and back, full colour both sides, portrait" it returned quantity **1000**, substrate **130lb Cover Gloss**, lamination **GLOSS** with **SAME_AS_FRONT** on the back, PROCESS colour both sides, a `line_id`, and `unmet: []`, which is how the server states that every required option is satisfied.

**`order_get_quote`** priced that line at **$63.00 for 6 production days** or **$70.00 for 4 production days**, currency **USD**, `price_scope` stated as `excludes_shipping_and_tax`, with the quote expiring **2026-12-06T17:04:17Z**, three days out.

**`order_get_variant_quotes`** priced three more quantities of the same specification in one call:

| Quantity | 6-day offer | 4-day offer | Per unit at 6 days |
|---|---|---|---|
| 500 | $42.50 | $47.00 | 8.5 cents |
| 1,000 | $63.00 | $70.00 | 6.3 cents |
| 2,500 | $136.00 | $151.50 | 5.44 cents |
| 5,000 | $260.50 | $289.00 | 5.21 cents |

The volume ladder is the useful part and it reproduces: doubling from 500 to 1,000 costs **$20.50** more, and the marginal cost of the 1,500 cards from 1,000 to 2,500 is **$73.00**, or about **4.87 cents** a card, against **4.98 cents** for the next 2,500. Buying speed costs about 11 percent at every rung: 4-day offers run $4.50, $7.00, $15.50 and $28.50 above the 6-day price.

## What it is good for, and where it stops

For a business owner the value is the question that normally takes a shop visit or an email thread: what do 500, 1,000 and 5,000 of these cost, and what does two days of speed add. That answer arrives in one call, with the shop's own schema enforcing that the quote is for a real, orderable configuration.

Three limits are recorded rather than smoothed:

- **Prices exclude shipping and tax**, and the quote states that itself. A landed total needs the order flow, which was not driven.
- **Design generation, artwork upload, order creation and the payment link were not driven**, so nothing is claimed about their behaviour or output quality.
- **The knowledge base is relayed from a separate store** (payloads carry `relayed from="compass.knowledgebase"` with an id), so policy answers are the shop's own content passed through, not generated by the model.

### Can an agent order printing without an account?

It can search the catalogue, configure a product and get a priced quote without any credential. Creating the order, attaching a design and generating the Stripe payment link exist as tools as well; they were not driven on this pass, so what happens at checkout is not claimed here. Prices returned by the quote exclude shipping and tax, which the payload states itself.

### Does the quote respect the shop's real production options?

Yes, because the configuration is validated against the shop's own schema before it is priced. Asked for 130lb Cover Gloss with gloss lamination front and back, the server returned exactly that specification with `unmet: []`, and every quote came back with two production-day options rather than one, which is the choice a buyer actually needs.

