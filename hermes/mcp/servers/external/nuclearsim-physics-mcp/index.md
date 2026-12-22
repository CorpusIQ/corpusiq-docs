---
title: "NuclearSimulator Physics MCP - Blast Scaling Reference"
description: "MIT-licensed local stdio server returns Glasstone and Dolan nuclear effects radii offline: four tools, two resources and a twelve-device catalog."
category: "Science / Research"
stars: "0 stars (GitHub kstling/nuclearsim-physics-mcp, read 2026-12-22)"
added: 2026-12-22
source: "chatmcp/mcpso issue #10470 (NuclearSimulator Physics MCP, December 22, 2026 night sweep); npm nuclearsim-physics-mcp 1.0.0 installed and driven over stdio on 2026-12-22 (initialize, tools/list, resources/list, prompts/list, nine tools/call requests); https://nuclearsimulator.com/mcp read the same day; Official MCP Registry io.github.kstling/nuclearsim-physics-mcp 1.0.0 published 2026-12-22T09:24:56Z"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, physics, nuclear, reference, calculator, npm, stdio, local]
last_updated: "2026-12-22"
---

# NuclearSimulator Physics MCP

**Nuclear effects numbers are easy for a language model to improvise and hard to check. This server answers them from a fixed 240-point lookup table in an MIT-licensed local stdio package: blast, thermal and cloud radii for a yield, a side-by-side comparison, twelve historical devices and thirty-six reference locations, with no API key and no network call once installed.**

```
Server type:   Local, stdio (npm nuclearsim-physics-mcp 1.0.0, bin nuclearsim-physics-mcp)
Install:       npx -y nuclearsim-physics-mcp   (Node.js 20+)
Auth:          none (offline, no API key)
Tools:         4 (calculate_blast_effects, compare_yields, lookup_historical_device, list_reference_locations)
Resources:     2 read-only (nuclearsim://catalog/devices, nuclearsim://methodology/glasstone-dolan)
Prompts:       1 (compare-historical-devices)
Protocol:      2025-06-18 at initialize
Server:        nuclearsim-physics-mcp 1.0.0 (websiteUrl https://nuclearsimulator.com/mcp)
Registry:      io.github.kstling/nuclearsim-physics-mcp 1.0.0 (published 2026-12-22T09:24:56Z)
Category:      Science / Research
License:       MIT
Repo:          https://github.com/kstling/nuclearsim-physics-mcp
Docs:          https://nuclearsimulator.com/mcp
```

## The handshake, measured

The package was installed from npm at version 1.0.0 (two runtime dependencies: `zod` and `@modelcontextprotocol/server`) and its stdio binary driven directly. `initialize` answered on protocol **2025-06-18** as `nuclearsim-physics-mcp` **1.0.0** with the `tools`, `resources` and `prompts` capabilities. Its instructions state it is for educational, historical and scientific reference and does not provide weapon design, manufacturing or operational deployment information. `tools/list` returned **4** tools, `resources/list` **2** resources, `prompts/list` **1** prompt.

## Four deterministic tools

| Tool | Inputs | What it returns |
|---|---|---|
| `calculate_blast_effects` | `yield_kt` 0.001 to 500000; `burst_mode` airburst or surface; `unit` metric, imperial or both | Fireball radius, 20 / 5 / 1 psi overpressure radii, 3rd-degree thermal radius, stabilized cloud top altitude, energy, a Little Boy multiple and a 3D globe link |
| `compare_yields` | `items` 2 to 4 (`yield_kt` or `device_slug`, optional label); `burst_mode`; `unit` | Side-by-side radii with nonlinear scaling ratios (blast, thermal, yield) |
| `lookup_historical_device` | optional `query` (slug or search term), optional `burst_mode` | All 12 public historical devices, or one device with its radii, reference page and globe preview |
| `list_reference_locations` | optional `query`, `category` all / cities / historical_sites, optional `device_slug` | 25 global reference cities and 11 historical nuclear sites with coordinates and page links |

## The physics table, as published in the server's own resource

`nuclearsim://methodology/glasstone-dolan` returned a JSON document describing the model:

- Source: "GOFAI/glasstone (MIT) - Brode overpressure + Soviet thermal", calibrated against NUKEMAP 2.76 reference points, generated 2026-11-12
- 240 samples over a yield range of 0.1 to 50,000 kt, in metres and kt
- Thermal thresholds: air **13.63**, ground **5.39** cal/cm2
- Supported yield range 0.001 to 500,000 kt; calibrated table 0.1 to 50,000 kt
- Interpolation: log-space linear interpolation across 240 yield samples per burst mode, stated under 1.1% error against the reference curve
- Extrapolation exponents: overpressure radii and height of burst 1/3, fireball 0.39, thermal 0.41, cloud top 0.25 at low yield and 0.18 at high yield
- Methodology page: https://nuclearsimulator.com/about

The vendor's MCP page states the table has 100% parity with the NuclearSimulator web engine and that the server excludes casualty calculations.

## Driven: blast effects at two yields

- `calculate_blast_effects` with `yield_kt: 15`, `burst_mode: "airburst"`, `unit: "both"` returned: fireball **266 m**, 20 psi "N/A (below 20 psi at ground level)", 5 psi **1.65 km**, 1 psi **4.83 km**, 3rd-degree thermal **1.84 km**, stabilized cloud top **6.60 km**, energy **62.76 TJ** (1x Little Boy 15 kt), and a globe link tagged `weapon=little-boy&mode=airburst`.
- The same tool with `yield_kt: 1000`, `burst_mode: "surface"`, `unit: "metric"` returned: fireball **1.27 km**, 20 psi **2.21 km**, 5 psi **4.65 km**, 1 psi **14.3 km**, thermal **12.3 km**, cloud top **19.6 km**, energy **4184 TJ** (66.667x Little Boy 15 kt).
- A deliberate bad input, `yield_kt: -5`, returned `isError: true` and "Input validation error: Invalid arguments for tool calculate_blast_effects: yield_kt: Too small: expected number to be >=0.001".

