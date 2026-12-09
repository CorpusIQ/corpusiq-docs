---
title: "Dotslug MCP - Domain and Handle Availability"
description: "Check a name across 30 TLDs and 30 developer and social handles without a key, with three-year registrar quotes and renewal prices."
category: "Business Operations"
stars: "n/a (hosted endpoint, keyless to 15 units a day)"
added: 2026-12-09
source: "chatmcp/mcpso issue #9310 filed 2026-12-09T08:33:50Z; POST initialize, tools/list and two tools/call requests on https://dotslug.com/mcp read 2026-12-09 between 10:05Z and 10:08Z; registry record and vendor docs at dotslug.com"
relevance: "★★☆"
tags: [mcp, discovery, sweep, night, domain-availability, rdap, whois, handles, naming, brand, registrar-pricing, keyless, remote-mcp]
last_updated: "2026-12-09"
---

# Dotslug MCP

**Naming a product means answering the same question eight times in eight tabs: is this taken, what does it cost for three years, and is the handle free everywhere.** This answers it in one call across ten core TLDs by default, thirty on request, any ICANN TLD by name, and thirty developer, creator and social handles - with registrar quotes rather than advertising prices.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://dotslug.com/mcp
Auth:          none for Core checks up to 15 units a day per IP; optional Bearer or X-API-Key from dotslug.com/account
Tools:         4
Protocol:      2025-06-18
Server:        dotslug 1.2.0
Metering:      Core 1 unit, Extended 2 units, Deep Social 3 units
Operator:      dotslug.com (product source closed, docs at github.com/dotslug/docs)
```

## The handshake, measured

`initialize` with no credential answered **200** as **dotslug** version **1.2.0** on protocol **2025-06-18**, declaring the tools capability. Its own `instructions` string states the meter before any tool is called: *"Check domain availability across 30 curated TLDs (10 core default; presets: core, brand, tech, creator, all) or any ICANN TLD with zero-affiliate direct registrar quotes (3-year total, first-year, renewal), plus 30 developer, creator, and social handles. Tiered unit metering: Core 1 unit, Extended 2 units, Deep Social 3 units."*

| Tool | What it does |
|---|---|
| `check_name` | One name across the 10 default TLDs plus the handle set: availability, the best three-year registrar quote, the cheapest first year and the cheapest renewal, each with a buy link |
| `check_domains` | Domains only, across a preset (up to 30 TLDs) or any ICANN TLD passed explicitly |
| `check_handles` | Developer, creator and social handles only, up to 30 platforms, defaulting to github, x, npm and others |
| `check_batch` | Several candidate names in parallel; anonymous Core tops out at 3 names inside the 15-unit daily allowance |

Availability is resolved upstream rather than guessed, and the response says which method answered: every driven row carried `"method": "upstream"`, and an unresolved name comes back as `uncertain` rather than `available`, so a registry timeout cannot be read as a green light.

## Two calls driven

**One name, ten TLDs, ten verdicts and a price for each.** `check_name` on `corpusiq` returned `unitsCharged: 1` in **853 ms** with a summary of **7 available, 3 taken, 0 uncertain** domains and **2 available, 2 taken** handles. The taken three were `.com`, `.io` and `.app`; the available seven carried quotes: **.ai at $234 over three years** from Cloudflare ($78 first year, $78 renewal) against a cheapest first year of **$74.99** at Dynadot whose three-year total is **$244.97** because renewal is **$84.99**; **.dev at $30.54** (Cloudflare, $10.18 renewal); **.co at $68.94** (Spaceship, $12.98 first year against $27.98 renewal); **.net at $33.24**; **.org at $29.94**; **.sh at $119.94**; **.xyz at $24.92** (Dynadot). The handles read **github taken**, **x taken**, **npm available**, **pypi available**.

**A preset answers a category in one unit.** `check_domains` with `tldPreset: "tech"` on the same name returned **6 available and 0 taken** - `.cloud`, `.tech`, `.run`, `.build`, `.tools` and `.bot` - for `unitsCharged: 1`. The three-year comparison is the part that matters: a first-year discount with a two-hundred-percent renewal is visible in the same row as the flat renewal price.

## Why this matters for operators

- **The decision needs three numbers, and the tool returns all three.** Availability, three-year total and renewal. The cheapest first year is frequently not the cheapest three years, and both are printed side by side with a buy link.
- **Handles are checked in the same breath.** A brand whose `.com` is free but whose GitHub and X handles are long gone is not free at all, and that is one call rather than four.
- **Uncertainty is a first-class status.** `uncertainDomains` counts separately from available and taken, so a batch of candidates can be re-run rather than half-trusted.
- **The meter is explicit and cheap.** One unit per Core check, fifteen units a day keyless, and the response states the units charged, so an agent can budget naming research.

## Limits recorded

- **Fifteen units a day per IP without a key**, and `check_batch` caps an anonymous run at three names. The optional API key raises the allowance and is not required for a single naming decision.
- **Registrar quotes are referrals, not inventory.** The zero-affiliate claim is the vendor's own; the prices are the registrars' published figures at the moment of the call, and checkout happens at the registrar through a `buyUrl`.
- **`check_handles` and `check_batch` were not driven separately.** The handle set arrived inside `check_name` (`github`, `x`, `npm`, `pypi` in the response), and the batch path is documented here from the tool schema and the filing rather than measured.
- **Availability is not a trademark or company-name clearance.** A free `.dev` says nothing about whether the name can be used commercially; that is a separate search.
- **The product source is closed.** Documentation lives at `github.com/dotslug/docs`, and the server card and OpenAPI schema are named in the filing rather than audited here.

## FAQ

### Does Dotslug need an API key?

No for Core checks. `initialize`, `tools/list`, `check_name` and `check_domains` all answered anonymously on 2026-12-09, metered at one unit for a ten-TLD name check and one unit for a six-TLD preset.

### How many TLDs does one call check?

Ten by default, thirty through a preset (`core`, `brand`, `tech`, `creator`, `all`), or any ICANN TLD named explicitly. The driven `tech` preset returned six development-oriented TLDs in one unit.

### Does it show renewal prices, or only the first year?

Both, plus the three-year total. For `.ai`, the cheapest first year was **$74.99** at Dynadot but the cheapest three-year total was **$234** at Cloudflare with a flat **$78** renewal; the response ranks all three.

### Can it check social and developer handles too?

Yes, thirty platforms through `check_handles`, and a default handle set is included in every `check_name` call. `corpusiq` read taken on GitHub and X and available on npm and PyPI.

## See Also

- [DoDomain MCP - Domain and DNS Operations for Agents](/hermes/mcp/servers/external/dodomain-mcp/) - registration and DNS work once the name is chosen
- [Domain MCP: Dynadot Domain, DNS and Transfer Management](/hermes/mcp/servers/external/domain-mcp/) - Dynadot accounts, DNS records and transfers
- [Expired Domains MCP - Karma.Domains Domain Intelligence](/hermes/mcp/servers/external/expired-domains-mcp/) - dropping domains worth watching
