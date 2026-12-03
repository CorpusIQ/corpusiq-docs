---
title: "Craft Quantities MCP - Takeoffs From Cited Calculators"
description: "Sixty-seven keyless tools that answer how much concrete, drywall, tile or roofing a job takes, each figure computed by a published calculator with its sources."
category: "Business Operations"
stars: "n/a (hosted; keyless, no account)"
added: 2026-12-03
source: "The mcpservers.org twelve-sitemap capture written 2026-12-03 at 10:04Z; keyless initialize and a 67-tool tools/list on https://api.craftquantities.com/mcp; a search, a get_calculator, a calculate, a get_takeoff, a run_takeoff and a check_quote driven against a 12 ft by 10 ft slab; the official MCP registry record com.craftquantities/engine 1.9.1 to 1.9.2; and the vendor pages https://craftquantities.com/build/concrete-slab/ and /calculators/materials-quantities/concrete-calculator/"
relevance: "★★★"
tags: [mcp, discovery, sweep, night, construction, takeoff, quantities, estimating, trades, keyless, open-data]
last_updated: "2026-12-03"
---

# Craft Quantities MCP

**A materials answer is only worth what its arithmetic is worth. This server computes every quantity with the site's own published calculator, returns the calculator's version and sources with the result, and says out loud what a professional still has to decide.**

That is the whole reason it is here rather than one of the dozens of construction-cost estimators: it sells no prices, estimates no labour rate, and refuses to size a structure. Ask it how much concrete a slab takes and it answers in cubic metres, cubic yards, cubic feet and bags, with the waste factor and the sub-base depth it applied named in the same payload.

```
Server type:   remote HTTP, 67 tools, keyless
Endpoint:      https://api.craftquantities.com/mcp
Auth:          none
Server:        com.craftquantities/engine 1.9.2, website https://craftquantities.com
Protocol:      2025-06-18
Registry:      com.craftquantities/engine, 1.9.1 then 1.9.2 (isLatest)
Licence:       benchmark dataset CC BY 4.0, every calculator versioned and cited
Languages:     en, es, es-US, fr, fr-CA, pt, pt-BR (machine translation labelled)
```

## What answered without a credential

A keyless `initialize` returned **200** naming `com.craftquantities/engine` at version **1.9.2** on protocol **2025-06-18**, and its `instructions` string states the scope in its own words: how many bags of concrete, cubic yards or cubic metres, how much drywall, plasterboard, paint, tile, brick, gravel, lumber or roofing a job takes; whole-job takeoffs; a room or house planned or drawn; a builder's quote checked against the job; and building defects. Every answer, the string says, is computed by the site's own published and cited calculators, in metric and US customary, with the calculator's version, its sources, a citation and a link to its page.

A keyless `tools/list` returned **200** at **892,258 bytes** with **67 tools**. They fall into six groups:

| Group | Tools |
|---|---|
| Find | `search`, `fetch`, `resolve_id`, `get_formula`, `get_guide`, `get_illustration`, `translate_term`, `market_documents` |
| Compute one calculator | `calculate`, `calculate_batch`, `get_calculator`, `convert_units`, `get_sources`, `solve_backwards`, `get_benchmark` |
| Whole-job takeoffs | `get_takeoff`, `run_takeoff`, `plan_set_takeoff`, `get_example`, `run_example`, `run_example_live`, `run_guide_chain` |
| Plans and drawings | `list_plans`, `get_plan`, `get_planner`, `plan_room`, `plan_project`, `create_drawing`, `edit_drawing`, `export_drawing`, `measure_sketch`, `sketch_room`, `make_canvas_link`, `make_share_link`, `open_share_link` |
| Trades and site work | `stair_flight`, `roof_framing`, `trim_corner`, `plan_room_trim`, `miter_chart`, `scribe_template`, `fit_panel`, `fit_worktop_run`, `print_template`, `optimise_cuts`, `layout_reinforcement`, `diagnose_symptom` |
| Job and quote documents | `check_quote`, `level_quotes`, `import_quote`, `estimate_house`, `estimate_hours`, `plan_programme`, `write_variation`, `write_proposal`, `write_scope_of_work`, `make_job_sheet`, `create_supplier_quote_request`, `create_project_file_from_*` (five tools), `update_project`, `classify_items`, `compare_on_job`, `open_in_site_link` |

## The calls, driven

**`search` for "how much concrete for a slab"** returned five results, each carrying an `id` of the form `kind:slug` and a canonical URL: `calculator:concrete-calculator`, `takeoff:concrete-slab`, `calculator:slab-rebar-combined-mass-calculator`, `calculator:reverse-concrete-slab-calculator` and a diagnosis page for curled slab edges. The kind prefix is what lets an agent route to a takeoff or a calculator without a second call.

