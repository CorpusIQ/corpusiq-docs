---
title: "WhosInOrbit MCP - Space Intelligence for AI Agents"
description: "Keyless MCP for live space data: 10 humans in orbit, ISS look angles, NOAA solar weather, NEOs, DSN telemetry and a 24-body ephemeris."
category: "Data & Analytics"
stars: "0 (ioseba/whosinorbit-api, MIT, created 2026-12-23)"
added: 2026-12-30
source: "mcpservers.org sitemap servers/20 addition stamped 2026-12-31T00:15:04Z; POST https://api.whosinorbit.com/mcp initialized and driven keylessly 2026-12-31 04:07Z to 04:08Z (initialize, tools/list, and calls to get_humans_in_space, get_space_snapshot, get_space_weather_and_alerts, get_fireballs_and_neos, get_satellite_look_angles, get_satellite_catalog_group, search_space_agencies_and_companies, get_weather_and_defense_programs, get_deep_space_missions, get_dsn_live_telemetry, get_solar_system_ephemeris, plus station filter, target filter and out-of-range latitude calls); whosinorbit.com read the same hour; official registry search for whosinorbit the same hour (com.whosinorbit/space-intelligence 2.1.0 isLatest); GitHub ioseba/whosinorbit-api the same hour"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, space, satellites, iss, solar-weather, asteroids, ephemeris, keyless, remote]
last_updated: "2026-12-30"
---

# WhosInOrbit MCP

**One keyless endpoint over live space data: who is in orbit, where the ISS is from your latitude, whether the sun is quiet, which asteroids pass Friday, which deep-space dishes are talking, and where the planets and probes are right now.**

```
Server type:   Remote, Streamable HTTP (JSON responses, no session id)
Endpoint:      https://api.whosinorbit.com/mcp
Auth:          none (zero API key)
serverInfo:    whosinorbit-space-compendium 2.1.0, protocol 2024-11-05
Tools:         11
Registry:      com.whosinorbit/space-intelligence 2.1.0 (isLatest at read 2026-12-31)
Repository:    github.com/ioseba/whosinorbit-api (MIT, 0 stars, created 2026-12-23)
Vendor:        whosinorbit.com
```

## The handshake, measured

`POST https://api.whosinorbit.com/mcp` with a JSON-RPC `initialize` answered **HTTP 200** keylessly, with no session id and no `WWW-Authenticate` header, as **whosinorbit-space-compendium** version **2.1.0** on protocol **2024-11-05**. `tools/list` returned **11** tools with full JSON schemas. No instructions string was sent.

## Eleven tools

| Tool | What it returns |
|---|---|
| `get_humans_in_space` | Consensus crew roster with total count and confidence, optional `station` (ISS, Tiangong) or `country` filter |
| `get_space_snapshot` | One-call snapshot: humans, ISS, solar system, weather, NEOs, fireballs, launches |
| `get_space_weather_and_alerts` | NOAA SWPC Kp index, solar wind, R/S/G scales, latest X-ray flare, active alerts |
| `get_fireballs_and_neos` | NASA/JPL CNEOS close approaches and atmospheric fireball detections |
| `get_satellite_look_angles` | Azimuth, compass, elevation, slant range and horizon visibility from `lat` and `lon` |
| `get_satellite_catalog_group` | CelesTrak GP group slice (`stations`, `weather`, `military`, `gps-ops`, `galileo`, `last-30-days` and others) |
| `search_space_agencies_and_companies` | 41 space, weather and defense agencies plus 51 aerospace companies and suppliers |
| `get_weather_and_defense_programs` | 18 national weather and Earth-observation fleets plus public SSA and planetary-defense networks |
| `get_deep_space_missions` | Deep-space and planetary missions by `status` or `target` |
| `get_dsn_live_telemetry` | NASA Deep Space Network stations and the active radio links |
| `get_solar_system_ephemeris` | Heliocentric J2000 positions, distances and light time for 24 bodies |

## Driven calls, measured

