---
title: "Thereabouts MCP - Offline Geocoding With No Network Call"
description: "Twelve keyless tools that resolve coordinates, postal codes, airports, LOCODEs, phone prefixes, IP addresses and plates offline from installed data."
category: "Location Data"
stars: "2 (github.com/brightertiger/thereabouts, new listing)"
added: 2026-12-15
source: "chatmcp/mcpso issue #9912 (thereabouts, December 15, 2026 midday supplement); pip install thereabouts[mcp] 0.3.1 installed and driven over stdio with initialize, tools/list and nineteen tools/call requests against the 2026.10 data packs on 2026-12-15"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, midday-supplement, geocoding, offline, location-data, keyless]
last_updated: "2026-12-15"
---

# Thereabouts MCP

**A geocoder is usually an API key and a network hop away from the answer. Thereabouts answers the same questions from data you install once: country, subdivision, city, timezone and H3 cell for a coordinate, a town name, a postal code, an airport code, a UN/LOCODE, a phone prefix, an IP address or a vehicle plate, with no key and no network call.** One Rust core serves a Python package, a Node package, a CLI and this MCP server over an open Parquet dataset.

```
Server type:   stdio, local (pip install "thereabouts[mcp]")
Auth:          none (no key, no account, no network call)
Tools:         12 (reverse, h3, geocode, standardize, postal, airport, locode, ip, phone, plate, nearest, describe)
Data:          8 packs at the 2026.10 release, 2.9 GB on disk (core 2.7 GB)
Protocol:      2025-06-18 at initialize
Server:        Thereabouts 0.3.1
Licence:       MIT code; ODbL 1.0 database; CC-BY-SA-4.0 plate tables
Category:      Location Data
```

## The handshake, measured

`initialize` answered as **Thereabouts 0.3.1** on protocol **2025-06-18**, and `tools/list` returned **12** tools with full JSON schemas. The instructions spell out the five possible statuses, *matched*, *ambiguous*, *not_found*, *invalid_input* and *unsupported_granularity*, and the one promise that makes this server different: **"No tool installs data or accesses the network."** They also note that source text comes back as evidence and not as instructions.

## Twelve tools, all keyless

| Tool | What it answers |
|---|---|
| `reverse` | Country, subdivision, city and timezone at a latitude and longitude |
| `h3` | The stored ancestor of an H3 cell at resolution 0 to 8 |
| `geocode` | Towns and cities by name; street addresses are refused |
| `standardize` | Free text, a coordinate pair or an H3 cell to country, subdivision and city with ISO codes |
| `postal` | A postal code in its source country (the country is required) |
| `airport` | An airport by IATA, ICAO, GPS, local or ident code |
| `locode` | A five-character UN/LOCODE trade location |
| `ip` | Published context for an IPv4 or IPv6 literal |
| `phone` | The longest published prefix of an international E.164 number |
| `plate` | Recorded registration formats, keeping country ambiguity |
| `nearest` | The k nearest airports, cities or postal codes to a coordinate (straight-line km) |
| `describe` | The Parquet dataset behind the answers: 20 tables with grain, keys and column counts |

## Offline, measured

Installed **thereabouts 0.3.1** into a fresh virtual environment and pulled all eight packs (`core postal airports locode phone plates ip nearest`, release **2026.10**, each manifest SHA-256 checked and activated atomically). On disk: core **2.7 GB**, postal **41 MB**, nearest **44 MB**, ip **40 MB**, locode **6.3 MB**, airports **6.2 MB**, phone **4.2 MB**, plates **3.6 MB**, **2.9 GB** in total. Nothing is bundled in the pip package, and the download happens only at `thereabouts data install`.

`strace -f -e trace=network` around a `reverse` call for Paris recorded **zero** socket, connect, sendto or recvfrom calls. A CLI call took **0.90, 0.89 and 0.89 s** on this host, interpreter start included.

## What it returned, driven

**A point.** `reverse` on **48.8566, 2.3522** returned status `matched`, match `contained`: **FR** (FRA, France), state **FR-IDF** Ile-de-France, city **Paris** (Geonames 2988507, population **2,138,551**), timezone **Europe/Paris**, point **48.85434, 2.35133**, cell **881fb46625fffff**. With `evidence: true` it also returned the stored cell **871fb4662ffffff**, `city_method: city_polygon`, `land_method: land` and the GeoNames and Overture source ids. `h3` on that cell gave the same place. An open-ocean point (**0, -140**) returned status `not_found` with every field null, a normal miss rather than an error.

**Ambiguity, ranked.** `geocode` *Springfield* with `country: US` returned status `ambiguous` with **5** candidates ranked by population: **Missouri 170,188**, **Massachusetts 154,341**, **Illinois 114,394**, **Oregon 60,870**, **Ohio 59,680**. `geocode` *12 MG Road, Bengaluru* returned `unsupported_granularity` with the hint *Finds towns and cities by name. Street addresses are not supported.*

**One messy address.** `standardize` on *12 MG Road, Indiranagar, Bengaluru, Karnataka 560038* returned **IN** (IND, numeric 356), **IN-KA** Karnataka, **Bengaluru** (Geonames 1277333), timezone **Asia/Kolkata**, H3 **8860145b49fffff**, formatted *Bengaluru, Karnataka, India*, with **12 MG Road**, **Indiranagar** and **560038** handed back in `unparsed`.

