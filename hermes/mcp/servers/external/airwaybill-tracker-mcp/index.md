---
title: "Air Waybill Tracker MCP - Air Cargo AWB Lookup, Check Digit"
description: "Four keyless tools that name the airline behind an air waybill, verify its check digit, link to the carrier tracking page and build a ONE Record waybill."
category: "Commerce & E-Commerce"
stars: "listing via chatmcp/mcpso issue #10010 (December 16, 2026)"
added: 2026-12-16
source: "chatmcp/mcpso issue #10010 (Air Waybill Tracker, December 16, 2026 midday supplement sweep); https://airwaybilltracker.com/mcp initialized and driven keylessly on 2026-12-16 with tools/list and eleven tools/call requests"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday-supplement, air-cargo, logistics, keyless]
last_updated: "2026-12-16"
---

# Air Waybill Tracker MCP

**Every air cargo shipment is keyed to an eleven-digit air waybill: three digits for the airline, eight for the serial, the last a check digit. Air Waybill Tracker reads that number without a key: it names the airline, verifies the check digit, points to the carrier's own tracking page, and exports the shipment as an IATA ONE Record JSON-LD waybill.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://airwaybilltracker.com/mcp
Auth:          none (free and keyless; an optional API key adds the direct airline
               link and batch lookups: free 250 a month, then from $29 a month)
Tools:         4 keyless (track_awb, validate_awb, find_carrier, awb_to_onerecord)
Protocol:      2025-06-18 at initialize
Server:        airwaybilltracker 1.1.0 (title Air Waybill Tracker)
Category:      Commerce & E-Commerce
```

## The handshake, measured

`initialize` answered **200** keylessly, stateless, with no session id, as **airwaybilltracker 1.1.0** on protocol **2025-06-18**. `tools/list` returned **4** tools with JSON schemas. The server instructions state it covers **164 carriers** and does not return live flight status: it directs the caller to `tracking.open_url`, which opens the shipment on the airline's own tracking page.

## Four tools, all keyless

| Tool | What it answers |
|---|---|
| `track_awb` | Identify the airline for an air waybill or courier tracking number, check the check digit, return the tracking link and embed the ONE Record waybill |
| `validate_awb` | Format and check-digit validation of an eleven-digit air waybill, with the airline prefix named |
| `find_carrier` | Cargo airlines by three-digit AWB prefix or by name, with the tracking page |
| `awb_to_onerecord` | An IATA ONE Record (cargo ontology 3.3.0) JSON-LD waybill, optionally with origin, destination, pieces, weight, reference and expected delivery |

## What it returned, driven

**Validation.** `validate_awb` on `176-12345675` returned `check_digit: ok`, `known_prefix: true`, carrier **Emirates SkyCargo**, message *Valid format and check digit.* The same serial with the last digit changed (`176-12345674`) returned `check_digit: bad` and *The check digit does not match: the serial is probably mistyped.* An eleven-digit number with an unassigned prefix (`000-12345675`) returned `known_prefix: false`, `carrier: null` and `check_digit: null`, with the note that the airline does not use the standard check digit; prefix **123** (**Nauru Airlines**) returned `check_digit: unverified` for the same reason. `999-1234567` was refused as *Not an 11-digit air waybill number.*

**Carrier lookup.** `find_carrier` on `176` and on `Emirates` each returned one row: prefix **176**, **Emirates SkyCargo**, short name **Emirates**, tracking page `https://airwaybilltracker.com/track/emirates-skycargo/`. `cargo` returned **25** carriers; `DHL` returned **6** prefix rows (024 DHL Air UK, 144, 155, 615, 936 and 992 DHL Aviation). The vendor's own `/api/v1/carriers` endpoint reported `count: 176` records over **168** distinct carrier names, against the vendor's llms.txt line of **164 unique carriers across 176 prefix records**.

**Tracking.** `track_awb` on `176-12345675` returned `type: air_waybill`, carrier **Emirates SkyCargo**, `tracking.open_url` `https://airwaybilltracker.com/track/view.html?awb=176-12345675` and `how: deep`. Keyless, `carrier_url` is `null` and the response says the direct airline link comes with an API key (`https://airwaybilltracker.com/api/#pricing`). Courier numbers are recognised as a separate `type: courier`: **FedEx** `123456789012` (prefix 023) and **UPS** `1Z999AA10123456784` (prefix 406, UPS Air Cargo) both returned an `open_url`; a DHL number in the `JD...` form, `JD0146000038895`, returned `isError: true` with *Not a recognisable air waybill ... or courier tracking number.*

