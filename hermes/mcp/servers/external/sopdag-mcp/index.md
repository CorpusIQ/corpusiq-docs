---
title: "Sopdag MCP - Swedish Bin Collection Days and Sorting Guide"
description: "Four keyless tools that return Swedish household bin collection dates, sorting rules and recycling centre hours."
category: "Local Services"
stars: "listing via chatmcp/mcpso issue #9962 (December 16, 2026)"
added: 2026-12-16
source: "chatmcp/mcpso issue #9962 (Sopdag, December 16, 2026 night sweep); https://sopdag.se/mcp initialized and driven keylessly on 2026-12-16 with tools/list and seven tools/call requests"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, sweden, public-data, local-services, waste, keyless]
last_updated: "2026-12-16"
---

# Sopdag MCP

**Household waste rules in Sweden are local, and the dates move for public holidays. Sopdag answers the four everyday questions an assistant is asked - when are the bins collected at this address, where does a pizza box go, which recycling centre is open right now - from the municipalities' and operators' own published systems, with no key and no account.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://sopdag.se/mcp
Auth:          none (read-only; the listing states a fair-use limit of 60 requests
               per minute per IP)
Tools:         4 keyless (search_address, get_collection_schedule, sorting_guide,
               recycling_centres)
Protocol:      2025-06-18 at initialize
Server:        se.sopdag/sopdag 1.0.2 (title Sopdag)
Category:      Local Services
```

## The handshake, measured

`initialize` answered **200** keylessly, stateless, with no session id, as **se.sopdag/sopdag 1.0.2** on protocol **2025-06-18**. `tools/list` returned **4** tools with JSON schemas. The instructions state the data comes from the municipalities' and waste operators' own systems and pages, and that answers should link the user to the matching page on sopdag.se.

## Four tools, all keyless

| Tool | What it answers |
|---|---|
| `search_address` | The matching Swedish street addresses and the ids needed for that address's schedule |
| `get_collection_schedule` | Upcoming bin collection dates per bin, with holiday moves flagged |
| `sorting_guide` | Which bin, recycling centre, pharmacy or deposit return an item belongs to |
| `recycling_centres` | The recycling centres (ÅVC) in a municipality with opening hours and open-now status |

## What it returned, driven

**Address lookup.** `search_address` on `Storgatan 1, Växjö` returned municipality **0780 Växjö**, `supported: true`, and a hit for **Storgatan 10, Växjö** with source `ssam` and ref `Storgatan 10, Växjö (931)`.

**Collection schedule.** `get_collection_schedule` on that ref returned operator **SSAM Södra Smålands Avfall & Miljö**, `today` **2026-12-16** and `nextCollection` **2026-12-16** across three bins: two **Hushållsavfall** (residual waste) bins of **600 L** and **800 L** and one **Matavfall** (food waste) bin of **190 L**. The published dates were **2026-12-16**, **2026-12-22** (moved from **2026-12-23**), **2026-12-29** (moved from **2026-12-30**) and **2027-01-06**, the last flagged `estimated: true` for **Trettondedag jul**.

**Sorting guide.** `sorting_guide` on `pizzakartong` returned destination **Paper packaging**, with the rule that a little grease is fine, very greasy parts go in residual waste, and the note that the four guides read (Sysav, NSR, Sörab, Vafabmiljö) all sort it as paper packaging. `sorting_guide` on `batteries` returned destination **Batteries** with the warning never to put them in the rubbish bag and to tape lithium terminals.

**Recycling centres.** `recycling_centres` for **Stockholm** returned **11** centres under **Stockholm Vatten och Avfall**, stamped `now` **2026-12-16 11:05 Europe/Stockholm**. In the first six returned, five carried `openNow: true` (Bromma, Lövsta, Vantör and Östberga each `Öppet nu · stänger 20.00`, Skogås at 19.00) and one carried no status; the holiday table listed **2026-12-24** closed, **2026-12-26** 9-17, **2026-12-31** closed and **2027-01-01** closed; the Bromma record carried `checked: 2026-11-23`, no card or ID needed, free for private persons.

## Limits, measured

- **The address lookup returns a match, not an exact-address check.** `Storgatan 1, Växjö` returned **Storgatan 10, Växjö** alone; the schedule's own response is addressed to Storgatan 10.
- **Holiday dates are marked estimated.** The 2027-01-06 date carried `estimated: true`, and the response says estimated dates on public holidays may move.
- **Local rules still decide.** The sorting response carries the note that the rules are general Swedish rules and that the labels on the bins and the municipality's guide decide; local exceptions are quoted where the guides disagree.
- **No write path.** All four tools are read-only lookups.
- **Sweden only.** Municipalities are Swedish kommun names or four-digit kommunkoder.
- **Two record gaps seen.** One centre in Stockholm (Skärholmen mini-återvinningscentral) carried no `openNow` or status string; some holiday rows read `not published yet` for January 2027.

## Where this earns its place

No guide in the external catalog covered household waste collection or municipal sorting rules before this pass. Sopdag is the first local-services waste surface: a date set for an address with holiday moves, a sorting answer for any household item, and recycling-centre opening hours with an open-now flag. It sits at **★★★☆☆** on the Local Services shelf.

## Frequently asked

### Do I need an API key or an account?

No. `initialize`, `tools/list` and every `tools/call` in this pass answered **200** with no credential, no account and no OAuth. The listing states a fair-use limit of 60 requests per minute per IP.

### Which municipalities are supported?

The municipality must be a Swedish kommun, by name (Växjö, Stockholm) or four-digit kommunkod (0780, 0180). The response reports `supported: true` and links the municipality page.

### Are the collection dates reliable?

They are the operator's published dates for the address, with public-holiday moves applied; dates that fall on a holiday and are not yet confirmed are flagged `estimated: true`. The response names the operator behind each address.

### Does it handle sorting in English?

Yes. Each sorting match returns both English and Swedish destinations and answers; item queries work in Swedish and English.

### How do I connect it?

```json
{
  "mcpServers": {
    "sopdag": {
      "url": "https://sopdag.se/mcp"
    }
  }
}
```

No header, key or OAuth step is required.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 16, 2026 (Night)](/hermes/mcp/sweeps/sweep-december16-2026-night)