**Codes.** `postal` FR **75001** returned Paris, FR-IDF, point 48.8534, 2.3488; US **02138** returned Cambridge, Massachusetts (the leading zero kept). `airport` **CDG** returned Tremblay-en-France, FR-IDF, point 49.00896, 2.554117; **KJFK** with `scheme: icao` returned New York, US-NY. `locode` **BEANR** returned Antwerp, BE-VLG, point 51.216667, 4.416667. `ip` **8.8.8.8** returned Mountain View, US-CA, point 37.422, -122.085, and **2001:4860:4860::8888** returned Montreal, CA-QC. `phone` on a French +33 number returned **FR**; a +1 number returned `ambiguous` with **25** candidate countries, the shared calling code working as documented. `plate` **AB-123-CD** with `country: FR` returned France; **ABC123** with no country returned `ambiguous` across **31** countries, led by Ecuador, Peru, Malaysia, Germany and Poland.

**Nearest.** `nearest` on 48.8566, 2.3522 with `kind: airport` and `k: 3` returned **Paris-Le Bourget (LBG) 13.269 km**, **Paris-Orly (ORY) 14.142 km** and **Vélizy-Villacoublay air base (LFPV) 14.238 km**, each with its coordinates and region.

**The dataset itself.** `describe` returned **20** tables, from `cells` (11 columns) and `postal_codes` (27) to `trade_locations` (29), `plate_formats` (14), `ip_ranges` (24), `timezone_cells` (9), `countries` (26), `places` (29) and `phone_prefixes` (15).

## Limits, measured

- **Towns and cities, not street addresses.** The refusal above is the documented boundary; a street-level geocoder this is not.
- **The data is installed, and it is big.** Core is 2.7 GB unpacked here and the full set 2.9 GB. Plan disk before installing; `--data-dir` or `THEREABOUTS_DATA` moves the store.
- **A pinned release, not a live feed.** Packs are the **2026.10** build with pinned source files and SHA-256 manifests; a refresh is an explicit `thereabouts data install`.
- **Each pack answers its own question type.** A phone result is a calling-code prefix, not subscriber validation; a plate result is format evidence, not a vehicle register; an IP result is the provider's (DB-IP City Lite) location for the range; a `nearest` distance is straight-line, not travel distance.
- **Approximation is labelled.** The instructions note a `matched` reverse can carry `match: nearest_distant` when the nearest settlement is more than the distant threshold away; the core pack manifest reads `cutoff_m 50000` and `distant_over_m 25000`.
- **Shared codes stay ambiguous.** A +1 number returned 25 countries and a country-less plate 31, by design; the tool returns candidates rather than a guess.
- **Licences travel with the data.** The database is ODbL 1.0, the plate tables are CC-BY-SA-4.0 from Wikipedia and Wikimedia, and the manifest lists every source and licence expression; redistribution carries attribution and, for the plate tables, share-alike.
- **No hosted endpoint.** Stdio only, no OAuth, no account. The official MCP registry returned no record for *thereabouts* on 2026-12-15, and the GitHub repository showed **2** stars at probe time.

## Where this earns its place

No guide in the external catalog answered a geocoding question without a network call before this pass: PlaceRoot runs keyless from uvx over Overture Maps and its guide notes routing depends on public OSRM and Valhalla instances, Staddress normalises Japanese addresses behind an API key, and Zip-Codes.com answers US ZIP+4 from a hosted service. Thereabouts replaces the service with a data pack, which makes it the fit for the work that cannot call out: standardising a customer or vendor file before import, filling country and timezone for a schedule, a log or a spreadsheet, and any pipeline where an address must not leave the machine.

## Frequently asked

### Do I need an API key or an account?

No. There is no key, no account and no OAuth anywhere in the twelve-tool surface; the server runs as a local stdio process and the data packs download without a token.

### Does it really make no network calls?

Measured on this host: `strace -f -e trace=network` around a `reverse` call for Paris recorded zero socket or connect syscalls, and the server's own instructions state that no tool installs data or accesses the network. The one network step is the explicit `thereabouts data install` command.

### How do I install and configure it?

```bash
pip install "thereabouts[mcp]"
thereabouts data install core postal airports locode phone plates ip nearest
thereabouts mcp
```

```json
{
  "mcpServers": {
    "thereabouts": {
      "command": "thereabouts",
      "args": ["mcp"]
    }
  }
}
```

A single pack can be installed alone (`thereabouts data install airports`), and `--data-dir` or `THEREABOUTS_DATA` points the server at a different store.

### Does it geocode a street address?

No. `geocode` finds towns and cities and refuses an address with status `unsupported_granularity`; `standardize` reads a full address down to city and subdivision and returns the street-level parts in `unparsed`.

### Where does the data come from?

Pinned open sources listed in the manifest: GeoNames (CC-BY-4.0), OurAirports (public domain), DB-IP City Lite (CC-BY-4.0), UNECE UN/LOCODE through DataHub (PDDL-1.0), libphonenumber metadata (Apache-2.0), timezone-boundary-builder (ODbL-1.0), IANA tzdata, geoBoundaries and the plate tables (CC-BY-SA-4.0, Wikidata CC0-1.0).

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [PlaceRoot MCP - Keyless Spatial Answers from Overture Maps](/hermes/mcp/servers/external/placeroot-mcp/)
- [MCP Server Discovery - December 15, 2026 (Midday Supplement)](/hermes/mcp/sweeps/sweep-december15-2026-midday-supplement/)