**ONE Record.** `awb_to_onerecord` on `176-12345675` with origin **LHR**, destination **DXB**, **3** pieces, **120.5 kg**, reference **PO-42** and expected delivery **2026-12-20** returned a JSON-LD `@graph` with the contexts `cargo` (`https://onerecord.iata.org/ns/cargo#`), `ccodes`, `awb` and `xsd`: a `cargo:Waybill` of type `cargo:MASTER`, prefix **176**, number **12345675**, the carrier party **Emirates SkyCargo**, `departureLocation` **LHR** and `arrivalLocation` **DXB** as IATA airport-code `CodeListElement`s, `otherIdentifiers` reference **PO-42**, one `WaybillLineItem` with `pieceCountForRate: 3` and `rateGrossWeight` **120.5** KGM, a linked `cargo:Shipment` with total gross weight **120.5** KGM, and a `cargo:LogisticsEvent` `DLV` (*Delivered*) with `eventTimeType: cargo:EXPECTED` and `eventDate` **2026-12-20T00:00:00Z**.

## Limits, measured

- **No live status.** The server states it does not return live flight status; `tracking.open_url` opens the airline's own tracking page.
- **The direct airline link needs a key.** Without one `carrier_url` is `null`; the optional API key also unlocks batch lookups (free 250 a month, then from $29 a month).
- **Courier coverage is partial.** FedEx and UPS numbers were recognised; a DHL `JD...` number returned an in-band error.
- **Prefix coverage is 176 registry rows.** The live `/api/v1/carriers` endpoint returned 176 prefix records over 168 distinct names (four carriers hold two prefixes each); the vendor llms.txt states 164 unique carriers across 176 prefix records.
- **Some airlines do not use the standard check digit.** Prefix 123 (Nauru Airlines) answered `check_digit: unverified` rather than ok or bad.
- **Read-only.** All four tools are lookups; no tool writes to the carrier or the registry.
- **Not for domestic parcel lookups.** Only air waybills and FedEx, UPS and DHL courier numbers are accepted.

## Where this earns its place

The catalog carried ocean container tracking ([Container Tracking MCP](/hermes/mcp/servers/external/container-tracking-mcp)), parcel tracking ([Ship24 Tracking MCP](/hermes/mcp/servers/external/ship24-tracking/)), freight quotes ([Plain Freight MCP](/hermes/mcp/servers/external/plainfreight-mcp)) and customs data, but nothing for the air waybill itself. Air Waybill Tracker is the first guide for the air cargo waybill surface: the three-digit airline prefix, the standard check digit, the carrier tracking link, and a full IATA ONE Record JSON-LD export, all keyless. It sits at **★★★☆☆** on the Commerce & E-Commerce shelf beside the Ship24 and Plain Freight guides.

## Frequently asked

### Do I need an API key or an account?

No. `initialize`, `tools/list` and every `tools/call` in this pass answered **200** with no credential, no account and no OAuth. An optional key adds `carrier_url` and batch lookups.

### What numbers does it accept?

An eleven-digit air waybill in any spacing (`176-12345675` or `17612345675`), or a FedEx, UPS or DHL courier tracking number.

### Does it return live tracking status?

No. It identifies the airline and validates the number, then returns the link that opens the shipment on the airline's own tracking page.

### Does it write anything?

No. All four tools are read-only lookups.

### How do I connect it?

```json
{
  "mcpServers": {
    "airwaybilltracker": {
      "url": "https://airwaybilltracker.com/mcp"
    }
  }
}
```

No header, key or OAuth step is required. Official MCP Registry name: `com.airwaybilltracker/awb-tracker`.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [Container Tracking MCP - Ocean Freight Visibility](/hermes/mcp/servers/external/container-tracking-mcp)
- [Ship24 Tracking MCP - Package Tracking](/hermes/mcp/servers/external/ship24-tracking/)
- [MCP Server Discovery - December 16, 2026 (Midday Supplement)](/hermes/mcp/sweeps/sweep-december16-2026-midday-supplement)
