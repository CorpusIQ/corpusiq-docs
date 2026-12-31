---
title: "GTLA Airspace Signals MCP - California Airspace & QuietSky"
description: "Keyless sandbox MCP for California airspace activity: police helicopter holds, wildfire tankers, pursuit corridors and neighborhood quietness scores."
category: "Data & Analytics"
stars: "0 (gtla-live/gtla-mcp-server, MIT client connector only, created 2026-12-16)"
added: 2026-12-31
source: "mcpservers.org sitemap servers/20 addition gtla-airspace-signals-and-quietsky-mcp stamped 2026-12-31T05:29:11Z; POST https://gtla.live/api/v1/commercial/mcp initialized and driven keylessly 2026-12-31 10:01Z to 10:04Z (initialize, tools/list and all 14 tools/call, plus out-of-range latitude, missing lon and unknown tool refusals); gtla.live/signals and gtla.live/quietsky read the same hour; official registry live.gtla/gtla-airspace-intel 1.2.0 isLatest at read; GitHub gtla-live/gtla-mcp-server and its LICENSE, npm @gtla/mcp-server 1.2.0"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, airspace, aviation, wildfire, quietness, cnel, california, sandbox, remote]
last_updated: "2026-12-31"
---

# GTLA Airspace Signals MCP

**One sandbox endpoint over California airspace activity: which police helicopters are holding over a block, where a pursuit is heading, what wildfire tankers are flying, and how loud the sky was over a neighbourhood last month.**

```
Server type:   Remote, Streamable HTTP (JSON responses, no session id)
Endpoint:      https://gtla.live/api/v1/commercial/mcp
Auth:          none (the free evaluation sandbox; an API key is optional)
serverInfo:    gtla-airspace-intel 2026-12-12, protocol 2025-03-26
Tools:         14 (all readOnlyHint true)
Registry:      live.gtla/gtla-airspace-intel 1.2.0 (isLatest at read 2026-12-31)
npm:           @gtla/mcp-server 1.2.0
Repository:    github.com/gtla-live/gtla-mcp-server (0 stars, created 2026-12-16, MIT client connector only)
Vendor:        gtla.live (GTLA Productions, Inc.)
```

## The handshake, measured

`POST https://gtla.live/api/v1/commercial/mcp` with a JSON-RPC `initialize` answered **HTTP 200** with no `Authorization` header at all, no session id and no `WWW-Authenticate` header, as **gtla-airspace-intel** version **2026-12-12** (a date-form version) on protocol **2025-03-26**. The response carried `x-gtla-auth-mode: unauthenticated_sandbox`, `x-gtla-feed-mode: evaluation_sandbox`, `x-gtla-clean-room: verified` and `x-gtla-mcp-version: 2025-03-26`. The same call with `Authorization: Bearer gtla_eval_sandbox_2026` (the key the registry names) answers identically. `tools/list` returned **14** tools, every one with `readOnlyHint: true` and `destructiveHint: false`.

The `instructions` string is the product brief: it names the 14 read-only tools, says to start with `get_socal_active_events` for a regional overview, `check_location_airspace_risk` for one site, `assess_wildfire_portfolio_exposure` for up to 25 California properties, `get_statewide_fire_resource_saturation` for statewide aerial drawdown, or `compare_block_quietness`, `get_shoot_acoustic_window` and `score_portfolio_batch` for QuietSky acoustics, and that the endpoint runs free in the read-only evaluation sandbox.

## Fourteen tools