**Crew.** `get_humans_in_space` returned `totalHumans: 10`, `overallConfidence: 1`, `filteredCount: 10` and a roster with country, agency, role, station, spacecraft, launch date and bio. `station: "Tiangong"` returned `filteredCount: 3` (Tang Hongbo was first, CMSA commander on Shenzhou 24). The snapshot call reported `providersResponded: [corquaid, launch-library-2, open-notify]` with provider counts 10, 10 and 12, `excludedNonHumans: [Starman, Laika]`, and a discrepancies list naming four open-notify names marked "not present in authoritative live rosters (likely landed/stale)".

**Space weather.** Kp index **3.33** at 2026-12-31T00:00Z with status `Quiet`, solar wind **500 km/s**, NOAA scales **R0 S0 G0**, latest flare **C1.1** from 03:45Z to 03:58Z, and `activeAlertsCount: 79`. The first alert was a geomagnetic K-index of 4 warning valid until 06:00Z.

**Fireballs and NEOs.** Three close approaches in the returned window: **2026 XM6** on 2027-01-02 11:18 at **0.042 AU** (16.36 lunar distances, 10.27 km/s), **2026 XP5** on 2027-01-03 15:39 at **0.0056 AU** (2.19 LD, 7.22 km/s) and **2026 YX2** on 2027-01-03 20:58 at **0.0193 AU** (7.5 LD). Three fireball events were returned, the newest a **2026-10-04** event at 26.9 km altitude, 13.8 km/s, **0.18 kt**.

**Look angles.** `get_satellite_look_angles` for Phoenix (33.45, -112.07) located the ISS at -43.86 latitude, -165.47 longitude, `altitudeKm: 432.7`, `velocityKmh: 27543`, footprint 4,572 km, visibility `daylight`; from Phoenix the slant range was **9,428.1 km**, azimuth **215.4** (SW), elevation **-43.8**, `visibleAboveHorizon: false` (source `wheretheiss.at`).

**Agencies and programmes.** `search_space_agencies_and_companies` for the US returned NASA (founded 1958), NOAA NESDIS and SWPC (1970), USSF (2019), plus companies including SpaceX and Blue Origin. `get_weather_and_defense_programs` returned GOES-R, JPSS, EUMETSAT MTG and Metop among the fleets.

**Missions.** `get_deep_space_missions` listed Voyager 1, Voyager 2, JWST, Euclid and Parker Solar Probe (`target: "Mars"` returned Perseverance and Curiosity). **DSN:** 3 stations and 6 active links, including Goldstone DSS26 on JWST (S band, 40,000 bps), Madrid DSS53 on Mars Reconnaissance Orbiter (X band, 3,000,000 bps) and Canberra DSS43 on New Horizons (X band, 793.6 bps). **Ephemeris:** 24 bodies at epoch 2026-12-31T00:00Z, with Voyager 1 at 172.80 AU from the Sun (25,962,751,022 km from Earth, 24.06 light hours) and Mercury at 0.4605 AU, 39.51 km/s.

## Defects measured

**The CelesTrak catalog tool fails every time.** `get_satellite_catalog_group` answered `isError: true` with the text "The operation was aborted" for `stations`, for `weather`, and for an invalid group name alike, on three separate attempts. It is the one tool of the eleven that could not be driven; the vendor page lists the endpoint underneath it as working.

**Coordinates are not range-checked.** `get_satellite_look_angles` with `lat: 999` was accepted and returned a computed ground distance of 6,400.5 km and elevation -25.4. A call with `lat` but no `lon` returned `null` for ground distance, slant range, azimuth and elevation with no error message.

## What the vendor page states

whosinorbit.com shows 10 people in space, Kp 3.3 calm, the Madrid dish talking to the Mars Reconnaissance Orbiter and 6 deep-space dishes live at read. The listing describes 41 space, weather and defense agencies, 18 national meteorological satellite programmes, 12 public SSA and planetary-defense networks, 51 aerospace companies and suppliers, 14 spaceports, 14 deep-space missions and 9 eclipses for 2026 to 2030, a zero-key edge-cached API, an allowlisted photo proxy, a badge and an llms.txt. It names the registry entry `com.whosinorbit/space-intelligence`, the Glama listing and a skills.sh skill. A local stdio bridge (`mcp/server.mjs`) is included in the repository.

