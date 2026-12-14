---
title: "Zemanium MCP: Geothermal Depth, Casing and Cost Data"
description: "Keyless geothermal siting data: depth-to-temperature models, casing stress, Nevada output and 25 simulated LCOE cases."
category: "Data & Analytics"
stars: "n/a (hosted; keyless, read-only, no account)"
added: 2026-12-14
source: "queue #9794 read 2026-12-14 at 10:00 MST; POST initialize, tools/list and eight tools/call requests on https://zemanium.com/mcp read 2026-12-14 between 17:05Z and 17:30Z; every figure quoted from a returned payload"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, geothermal, energy, open-data, nevada, lcoe, keyless]
last_updated: "2026-12-14"
---

# Zemanium MCP

**Geothermal siting is a chain of estimates: how deep to the heat, whether the casing survives the quench, what the plant would cost to run, and what the regulator actually measured. Zemanium publishes the chain as eleven keyless read-only tools over open data, with every result naming its page, licence and whether the number is measured, a model on measured data, or a simulation.**

## The handshake, measured

`initialize` answered **200** as **zemanium 1.1.0** on protocol **2025-03-26**, titled *Zemanium geothermal data and calculators*. Its instructions state that each result names its page, source, label and licence, and define the labels: *measured* from a regulator or a database, *[MODEL]* as Zemanium's model on measured data, and *SIMULATED* for registered simulation campaigns. `tools/list` answered **200** with **11** tools. No session header was issued and none was needed.

## What it returned, driven

**Depth to temperature at a point.** `get_depth_to_temperature` at latitude **39.5**, longitude **-119.5** hit a cell with **161** measured heat-flow sites and a median heat flow of **121 mW/m²**. Median depths: **3.01 km** to 150 °C (p10 to p90 **2.52 to 3.61**), **4.12 km** to 200 °C (**3.45 to 4.96**), **5.25 km** to 250 °C (**4.38 to 6.34**), **6.4 km** to 300 °C (**5.32 to 7.73**) and **8.73 km** to 400 °C (**7.24 to 10.61**), with the best-site chance of reaching each within 5 km at **1.0** down to **0.918** at 400 °C. The result is labelled *[MODEL] on measured heat flow (IHFC Global Heat Flow Database 2024); conduction only* and CC BY 4.0.

**Superhot rock sites.** `get_superhot_rock_sites` at limit **3** led with **-17.69, -48.58** at a **250 mW/m²** heat flow, an **84.5%** chance of 400 °C within 6 km, a median **3.855 km** to 400 °C, heat at **$133.87** per kW median (p20 **$91.32**, p80 **$214.14**), a well cost of **$22.04m** median, **160.9** rig days and **171.8 MW** of heat. The second row was **-38.1163, 176.2496** at **78.2%** and **3.686 km**. Depth is labelled *[MODEL]* and cost *SIMULATED*.

**Casing thermal stress.** `calculate_casing_thermal_stress` with defaults (grade **L80**, API buttress, **9.625 in** outside diameter, **11.99 mm** wall, cemented at **60 °C**, peak **450 °C**, cooled to **20 °C**, **300** days at peak, **1** cycle, brine) returned a free growth of **60.8 mm** per 12 m pipe, a restrained thermal stress at peak of **950 MPa** against a minimum yield at peak of **424 MPa**, compression yield from **247 °C**, an axial force of **3,713 kN** on **8,757 mm²** of steel, and a tension after cooling of **632 to 1,056 MPa**, which is **114% to 191%** of minimum yield. The chance the string fails came back as **1** from a **SIMULATED** table of **1,000** strings per case; the solver's share of the growth is **0.99**.

**Levelised cost cases.** `get_geothermal_cost_cases` returned **25** simulated GEOPHIRES 3.18.3 cases at **200 °C** and **240 °C**, **50**, **100** or **294 kg/s** per well and **7** or **12 in** diameter. LCOE runs from **$48.05/MWh** (240 °C, 294 kg/s, 12 in) to **$374.75/MWh** (200 °C, 50 kg/s, 12 in); the 200 °C, 100 kg/s, 7 in case priced at **$202.64/MWh**. **Three** cases carry a null LCOE, and a filter for `temperature_c 250` returned no cases because the 25 sit at 200 and 240. The stated boundary: **25 years**, **90%** utilization, **8%** real discount, **5%** gross auxiliaries, **$8** per exported MWh variable O&M and **$107.5m** fixed capital.

**Nevada plant output.** `get_nevada_plant_output` returned **29** plants and a state total of **5,031,338 MWh** in **2025** against **4,977,851** in **2024**, from a series that begins at **2,884,163** in **2010**; the note says 2026 covers January to July. Plant **BEO** doubled from **128,098** MWh in 2024 to **195,934** in 2025. The source is the Nevada Division of Minerals export of **09/29/2026**, labelled *measured, operator-reported, unaudited*.

**Fervo's Project Red.** `get_project_red_record` for June to October 2026 returned two reported months: production **18,244,800** gallons at a **242 °F** mean wellhead temperature in June (injection **27,931,680** gal at **75 °F**) and **22,812,480** gallons at **316 °F** in July (injection **29,502,720** gal at **86 °F**). The latest month is **2026-07-31**.

**And the well record.** `get_superhot_wells_record` returned **21** wells drilled into supercritical or near-supercritical rock worldwide, with peak temperature, casing, connections, cement record, outcome and sources, the description noting seven lost their casing.

Not driven in this pass: `get_casing_quench_table`, `get_hot_well_casing_record`, `get_project_red_forecast` and `get_nevada_field_temperature`.

## Limits, measured

- **Conduction only.** The instructions and the depth result both say the depth model is conduction-only; volcanic and hydrothermal fields are outside it.
- **Separate labels on every number.** Depth is a model on measured heat flow, cost is simulated, the Nevada output is measured and unaudited. Read each label before quoting the figure.
- **A fixed 25-case grid.** Cost cases exist only at the 200 °C and 240 °C grid points, so an off-grid temperature filter returns an empty list rather than an interpolation.
- **US-centric regulatory series.** Nevada plant output and Project Red are state regulator extracts; the depth model is global on land, with the default drilling cost of **$433** per foot taken from the first six Cape Station wells (NLR 2025).
- **Read-only.** Every tool reads open data; nothing writes or acts.
- **A research shelf, not an operator workflow.** It informs a siting or investment question; it does not model a specific well's geology beyond the heat-flow cell.

## Where this earns its place

Energy analysts and anyone pricing a geothermal project can chain the depth estimate, the casing stress check, the cost case and the Nevada regulator data from one keyless server, each figure carrying its source page and label. It sits at **★★★☆☆** on the data shelf: a narrow vertical, exact where it is measured, honest where it is modelled.

## Frequently asked

### Do I need an API key?

No. All **11** tools listed and the eight driven calls answered keyless at HTTP **200** with no account.

### What do the labels mean?

*measured* comes from a regulator or a database, *[MODEL]* is Zemanium's model on measured data and *SIMULATED* is a registered simulation campaign. The depth result is a model on measured heat flow; the cost cases are simulated; the Nevada output is measured and unaudited.

### Does it cover hydrothermal resources?

The depth tool is conduction-only, and its instructions say volcanic and hydrothermal fields are not represented. The superhot-rock sites and casing records are measured site lists.

### What does it say geothermal power costs?

The 25 simulated cases span **$48.05 to $374.75 per MWh** under a boundary of 25 years, 90% utilization, 8% real discount, 5% gross auxiliaries, $8/MWh variable O&M and $107.5m fixed capital.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
