---
title: "Quilco Marketplace MCP - US Local Business Finder"
description: "Keyless search over US local businesses that names the booking system behind each result, so an agent sends a pre-filled link or the phone number."
category: "Business Operations"
stars: "n/a (hosted, keyless)"
added: 2026-12-09
source: "mcp.so /feed card stamped 2026-12-09T17:04Z; registry app.quilco/marketplace; POST initialize, tools/list, resources/list and fourteen tools/call calls against https://quilco.app/mcp on 2026-12-09 between 17:55Z and 18:15Z"
relevance: "★★☆"
tags: [mcp, discovery, sweep, midday-supplement, local-services, booking, marketplace, business-directory, keyless, mcp-apps]
last_updated: "2026-12-09"
---

# Quilco Marketplace MCP

**A local business directory is only useful to an agent if it also answers the routing question: where does this business actually take bookings?** Quilco returns that in the same record. Every result carries the booking system the business runs on, from Housecall Pro to OpenTable, and the booking tool hands back a link pre-filled on that business's own page rather than pretending to own the calendar.

```text
Server type:   Hosted, remote
Endpoint:      https://quilco.app/mcp
Server:        quilco-marketplace 1.9.1, protocol 2025-06-18
Tools:         6
Auth:          none on discovery, search and business records
Coverage:      United States
Resources:     one MCP App UI, ui://quilco/results.html
Registry:      app.quilco/marketplace 1.8.1 isLatest, while the endpoint serves 1.9.1
```

## The handshake, measured

`initialize` with no credential answered **200** as **quilco-marketplace**, title **Quilco Marketplace**, version **1.9.1** on protocol **2025-06-18**, with capabilities for **resources** and **tools** and no `Mcp-Session-Id` header, so the endpoint is stateless. The instructions block states the scope and the flow: find and compare businesses across the US (*"restaurants, salons and barbers, health and dental, fitness, lawyers and pros, auto shops, home services"*) and book them, in the order *"ask what the person wants and where -> search_services -> get_business if needed -> get_availability -> confirm"*.

`tools/list` returned **6** tools. `resources/list` returned **one** resource, `ui://quilco/results.html` at `text/html;profile=mcp-app`, described as *"Cards for the businesses a search found"*, which is an MCP App surface that renders result cards inside the client rather than leaving the answer as raw JSON. `prompts/list` answered **-32601 Method not found**, so the tool and resource surfaces are the whole product.

## Tools and what they answer

| Tool | Purpose |
|---|---|
| `search_services` | Find businesses from a plain-language request and a place: `query` is required, `near` takes a city with state, a ZIP or `lat,lng`, `scope` is `near`, `state` or `us`, `max_distance_km` defaults to 40 and `limit` defaults to 8 with a maximum of 20 |
| `get_business` | One full profile by `business_id`: address, phone, website, hours, photos, social links, the booking system and any published services |
| `get_availability` | Open times for an instant-booking business, across `days` (1 to 14 by schema) from a `date`; for a business that books on its own page it returns the routing note instead |
| `book_appointment` | Books the business or returns a pre-filled link, only after the person has said yes |
| `get_booking` | Status of an instant booking by confirmation code plus the phone or email it was booked with |
| `cancel_booking` | Cancels an instant booking by the same pair |

## Calls driven

**A search without a place does not guess.** `search_services` with `query: "plumber"` and no location returned `results: []` and the note *"Ask the person what city they're in (or whether they want anywhere in their state or the whole US), then search again."* That is an honest empty with a next step, which is the behaviour a calling agent needs.

**A city search returns real businesses with distance and the booking rail.** `query: "plumber"`, `near: "Phoenix, AZ"` returned **8** results, from **4.9 km** to **25.3 km**: **Simba Plumbing LLC** (business id **494469**) at **4.9 km**, open **24/7**, on **Housecall Pro**; **Affordable Plumbing, Rooter and Water Heaters** at **5.5 km**; **Az's Best Pipe Doctor Plumbing** at **8.8 km**; **Benjamin Franklin The Punctual Plumber** at **24.4 km** on **ServiceTitan**; **Collins Comfort Masters** at **25.2 km** on ServiceTitan; and **Nexlvl Services** at **25.3 km** on **BookingKoala**. The `understood` block restated the parse: `looking_for: "Plumbers"`, `scope: "near"`, `state: "AZ"`.

**Party size is read out of plain language.** `query: "sushi dinner for 4"`, `near: "Seattle, WA"`, `limit: 3` returned `understood.party_size: 4`, the line `party_size_note: "Pass party_size 4 to book_appointment."`, and three restaurants: **Japonessa Sushi Cocina** at **0.8 km** on **OpenTable**, **Sugo Hand Roll Bar** at **1.3 km** on OpenTable, and **Ltd Edition Sushi** at **1.5 km** on **Tock**.

**State scope widens the map and drops the distance.** `query: "divorce lawyer"`, `state: "CA"`, `scope: "state"` returned **4** law firms from San Francisco to Los Angeles, each with `distance_km: null` because the search is not centred on a point: **The Law Offices of Jane Aceituno** on **Calendly**, **Duncan Family Law** on Calendly, **Sibus Law Group** on Calendly, and **Ganjoo Law Office** on **Square Appointments**.