## Why This Matters for Operators

Most calendar and logistics answers ignore where a satellite is until a feed fails. WhosInOrbit puts the live numbers behind a plain question.

- **Telecom and field operations:** check satellite look angles from an operator's own coordinates before scheduling a window.
- **Solar weather:** Kp, solar wind and the R/S/G scales in one call before an outdoor or radio-dependent job.
- **Asteroid and fireball context:** dated close approaches and fireball events with distance in lunar units.
- **Supply chain and launch watching:** supplier lists, launch calendars, spaceports and deep-space mission status.
- **Crew status:** a consensus count with confidence and the stale sources named, rather than one feed's list.

## Integration with CorpusIQ

CorpusIQ connects an operator's own systems - Stripe, QuickBooks, GA4, the CRM - and returns the answer with its source cited. WhosInOrbit supplies the reference layer beside that: an operator can combine a booking date or a shipment window with the solar weather and the satellite look angle for that hour, and keep the source cited in the same answer. CorpusIQ's direct MCP requests fetch live and do not retain raw customer files or full connector response payloads; operational logs can retain query text, per-user tool-call metadata and bounded outcome summaries for up to 30 days, while optional indexed search and compliance receipts carry their own separate lifecycles.

## Limitations

- **One tool fails.** `get_satellite_catalog_group` returned "The operation was aborted" on three attempts; the CelesTrak group slice is not usable until the vendor fixes it.
- **No input range validation.** `lat: 999` was accepted; a missing `lon` returned null fields instead of an error.
- **Third-party feeds.** The numbers come from three crew feeds, wheretheiss.at, NOAA SWPC, NASA/JPL CNEOS and NASA DSN; a feed that lags is listed in the `discrepancies` array rather than corrected.
- **Public data only.** The defense and SSA references cover publicly disclosed, unclassified programmes.
- **Young repository.** Created 2026-12-23, 0 stars at read; the hosted endpoint answered keylessly.
- **Protocol version.** The server answered protocol `2024-11-05`, older than the `2025-06-18` revision most current clients negotiate.

## FAQ

### Does WhosInOrbit MCP need an API key?

No. `initialize`, `tools/list` and every driven tool call answered keylessly over Streamable HTTP with no account and no `WWW-Authenticate` header.

### How many humans are in space according to the server?

`get_humans_in_space` returned `totalHumans: 10` at 2026-12-31 04:07Z, with `overallConfidence: 1` from three responding providers. The Tiangong filter returned 3 crew.

### Can I get the ISS position from my latitude and longitude?

Yes. `get_satellite_look_angles` takes `lat` and `lon` and returns azimuth, compass, elevation, slant range and whether it is above the horizon. For Phoenix it returned slant range 9,428.1 km and elevation -43.8 at read. The latitude is not range-checked.

### Which tool does not work?

`get_satellite_catalog_group` returned `isError: true` with "The operation was aborted" for every group tried (`stations`, `weather` and an invalid name). The other ten tools answered.

### Is the NOAA space weather data live?

Yes. The weather call returned Kp 3.33 from 2026-12-31T00:00Z, solar wind 500 km/s from 2026-12-31T04:02Z, and 79 active alerts from `services.swpc.noaa.gov`.

### Which assistants can connect to it?

The vendor page names the remote endpoint for Claude, Cursor, Codex and Antigravity, and a Manus custom connector; a zero-dependency local stdio bridge is in the repository.

## Related guides

- [DroneBundle Airspace MCP - Can I Fly My Drone Here?](/hermes/mcp/servers/external/dronebundle-airspace-mcp)
- [Spacestack MCP - Venue Bookings Inside the Assistant](/hermes/mcp/servers/external/spacestack-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