## Driven: comparison, device and location catalogs

- `compare_yields` with Little Boy (15 kt) against Tsar Bomba (`device_slug: "tsar-bomba"`, 50 Mt), airburst, metric: **5 psi 1.65 km to 21.5 km (13.08x)**, **thermal 1.84 km to 47.9 km (26.028x)**, **yield 3333.333x**. That is the notable number: blast scales roughly with the cube root of yield while thermal reach grows faster, so a 3,333-fold yield increase gives 13x the 5 psi radius and 26x the thermal radius.
- `lookup_historical_device` with no query listed **12** devices: Little Boy 15 kt, Fat Man 21 kt, W76-2 8 kt, W76-1 90 kt, W87 300 kt, W88 455 kt, B83 1.20 Mt, B53 9 Mt, Ivy Mike 10.4 Mt (surface), Castle Bravo 15 Mt (surface), B41 25 Mt, Tsar Bomba 50 Mt. With `query: "little-boy"` it returned the device line, radii, reference page `https://nuclearsimulator.com/weapons/little-boy` and a globe preview link.
- `lookup_historical_device` with `query: "nonexistentxyz"` returned `isError: true` with the message "No historical device matched" and the full list of twelve available slugs.
- `list_reference_locations` with `category: "historical_sites"` returned **11** sites (Trinity Site, Hiroshima, Nagasaki, Semipalatinsk, Enewetak Atoll, Bikini Atoll, Nevada Test Site, Novaya Zemlya, Lop Nur, Moruroa, Pokhran); with no filter it returned **36** (25 cities, 11 historical sites); with `query: "tokyo"` it returned 1, Tokyo.

The `compare-historical-devices` prompt takes optional `first_device` and `second_device` slugs and returns a structured comparison prompt.

## Where this earns its place

The catalog's science shelf has hydrology and public-data servers but no physics reference before this. NuclearSimulator Physics MCP is the first deterministic nuclear-effects calculator in the tree: it replaces an improvised LLM answer with a table and stated interpolation, exposes the method as a readable resource, and runs offline as a local stdio package with no account. It is useful to anyone who needs bounded physics numbers (blast, thermal, cloud-top radii) with a provenance trail rather than a guess.

## Limits

- The calibrated table covers 0.1 to 50,000 kt; the tool accepts 0.001 to 500,000 kt and power-law extrapolates outside the band, as the methodology resource states.
- At 15 kt airburst the 20 psi radius read "N/A (below 20 psi at ground level)"; that is the model's answer, not a missing field.
- The server provides no casualty figures and no weapon design or deployment guidance; the website states it is for educational, scientific and historical reference.
- `package.json` declares the MIT license and the LICENSE file is MIT; the GitHub repository metadata API answered NOASSERTION for the licence at this read.
- GitHub stars read **0** and the registry record was published the same day as this sweep; the server is one day old at this pass.
- The npm package declares Node.js 20 or newer and pulls two dependencies (`zod` and `@modelcontextprotocol/server`) on install.

## Verification

- npm `nuclearsim-physics-mcp` 1.0.0 installed and the stdio binary driven on 2026-12-22; `initialize` answered protocol 2025-06-18 as `nuclearsim-physics-mcp` 1.0.0 with tools, resources and prompts.
- `tools/list` 4 tools; `resources/list` 2; `prompts/list` 1; the methodology resource read.
- `calculate_blast_effects` driven at 15 kt airburst and 1000 kt surface, plus a rejected negative yield (`isError: true`).
- `compare_yields` driven on Little Boy against Tsar Bomba.
- `lookup_historical_device` driven with no query (12 devices), a valid slug and an unknown slug (`isError: true`).
- `list_reference_locations` driven unfiltered (36), by `category: historical_sites` (11) and by query (Tokyo).
- Official MCP Registry `io.github.kstling/nuclearsim-physics-mcp` 1.0.0, published 2026-12-22T09:24:56Z, isLatest; GitHub `kstling/nuclearsim-physics-mcp` responded 200; listing issue #10470.
- No account, key or network call was used; the run was fully local over stdio.

## Frequently asked

### Does this server need an API key or an account?

No. It is a local stdio package installed from npm; after the package is fetched, every calculation runs offline. No credential is read or sent.

### What model are the numbers based on?

Glasstone and Dolan (1977) scaling laws, via a 240-point log-space lookup table calibrated against NUKEMAP 2.76 reference points. The server publishes the method as the `nuclearsim://methodology/glasstone-dolan` resource, including thermal thresholds and extrapolation exponents.

### How does it handle yields outside the table?

The calibrated table spans 0.1 to 50,000 kt while the tool accepts 0.001 to 500,000 kt; outside the calibrated band the methodology resource states power-law extrapolation with the published exponents (cube root for overpressure, 0.39 fireball, 0.41 thermal).

### Does it give casualty estimates or weapon design information?

No. The server instructions state it does not provide weapon design, manufacturing or operational deployment information, and the vendor page says the MCP excludes casualty calculations.

### What history does it include?

Twelve public historical devices, from Little Boy and Fat Man to Tsar Bomba, plus 25 reference cities and 11 historical nuclear sites, each with a page link and, for devices, a 3D globe preview link.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 22, 2026 (Night)](/hermes/mcp/sweeps/sweep-december22-2026-night)
- [AgenticHydroMate MCP - Hydrology Basins and Streamflow](/hermes/mcp/servers/external/agentic-hydromate-mcp/)