**Sixteen booking systems were named across eight searches that returned businesses:** Housecall Pro, ServiceTitan, BookingKoala, Square Appointments, Vagaro, Calendly, OpenTable, Tock, GlossGenius, Mangomint, Fresha, Booksy, Acuity, Setmore, MoeGo and Wix Bookings. A Denver massage search returned GlossGenius, Mangomint and Vagaro rows; a Chicago nail search returned Vagaro, Fresha, Booksy, Square Appointments and Acuity rows; a Portland grooming search returned four MoeGo rows and one Wix Bookings row.

**When online booking is thin, the answer says so and falls back to the phone.** `query: "auto repair"`, `near: "Miami, FL"` returned one online-bookable shop (**Dream Bros Automotive** on **Setmore**) and five rows marked `booking: "call to book - takes bookings by phone, not online here"`, with the note *"Only 1 nearby takes online bookings here yet, so 5 that book by phone are included"*, which tells the agent to give the number rather than offer a booking it cannot make.

**A full profile is the business's own shop window.** `get_business` on **494469** returned the name, type, a five-photo list, ten `known_for` terms including `24/7` and `free estimate`, the address **221 E Indianola Ave, Phoenix, AZ, 85012**, `hours: "24/7"`, six social links (X, Yelp, YouTube, Facebook, LinkedIn, Instagram), `booking: "their_page"` and `booking_system: "Housecall Pro"`. Two fields were empty: `services: []` and `time_zone: null`, so the service catalogue is populated only for businesses that publish one.

**Availability defers instead of inventing slots.** `get_availability` on **494469** with `days: 3` returned no times and this note: *"This business shows its open times on its own booking page. Ask the person for a preferred date and time, then call book_appointment to get a link with their details filled in."* The same shape came back on **7246** at `days: 20`, so the 1 to 14 day bound is a schema hint that the server does not enforce on the routing path.

**A missing business is a clean refusal.** `get_business` on `business_id: 999999999` returned **HTTP 200 with `isError: true`** and the text *"Business not found or not bookable."*

## Why this matters for operators

- **The booking rail is the operational fact, not the star rating.** Whether a plumber takes jobs through Housecall Pro, ServiceTitan or the phone decides what an assistant can actually do next, and this server states it on the search row before any second call.
- **Routing beats owning the calendar.** Businesses keep their own system and Quilco returns a pre-filled link into it, which is why the coverage can be broad: 16 systems named across a handful of searches.
- **Address, distance, hours and social handles arrive together.** That is a usable record for outreach, local research or a field-service shortlist without a second lookup.
- **The MCP App surface is the differentiator users see.** Results render as cards inside a client that supports MCP Apps, so a non-technical viewer gets a browsable list rather than a JSON blob.

## Limits recorded

- **No native availability or instant bookings were observed.** Every business returned in this pass carried `booking: "their_page"` or `"call to book"`, so `get_availability` returned the routing note and the native-slot path described in the tool descriptions was not measured.
- **`book_appointment`, `get_booking` and `cancel_booking` were not driven.** The first would create or route a real booking at a real business and the other two need a confirmation code from one, so the booking lifecycle is described from the tool schemas and the server's own notes, not from a booking made in this pass.
- **Phone masking is per row, not a policy.** Two of the eight Phoenix plumbers returned full numbers (`+1-480-660-8900`, `+1-480-265-0383`) while their neighbours carried three asterisks (`+160****3537`), and the same split appeared on the California lawyer rows. Treat any number as possibly redacted.
- **The registry version lags the endpoint.** `app.quilco/marketplace` is at **1.8.1** while `initialize` reports **1.9.1**.
- **United States only.** The instructions and the `state` field are explicitly US, with no country parameter.

## FAQ

### Does Quilco Marketplace MCP need an API key?

No. `initialize`, `tools/list`, `resources/list`, `search_services`, `get_business` and `get_availability` all answered with no credential on 2026-12-09.

### Can an agent book an appointment through it?

It routes rather than owns the calendar. For the businesses measured here, `book_appointment` returns a link with the person's details pre-filled on the business's own booking page (Housecall Pro, OpenTable, Calendly and the others named above), and `get_booking` and `cancel_booking` apply to instant bookings by confirmation code.

### What markets does it cover?

The United States, filtered by `near` (a city with state, a ZIP, or `lat,lng`), by `state` for anything statewide, or by `us` for national results, with a 40 km default radius and a maximum of 20 results per search.

### How does a search handle ambiguity?

It restates its reading in an `understood` block (`looking_for`, `party_size`, `scope`, `state`) before the results, and if no place is given it returns an empty list with a note telling the assistant to ask for one.

## See Also

- [Kirah Local Services MCP: Local Business Discovery](/hermes/mcp/servers/external/kirah-local-services-mcp/) - the booking-native counterpart that owns availability and the appointment lifecycle
- [Google Maps Scraper MCP - Live Maps Data for AI Agents](/hermes/mcp/servers/external/google-maps-scraper-mcp/) - the scraping route to the same local business facts
- [GBPly MCP - Google Business Profile With Approval Gates](/hermes/mcp/servers/external/gbply-mcp/) - the operator side, where a business manages the profile Quilco reads
