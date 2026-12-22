---
title: "JointLib MCP - Eurocode Checks From Chat"
description: "Keyless Eurocode calculators for structural engineers: 15 tools, a 66-calculator catalogue, steel, concrete and geotechnical checks with source links."
category: "Engineering / Structural & Geotechnical"
stars: "n/a (hosted vendor server; registry 1.1.0 published December 22, 2026)"
added: 2026-12-22
source: "chatmcp/mcpso issue #10480 (JointLib, December 22, 2026 midday sweep); https://jointlib.com/mcp initialized and driven keylessly on 2026-12-22 (initialize, tools/list, thirteen tool calls plus seven catalogue queries); https://jointlib.com/mcp/studio probed and answered 401 with WWW-Authenticate; Official MCP Registry com.jointlib/jointlib read the same day; https://jointlib.com/en/mcp read the same day"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, midday, engineering, structural, eurocode, geotechnical, keyless]
last_updated: "2026-12-22"
---

# JointLib MCP

**A structural engineer asks the assistant for a buckling check and the assistant usually computes from memory. JointLib replaces that arithmetic with a Eurocode calculator catalogue: `find_calculator` returns the id and input schema, `run_calculator` returns the design value and a link to the same calculator on jointlib.com. The anonymous endpoint needs no key and exposes 15 tools over a 66-calculator catalogue.**

```
Server type:   Remote, Streamable HTTP (SSE-formatted replies)
Endpoint:      https://jointlib.com/mcp  (keyless calculators)
Studio:        https://jointlib.com/mcp/studio  (OAuth 2.1, account required)
Auth:          none on /mcp; OAuth 2.1 on /mcp/studio (scope mcp.geo)
Tools:         15 keyless
Protocol:      2025-06-18 at initialize
Server:        JointLib 1.0
Registry:      com.jointlib/jointlib 1.1.0 (Official MCP Registry, published 2026-12-22T13:29:20Z)
Category:      Engineering / Structural & Geotechnical
Website:       https://jointlib.com/en/mcp
Filing:        chatmcp/mcpso issue #10480
```

## The handshake, measured

`initialize` at `https://jointlib.com/mcp` answered **HTTP 200** in `text/event-stream` on protocol **2025-06-18** as **JointLib** version **1.0**, with `logging`, `prompts`, `resources` and `tools` capabilities and no session header. `tools/list` answered **15** tools. Fourteen are annotated `readOnlyHint: true`; the single exception is `footing_design`, which returns a `footing_id` and a link so the report and drawing tools can be called on it.

The server's own instructions tell the model to search `find_calculator` and run the match with `run_calculator` "instead of computing from memory", to call `footing_design` rather than separate calculators for an isolated footing, to pass structural-analysis forces as load sets rather than maxima mixed from different combinations, and to send the finite element and steel-joint requests to `https://jointlib.com/mcp/studio`.

## Fifteen keyless tools

| Tool | Read-only | What it does |
|---|---|---|
| `find_calculator` | yes | Searches the catalogue by query, exact id or domain (`steel`, `concrete`, `timber`, `actions`, `geotechnics`, `foundations`, `statics`), 1 to 10 results, and returns each calculator's `input_schema`. |
| `run_calculator` | yes | Runs one calculator id with its inputs and returns named results, the verdict and a link to the calculator on jointlib.com. |
| `steel_section_properties` | yes | Section properties from the European catalogue: HEA, HEB, HEM, IPE, UPN, SHS, RHS, CHS. |
| `material_properties` | yes | Characteristic and design values for concrete C12/15 to C90/105, steel grades and timber classes. |
| `rc_section_capacity` | yes | Bending and shear resistance of a rectangular or T reinforced concrete section, EN 1992-1-1. |
| `column_design` | yes | Rectangular reinforced concrete column check with axial force and biaxial moments. |
| `punching_shear_ec2` | yes | Punching shear at a column, EN 1992-1-1 §6.4. |
| `bearing_capacity_ec7` | yes | Bearing resistance of a strip, rectangular or circular shallow foundation, EN 1997-1 Annex D. |
| `slope_stability` | yes | Factor of safety of a layered slope by Bishop's simplified method. |
| `single_pile_capacity` | yes | Axial compressive capacity of a single bored or driven pile, layer by layer. |
| `earth_pressure_coefficients` | yes | Rankine and Coulomb coefficients plus K0 from the overconsolidation ratio. |
| `footing_design` | no | Designs an isolated footing (pad plus pedestal) and returns one `footing_id` and one link. |
| `footing_report` | yes | Calculation report (.docx) for a designed footing, with a download link. |
| `footing_dxf` | yes | Footing drawing (.dxf) with a download link valid for one hour. |
| `open_footing_in_browser` | yes | Link that opens the footing page on jointlib.com already filled and calculated. |

