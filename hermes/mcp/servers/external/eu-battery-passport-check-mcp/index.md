---
title: "EU Battery Passport Check MCP - Reg 2023/1542"
description: "Keyless MCP answering whether a battery needs an EU battery passport from 18 February 2027 and which data points are still missing."
category: "Compliance"
stars: "n/a (hosted remote Streamable HTTP; keyless, free, read-only)"
added: 2026-12-27
source: "mcpservers.org servers/19 refill (offsite-ee-dpp-battery-passport-check, lastmod 2026-12-27T00:18:14Z); POST initialize, tools/list and five tools/call requests on https://offsite.ee/dpp/mcp read 2026-12-27 between 10:02Z and 10:08Z; official registry record ee.offsite/battery-passport-check 1.0.0; vendor page https://offsite.ee/dpp/battery-passport-check/ read the same hour"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, battery-passport, dpp, eu-regulation, compliance, keyless]
last_updated: "2026-12-27"
---

# EU Battery Passport Check MCP

**From 18 February 2027 a battery placed on the EU market needs a digital battery passport, and the rule turns on the battery type and, for industrial batteries, the energy in kWh. This server answers the two questions an assistant cannot safely guess: does this battery need a passport, and which of the required data points are still missing.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://offsite.ee/dpp/mcp
serverInfo:    offsite-battery-passport-check 1.0.0, protocol 2025-06-18
Auth:          None (no sign-in, no key)
Tools:         2
Registry:      ee.offsite/battery-passport-check 1.0.0
Vendor page:   https://offsite.ee/dpp/battery-passport-check/
Listed via:    mcpservers.org servers/19 refill (lastmod 2026-12-27T00:18:14Z)
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-06-18** as **offsite-battery-passport-check** **1.0.0**, `title: "EU battery passport check"`. A keyless `POST tools/list` answered **200** with **2** tools. Every answer names its source: Regulation (EU) 2023/1542, Articles 3, 13 and 77 and Annex XIII.

## The two tools

| Tool | Required | What it answers |
|---|---|---|
| `check_battery_passport` | `battery_type` (and `energy_kwh` for an industrial battery) | Whether a passport is required, from which day, who is responsible, and the QR code rule |
| `list_missing_passport_data` | `battery_type` (and `have`, the names of data points already held) | The required data points still missing, with who usually supplies each, whether per model or per battery, and who may see it |

Battery types are an enum: `light_vehicle`, `electric_vehicle`, `industrial`, `starter`, `portable`.

## What a call returns

- **`check_battery_passport`** on `electric_vehicle` answered: required from **18 February 2027**, one passport for **every individual battery** (Article 77(1)), the date that counts is when the battery is first made available in the EU, a battery placed on the market before that date needs none unless prepared for re-use, repurposed or remanufactured (Article 77(7)), and the QR code required from the same date opens the passport (Article 13(6)). It states this type needs **59** data points, and links a sample passport.
- **`check_battery_passport`** on `industrial` with `energy_kwh: 4.8` answered required from 18 February 2027 because industrial batteries **above 2 kWh** need a passport; without the energy the tool says the answer depends on it.
- **`list_missing_passport_data`** on `light_vehicle` without `have` returned "**Missing: 58 of the 58 required data points**" and grouped them by who usually supplies each: for example `battery.category` (battery category, per model, seen by everyone, XIII 1(a)), `economic_operator.registrant` (passport registrant), `passport.language`, `battery.warranty` (calendar-life warranty in years, XIII 1(m)) and `battery.waste_information` (XIII 1(s); Art 74(1)).
- **`list_missing_passport_data`** with unknown names in `have` returned `isError`: "3 of the names in have are not known. Call the tool without have to see the name of every required data point."

## Where the answers come from

The vendor states the check answers from Regulation (EU) 2023/1542, Articles 3, 13 and 77 and Annex XIII, and that the data-point list follows Offsite's battery-2 profile. It answers in English (the assistant can translate), is free, needs no account, and allows up to 300 calls a minute from one address. It gives information, not legal advice; to have a passport made the vendor offers a battery passport service.

## Why this earns its place

The catalog carried [PassportCraft MCP: EU Digital Product Passports](/hermes/mcp/servers/external/passportcraft-mcp/) for digital product passports generally and [CBAM Data MCP - EU Carbon Border Cost per Import Line](/hermes/mcp/servers/external/cbam-data-mcp/) for the carbon border mechanism, but nothing that checks the battery passport rule itself. For an importer, an e-bike or home-storage brand, or an agency preparing EU market access, the deadline, the energy threshold and the missing-data list are the three facts needed before printing a QR label.

## Recorded defects and caveats

- **The battery_type enum is strict.** `golf_cart` returned an error listing the five valid values: light_vehicle, electric_vehicle, industrial, starter, portable.
- **The `have` names must match the data-point names exactly.** Unknown names return an error asking you to call the tool without `have` first.
- **The tool does not check values.** It takes data-point names only, so it cannot tell whether a value is correct.
- **The source list is Offsite's profile.** Data points follow Offsite's battery-2 list of the Regulation's annex.
- **Information, not legal advice.** The vendor says so on every page and result.

## FAQ

### Do I need an account or an API key?

No. `initialize`, `tools/list` and all calls answered keyless on 2026-12-27; the vendor states it is free and read-only, with a limit of 300 calls a minute from one address.

### When does a battery need a passport?

From 18 February 2027 for every electric vehicle battery and every industrial battery above 2 kWh placed on the EU market; a battery placed on the market before that date needs none unless re-used, repurposed or remanufactured.

### Does the tool say who is responsible?

Yes: the company that places the battery on the EU market, which may authorise another operator in writing.

### How many data points does a battery passport need?

The tool reported 59 data points for an electric vehicle battery and 58 for a light vehicle battery, with a list naming each one and whether it is per model or per battery.

## Related guides

- [PassportCraft MCP: EU Digital Product Passports](/hermes/mcp/servers/external/passportcraft-mcp/)
- [CBAM Data MCP - EU Carbon Border Cost per Import Line](/hermes/mcp/servers/external/cbam-data-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