**`get_calculator` on `concrete-calculator`** returned the calculator at version **1.2.0** with **14 inputs**, each showing the value its page opens on: slab length 3 m / 10 ft, width 3 m / 10 ft, thickness 10 cm / 4 in, waste 10, sub-base depth 10 cm / 4 in, sub-base compaction 20, form board depth 150 mm / 6 in, reinforcement `none` by default, mesh sheet `10x5ft`, bar size `#4`, bar spacing 300 mm, cover 50 mm, lap 500 mm. Two of those defaults matter: the **10 percent waste** and the **10 cm sub-base** are non-zero, so the headline volume already carries a waste allowance and the answer's sub-base rows are populated unless the caller zeroes them.

**`calculate` on a 12 ft by 10 ft by 4 in slab** returned **1.25 m³ (1.63 yd³)** of concrete, over a no-waste volume of **1.13 m³ (1.48 yd³)**, **44 ft³**, **74 x 80 lb bags**, 107 x 25 kg, 134 x 20 kg, an edge-form run of **44 ft (13.4 m)**, four 4.8 m or 12 ft boards per side, and a compacted sub-base of 1.11 m³ with 2.07 tonnes of loose stone.

The arithmetic reproduces by hand. Twelve by ten feet at four inches is 40 ft³, which is **1.481 yd³** and the tool reports **1.48**. Forty-four cubic feet after the ten percent waste is **1.63 yd³**, and an 80 lb bag of mix yields about 0.6 ft³, so 44 divided by 0.6 is **73.3**, which the tool ceils to **74 bags**. Every figure checked agrees to the unit it is reported in.

**`get_takeoff` on `concrete-slab`** named four measurements (length, width, thickness, sub-base depth) and **fourteen calculators** the takeoff runs behind one set of dimensions, from curing compound and vapour barrier to rebar chairs, form release agent and the skip size. **`run_takeoff`** at 12 ft by 10 ft by 4 in with the sub-base set to **0 mm** returned 1.25 m³ of ready-mix, **2.23 L** of curing compound (0.2 L per m² over 11.15 m², which is the 120 ft² slab), **6 x 12 m rebar sticks**, **16 chairs**, one tie-wire coil, **7 x 2.4 m form boards**, one container of form release agent, and labour of **2.51 to 10.4 person-hours with 4.75 as the likely figure**. It labels labour a planning figure and never a price.

**`check_quote`** read a hand-written quote for the same slab. It stripped the money before reading ("the check compares quantities against your job, never prices, and judges no price"), then returned one row: formwork quoted at **5.08 boards against a 9 to 10 range**, marked `below the range`, with the concrete, sub-base stone, vapour retarder and rebar all reported as `missing` and a question to ask about each.

## Limits, measured

- **The quote parser read one row of two.** The quote text stated "Concrete: 2.0 cubic yards" and the concrete line was still returned as `missing`, and the four form boards of 12 ft were read as "5.08 x 2.4 m boards" rather than converted. Treat `check_quote` as a prompt for questions, not as a verdict on a quote.
- **A wrong input id is refused with the accepted list**, not silently defaulted. A call with `length`, `width` and `thickness` returned a 400-level refusal naming all fourteen accepted ids (`slabLength`, `slabWidth`, `slabThickness` and the rest). Good behaviour, and it means an agent cannot silently compute the page's opening figures by guessing field names.
- **Structural design is out of scope by design.** The calculator takes whatever thickness it is given and says so: thickness, mesh, bar spacing and cover are an engineer's figures for the ground and the loading.
- **No prices anywhere.** Labour hours are returned "for planning; never a price", and the guide states that a professional must decide the cost.

## Where it sits

The catalog carries construction and property data at the edges (contractor vetting, permits, property records) but nothing that computes a bill of materials with its arithmetic cited. That makes this the first estimating engine in the tree, and it is keyless, which means an agent can be pointed at it today without a vendor account.

If the job is a quantity, start with `search` and route on the kind prefix. If the job is a quote, read `check_quote` output as questions. If the job needs a price, this server will not answer it, and says so.

## See also

- [FileClerk MCP - UK Company Deadlines and Filed Figures](/hermes/mcp/servers/external/fileclerk-mcp/) - the same discipline applied to company filings: every date carries its basis
- [Royalty Clerk MCP - Texas Wells and Statutory Late Interest](/hermes/mcp/servers/external/royalty-clerk-mcp/) - the same discipline applied to state records: every figure carries its statute
- [External MCP Server Catalog](/hermes/mcp/servers/external/) - the full tree