| Tool | What it returns |
|---|---|
| `get_socal_active_events` | Active Southern California airspace alerts: moving pursuits, long police helicopter holds, multi-agency convergence, aerial fire attack, watch-zone alerts, TFR notices, fixed-wing activity |
| `check_location_airspace_risk` | Airspace activity and safety risk around one coordinate and radius (lat 32.0 to 36.5, lon -121.5 to -114.0, radius 0.5 to 150 km) |
| `get_active_pursuit_corridors` | Projected path polygon for each active pursuit, 1 to 20 minutes ahead, optional CHP dispatch context |
| `get_area_baseline` | Normal historical helicopter visit lengths for a neighbourhood slug and agency (LAPD, LASD, CHP, FIRE, NEWS, SDPD, SDSO, RSO, OCSD) |
| `get_fixed_wing_activity` | Fixed-wing law-enforcement orbits (CHP Airvans, LASD planes) and wildfire Air Attack or heavy air-tanker activity |
| `get_utility_powerline_patrols` | Low-altitude electric-utility patrols: pole-fault hovers and corridor sweeps, optional Red Flag filter |
| `get_wildfire_response_latency` | Wildfire initial-attack latency stopwatches, drop-pattern pass summaries and tanker-base turnaround |
| `prepare_pilot_request` | Drafts a plain-English 30-day pilot brief and a mailto link; makes no outbound call |
| `assess_wildfire_portfolio_exposure` | Scores 1 to 25 California properties against the 21 California air tanker and Firehawk bases |
| `get_statewide_fire_resource_saturation` | Statewide, Southern or Northern California aerial firefighting drawdown across all 58 counties |
| `get_property_airspace_quietness_score` | QuietSky 0 to 100 Airspace Quietness Score, CNEL burden and nightly orbit counts for one neighbourhood or coordinate |
| `compare_block_quietness` | Side-by-side QuietSky comparison for 2 to 5 neighbourhoods or coordinates |
| `get_shoot_acoustic_window` | Film and exterior-shoot acoustic brief: quietest window and worst three hours for a location |
| `score_portfolio_batch` | Batch QuietSky scoring for a list of sites (up to 25 in the free sandbox; up to 250 on a paid key) |

## Driven calls, measured

All **14** tools answered HTTP **200** with `isError: false` against the unauthenticated sandbox on 2026-12-31 10:01Z to 10:04Z.

**Regional events.** `get_socal_active_events` returned `count: 8` with `feedDegraded: false`. The first event (`evt_pursuit_20261210_0405_a1f48f`, `pursuit_moving`, severity 4, `evidenceTier: corroborated`) was headed "I-405 South multi-ship freeway pursuit tracked with CHP CAD and Caltrans D7 closures ahead", naming LAPD Air Support N225LA, CHP Air Operations N984HP and Sky5 N925TV. Its timestamp is 2026-12-10, a fixture date (see the sandbox note below).

**One location.** `check_location_airspace_risk` at Beverly Hills (34.0736, -118.4004, 10 km) returned `verdictLevel: "unusual"` and the headline "2 active Southern California airspace events within 10 km ... 3 competing Los Angeles TV news helicopters stacked tightly over Beverly Hills with zero municipal CAD". The `telemetryCoverage` block reports a 120 nm Southern California ADS-B circle centred at 33.82, -117.9, `inTelemetryCoverage: true`, `distanceFromCenterNm: 29.21`.

**Wildfire.** `get_statewide_fire_resource_saturation` returned `waterHelitankersAirborne: 3`, `retardantAirtankersAirborne: 0`, `scoopersAirborne: 0`, `airAttackCommandAirborne: 1`, `totalAirborneFireAssets: 4`, `activeFireIncidentsCount: 1` and `drawdownLevel: "elevated"` at `updatedAtIso: 2026-10-16T20:46:00.000Z`. `get_wildfire_response_latency` returned a `sandboxNotice` naming the fixtures (Norte Fire and Hemet Foothills) and `liveCaptureStartedDate: 2026-12-23`. `assess_wildfire_portfolio_exposure` on two coordinates returned `propertyCount: 2`, `closestBaseDistanceKm: 18.6`, `furthestBaseDistanceKm: 35.46`, `medianNearestBaseDistanceKm: 27.03`, `countInsideActiveRedFlag: 2` and `californiaBasesEvaluated: 21`.

**Pursuits and fixed wing.** `get_active_pursuit_corridors` returned `count: 1`: the I-405 South corridor from Sherman Oaks, `speedMph: 75`, `headingDeg: 177`, `horizonMin: 8`, `corridorHalfWidthKm: 1.5`, `providerMode: "gtla_vector"`, `googleRoutesBytesUsed: 0`. `get_fixed_wing_activity` returned `count: 2`; the first was a sustained orbit near Echo Park by CHP Air 51 (N140HP, a GippsAero GA8-TC320 Airvan) for 7 minutes at 5,201 ft, 1.1 mi radius, 113 mph. `get_utility_powerline_patrols` returned `count: 2`, the first a `pole_fault_hover` by Southern California Edison (N413CE, hex a4df7c) over the Malibu Canyon WUI portfolio.