## The calculator catalogue: 66 ids, 60 returned at the page cap

`find_calculator` reports `total_in_catalog` **66** on the anonymous endpoint. The seven domain queries at the 10-result cap returned **60** distinct ids: **steel** 10 (compression, tension plate holes, bending, shear, bending-shear interaction, bending-axial section, flexural buckling, LTB restraint spacing, LTB M_cr, beam-column stability), **concrete** 10 (punching shear, RC section capacity, cover, anchorage and laps, torsion, beam SLS, minimum reinforcement, biaxial column, Mx-My envelope, seismic detailing), **timber** 10, **actions** 8, **geotechnics** 10, **foundations** 6 and **statics** 6.

The vendor page lists more calculators across the same groups (wind, snow and snow drift on multi-span roofs and special roofs, combinations, road signs in DXF, a slotted-beam and strut-and-tie model among them), and the side bar advertises a Studio layer the anonymous endpoint does not expose.

## Driven: five checks with the numbers returned

- `run_calculator` `steel_flexural_buckling` for a **HEB 200** in **S355** under **300 kN** with 3.0 m buckling lengths: `N_b,y,Rd` **2,500 kN**, `N_b,z,Rd` **1,880 kN**, `N_b,T,Rd` **2,240 kN**, governing mode **z**, utilisation **0.16**, verdict **OK**.
- `run_calculator` `rebar_anchorage_lap_length` for a **16 mm** bar in **C30/37** at full design stress: `f_bd` **3.04 MPa**, `l_b,rqd` **572 mm**, `l_bd` **497 mm**, lap `l_0` **703 mm**.
- `rc_section_capacity` for a **300 x 500 mm** section in **C25/30** with 3 bars of 16 mm: `d` **460 mm**, `As1` **603 mm²**, `x` **65.6 mm**, `M_Rd` **114 kNm** against a 150 kNm moment, utilisation **1.32**, verdict **NOT OK**.
- `bearing_capacity_ec7` for a **2 x 2 m** footing at **1.5 m** depth in soil with gamma **18 kN/m³**, cohesion **10 kPa** and phi **30°**: `q_ult` **1,460 kPa**, `R_k` **5,840 kN**, with `N_q` **18.4**, `N_c` **30.1**, `N_gamma` **20.1**.
- `slope_stability` for a **10 m** slope at **30°** in one layer (gamma 18, c 5, phi 30): **FS 1.47**, verdict **marginal**.
- `earth_pressure_coefficients` at phi **30°**: `Ka_rankine` **0.333**, `Kp_rankine` **3.0**, `K0` **0.5**.
- Section and material lookups: `steel_section_properties` on HEB 200 returned **61.3 kg/m**, `A` **78.1 cm²**, `I_y` **5,700 cm⁴**, `W_pl,y` **643 cm³**; `material_properties` on concrete C30/37 returned `f_ck` **30 MPa**, `f_cd` **20 MPa**, `E_cm` **32,800 MPa**.
- Error path: `run_calculator` with an unknown id returned `isError: true`, code `invalid_input`, message "Unknown calculator id. Use find_calculator to search the catalogue."