**QuietSky.** `get_property_airspace_quietness_score` for `beverly-hills` returned `quietnessScore: 73.8`, grade `Quiet`, `cnelBurden: 28.4`, `nightOrbitCount: 1`, `totalPasses30d: 42`, `maxDisruptionScore: 54.2`, `avgDisruptionScore: 24.8`. `compare_block_quietness` on Beverly Hills and Chinatown returned for Beverly Hills a score of 75.7, grade B+, `basinPercentile: 66`, `ambientFloorDba: 41.4`, `peakEventDba: 82.9`, `avgNightlySpikes: 0.1` and a quietest window of 1:00 AM to 4:00 AM PT. `get_shoot_acoustic_window` for `studio-city` returned 65.7, grade B, `basinPercentile: 49`, ambient floor 43.2 dBA, peak event 84.5 dBA, quietest window 4:00 AM to 7:00 AM PT and worst three hours 7:00 PM to 10:00 PM PT. `score_portfolio_batch` scored two sites at `tierMaxItems: 25`, `sandboxCapped: false`, Beverly Hills 75.7 B+.

**Baseline.** `get_area_baseline` for `beverly-hills` and agency LAPD returned `cleanVisitCount: 33` against `minRequiredCleanVisits: 8`, `insufficientCleanSample: false`, `medianSec: 72`, `p95Sec: 295`, `p99Sec: 615`, `maxSec: 906`, `holdsGe10MinCount: 1` (share 0.0303), `citywideMedianSec: 88`, `localToCitywideRatio: 0.82`.

**Pilot draft.** `prepare_pilot_request` with an organization, use case and corridor resolved the corridor (`burbank`, 34.1808, -118.309), reported `pilotWindowDays: 30`, `contactEmail: signals@gtla.live`, `outboundNetworkCallsMade: 0` and a local baseline for Burbank (sample 22, median 82 s, p95 290 s, p99 440 s, max 470 s).

## The data tier: a labelled evaluation sandbox

Only `get_socal_active_events`, `check_location_airspace_risk`, `get_active_pursuit_corridors`, `get_area_baseline`, `get_fixed_wing_activity` and `get_utility_powerline_patrols` answered without a preview flag. The remaining tools answered with `dataStatus: "sandbox_preview"` or `sample_preview`, `sandbox: true` and a `captureNote` or `sandboxNotice`. The fire-latency notice is explicit: it is a "Deterministic evaluation_sandbox sample preview illustrating the clean-room wildfire initial-attack latency stopwatch schema (Norte Fire & Hemet Foothills fixtures). Live clean-room ledger capture began 2026-12-23 for authenticated commercial keys." The QuietSky note says the same for the CNEL quietness score.

So: **the shapes, tool names and fields are real; the specific numbers above are illustrated fixtures unless a commercial key is attached, and the server labels them as such in every response.** The active-events fixture is dated 2026-12-10.

## Defects and limits measured

- **Range checks work.** `check_location_airspace_risk` with `lat: 999` returned JSON-RPC `-32602` "Parameter \"lat\" (999) exceeds maximum 36.5." on the coordinate schema, where the worst earlier servers accept nonsense coordinates.
- **Missing arguments and unknown tools refuse cleanly.** `lat` with no `lon` returned `-32602` "Missing required parameter \"lon\" for tool check_location_airspace_risk." and an unknown tool name returned `-32602` "Unknown MCP tool ... " with the full `availableTools` list.
- **An unknown neighbourhood is not an error.** `get_area_baseline` with `areaSlug: "not-a-real-place-xyz"` answered 200 with `areaFound: false` and `cleanVisitCount: 0`, so always read `areaFound`.
- **Coverage is Southern California.** Most tools are bounded to the 120 nm ADS-B circle and the coordinate schema caps latitude at 36.5. Statewide wildfire saturation is the exception; it reports all 58 counties.
- **One vendor key, two products.** The same endpoint serves GTLA Signals (airspace events, wildfire, pursuit) and QuietSky (CNEL quietness, acoustics) behind one key.
- **Version drift.** `serverInfo` version is `2026-12-12` (a date, not a semver); the registry record is `1.2.0` and the npm package `1.2.0`. The 14-tool count matches the registry description of 1.2.0, while the GitHub repository description still says 11 tools.
- **License is split.** The LICENSE file is "MIT License (Client Connector Software Only)" for the connector; the data is licensed commercially.

## What the vendor page states

gtla.live/signals lists flat per-organization pricing with no per-seat charge: a 30-day live pilot at $2,000 once for up to 10 Watch-Zones and one destination (no automatic renewal), Connect Southern California at $2,000 a month for up to 25 Watch-Zones (includes 11 MCP tools and wildfire records for all 58 counties), Connect Statewide at $3,500 a month for up to 100 Watch-Zones, and Enterprise custom. It says the feeds are commercially licensed flight data and public agency records, that private aircraft owners are masked, and that alerts are leads for review.