## The studio endpoint behind OAuth

`https://jointlib.com/mcp/studio` answered `initialize` with **HTTP 401**, `WWW-Authenticate: Bearer resource_metadata="https://jointlib.com/.well-known/oauth-protected-resource/mcp/studio", scope="mcp.geo"`. The server's instructions name the extra surface there: a geotechnical finite element solver (excavations, retaining walls, slopes, foundations, staged construction), steel joints (`joint_read_selected`, `joint_from_example`, `joint_from_parameters`, `joint_check`, `joint_run_fem`), and the `footing_design` flow with a saved project. The registry record lists both remotes. No account was created and the studio was not driven.

## Where this earns its place

The catalog carried no structural engineering guide before this pass: a search for `eurocode` and `structural` in the index returned nothing. JointLib is the first entry whose answers carry a code clause (EN 1993-1-1 §6.3.1, EN 1992-1-1 §8.4, EN 1997-1 Annex D) and a numeric result that an engineer can check, and it is reachable with no key. `run_calculator` returns the inputs it actually used in the same response, so a wrong assumption is visible rather than buried in the arithmetic.

## Limits

- The anonymous endpoint covers the building-code calculators. The finite element solver, isolated footing design with saved projects and the steel joints sit at `/mcp/studio` behind OAuth, and the vendor page names no price there ("Create a free account"; the filing lists the pricing as free during beta).
- The receipts carry the national annex used: `material_properties` returned `national_annex: EN`, while the vendor page and filing note Romanian annexes for actions (EN 1990/1991).
- `footing_design` is not read-only (it returns an id and a link to a saved footing); the pass called only the read-only tools and did not create a footing.
- A few calculator ids are reachable only through `find_calculator` (the domain queries returned 60 of the stated 66).

## Verification

- `initialize` at `https://jointlib.com/mcp` answered HTTP 200 (text/event-stream) on protocol 2025-06-18 as JointLib 1.0, with instructions.
- `tools/list` returned 15 tools; annotations read on all 15.
- `find_calculator` driven by query (`steel column buckling`, `anchorage length EN 1992`), by id (`steel_flexural_buckling`) and by all seven domain values; `total_in_catalog` 66.
- `run_calculator` driven on two real calculators and one unknown id (clean `isError`); eight named tools driven.
- `/mcp/studio` answered 401 with resource_metadata and scope `mcp.geo`.
- Official MCP Registry `com.jointlib/jointlib` version 1.1.0 isLatest, published 2026-12-22T13:29:20Z (1.0.0 published 2026-12-22T11:54:48Z); vendor page `https://jointlib.com/en/mcp` read 200; listing issue #10480.

## Frequently asked

### Does JointLib need an API key?

No for the calculator endpoint. `initialize`, `tools/list` and every read-only call driven this pass answered with no credential. The studio endpoint at `/mcp/studio` requires an OAuth 2.1 sign-in with a JointLib account.

### Which standards does JointLib calculate?

Eurocodes with the EN national annex by default: EN 1993-1-1 for steel, EN 1992-1-1 for concrete, EN 1995 for timber, EN 1990/1991 for actions, EN 1997 for geotechnics and foundations, plus beam statics. `material_properties` returns the annex it used.

### What is the difference between `/mcp` and `/mcp/studio`?

`/mcp` is keyless and exposes 15 tools over the calculator catalogue. `/mcp/studio` adds the geotechnical finite element solver, steel joint checks, saved footing design projects and the report and drawing outputs behind an account.

### Does JointLib show its work?

`run_calculator` returns the sentence it built the answer from (e.g. `f_y = 355 MPa; A = 78.1 cm²; lambda_z = 0.775; chi_z = 0.678; N_b_z_Rd = 1880 kN`) in the tool result and a link to the same calculator on jointlib.com, and the inputs it used are echoed in the response.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 22, 2026 (Midday)](/hermes/mcp/sweeps/sweep-december22-2026-midday)