gtla.live/quietsky lists a Homebuyer Pass at $29 once, Agent Pro at $149 a month, a Film and TV Sound Check at $99 one-time, the Acoustics API at $499 a month ("Live API key for REST & 14-tool MCP server"), and enterprise multi-state data at $1,800 to $5,500 a month. The registry description for 1.2.0 names a self-serve $170/mo Builder and $499/mo Builder Acoustics; the QuietSky page read on 2026-12-31 listed the $499 Acoustics API tier and the $149 Agent Pro tier, not a $170 line.

## Why This Matters for Operators

Most operators only learn their site sits under a police helicopter corridor or an airport approach path after a customer complains. GTLA turns that into a question the assistant can answer before the lease or the shoot.

- **Insurers and risk desks:** score a portfolio of 1 to 25 properties against the 21 California air tanker bases and the active Red Flag count, and read the statewide aerial drawdown index.
- **Commercial real estate and PropTech:** compare quietness scores across two to five blocks and batch-score up to 250 sites on a paid key.
- **Film and TV production:** find the quietest exterior shoot window and the worst three hours for a location before a sound mixer is booked.
- **Security and newsroom desks:** check what is circling a campus or an incident and whether a pursuit corridor is heading toward it.
- **Utilities:** see low-altitude utility patrols and canyon sweeps alongside Red Flag conditions.

## Integration with CorpusIQ

CorpusIQ connects an operator's own systems - Stripe, QuickBooks, GA4, the CRM - and returns the answer with its source cited. GTLA Airspace Signals supplies the reference layer beside that: an operator can combine a property record or an event date with the airspace activity and quietness score for that location, and keep the source cited in the same answer. CorpusIQ's direct MCP requests fetch live and do not retain raw customer files or full connector response payloads; operational logs can retain query text, per-user tool-call metadata and bounded outcome summaries for up to 30 days, while optional indexed search and compliance receipts carry their own separate lifecycles.

## Limitations

- **Sandbox preview data.** The free sandbox returns labelled deterministic fixtures for wildfire latency, saturation, portfolio exposure and the QuietSky acoustics tools; live clean-room capture began 2026-12-23 for commercial keys.
- **Southern California first.** The coordinate schema bounds lat 32.0 to 36.5 and lon -121.5 to -114.0; statewide coverage is the paid Statewide tier.
- **Commercial data licence.** The repository licence covers the client connector only; the data is sold on the vendor's plans.
- **One key, two price lists.** Signals and QuietSky list separate plans on two pages and the key is the same.
- **Young repository.** Created 2026-12-16, 0 stars at read.

## FAQ

### Does GTLA Airspace Signals MCP need an API key?

No. `initialize`, `tools/list` and all 14 driven tool calls answered keylessly at `https://gtla.live/api/v1/commercial/mcp` with `x-gtla-auth-mode: unauthenticated_sandbox`; the registry names `gtla_eval_sandbox_2026` as an optional sandbox bearer.

### Is the airspace alert data live?

Only partly. Six tools answered without a preview flag; the fire-latency, saturation, portfolio-exposure and QuietSky tools carry `dataStatus: "sandbox_preview"` and say live clean-room capture began 2026-12-23 for authenticated commercial keys. The active-events fixture is dated 2026-12-10.

### How many tools does it expose?

Fourteen, all with `readOnlyHint: true`: regional events, location risk, pursuit corridors, area baseline, fixed-wing activity, utility patrols, wildfire latency, portfolio exposure, statewide saturation, four QuietSky acoustic tools and a pilot-request drafter.

### What is the QuietSky score?

A 0 to 100 airspace quietness score built on California Title 21 CNEL helicopter data. Beverly Hills read 73.8 (grade Quiet) and 75.7 (grade B+) in two calls; Studio City read 65.7 (grade B) with a quietest window of 4:00 AM to 7:00 AM PT.

### What happens with a bad coordinate?

The server refuses out of range. `lat: 999` returned JSON-RPC `-32602` "Parameter \"lat\" (999) exceeds maximum 36.5."; a missing `lon` returned `-32602` "Missing required parameter \"lon\" ...".

### Which assistants can connect to it?

Any Streamable HTTP MCP client. The registry lists a single remote at `https://gtla.live/api/v1/commercial/mcp`; an npm server package (`@gtla/mcp-server` 1.2.0) is also published.

## Related guides

- [DroneBundle Airspace MCP - Can I Fly My Drone Here?](/hermes/mcp/servers/external/dronebundle-airspace-mcp)
- [Airside Labs Aviation Tools MCP - Provenance-Backed Aviation](/hermes/mcp/servers/external/airside-aviation-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
