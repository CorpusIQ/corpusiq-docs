---
title: "Fame MCP - Public Figure Attention Boards"
description: "Rank public figures across 209 countries and 41 fields by daily readers, with the dated and sourced moments that explain why attention moved."
category: "Media"
stars: "n/a (hosted, keyless boards, gated history)"
added: 2026-12-09
source: "chatmcp/mcpso issue #9332 filed 2026-12-09T13:32:56Z; POST initialize, tools/list and nine tools/call calls against https://fame.am/api/mcp on 2026-12-09 between 17:04Z and 17:06Z; enumerations read from list_kinds_and_scopes"
relevance: "★★☆"
tags: [mcp, discovery, sweep, midday, media, attention, public-figures, rankings, trends, keyless, news]
last_updated: "2026-12-09"
---

# Fame MCP

**Search volume is a lagging signal: by the time a name trends, the audience has already arrived.** This server counts how many people actually read about a public figure in every language at once, ranks that attention against 209 countries and 41 fields, and dates the moments that moved it, with the report it came from.

```text
Server type:   Hosted, remote
Endpoint:      https://fame.am/api/mcp
Server:        fame 2.1.1 (title fame.am), protocol 2025-06-18
Tools:         16
Cost:          none for the boards; history and comparisons are plan-gated
Enumerations:  20 moment kinds, 209 countries, 41 categories, 270 tags
```

## The handshake, measured

`initialize` with no credential answered **200** as **fame** version **2.1.1** on protocol **2025-06-18**, with an instructions block that states the model in one sentence: *"ranks public figures by how many people read about them, every language added up, and records the dated, sourced moments that explain why attention rises."* `tools/list` returned **16** tools, and `list_kinds_and_scopes` returned the closed vocabularies every other tool filters by: **20** moment kinds (`sport_competition`, `sport_career`, `mention_proxy`, `release`, `politics_office`, `media_appearance`, `death_self` and more, each with a plain definition and a sensitive flag), **209** country codes, **41** field slugs, **270** tags, and four scope shapes: `world`, `country:<ISO 3166 alpha-2>`, `category:<field slug>` and `tag:<slug>`.

| Tool | What it does |
|---|---|
| `search_person` | A name, alias or foreign-language name to fame.am ids, with readers per day |
| `get_person` | One person today: field, country, life dates, world, country and field rank, last-day readers |
| `why_in_the_news` | Whether attention is above or below the usual week, any live surge, and the dated moments behind it |
| `get_rankings` | The top of a board: world, country, field or tag |
| `who_is_rising` | Fastest risers and fallers over `now` or `7d`, with the explaining moment where one exists |
| `get_moments` | The newest dated moments: who was suddenly read about, when, and what happened |
| `get_attention_history`, `compare_people` | A reader series and a 2 to 4 person comparison (plan-gated on the free tier) |
| `get_timeline`, `get_works`, `get_related_people`, `on_this_day`, `recent_deaths`, `get_election`, `get_moment`, `list_kinds_and_scopes` | Life dates, works, relatives and peers, anniversaries, deaths, tracked elections, one moment in full, the vocabularies |

## Calls driven

**The world board is readable without a key.** `get_rankings` at `scope world`, `limit 5` returned **Donald Trump rank 1 with 62,921 readers a day** at `change_vs_usual 0.72`, **Cristiano Ronaldo rank 2 with 47,052** at **0.92**, **Lionel Messi rank 3 with 50,532** at **0.87** and Barack Obama at rank 4. Country scope narrows the same board: `country:US` returned Trump first and Obama second.

**A person record carries the rank in three dimensions and a real series.** `get_person` on `cristiano-ronaldo` returned world rank **2**, country rank **1** and category rank **1** (footballers, Portugal), last-day readers **45,518 on 2026-12-08**, a seven-day change of **+5.8 percent** against a thirty-day change of **-26.5 percent**, `languages_read 185`, and linked Wikidata **Q11571**.

**Attention is stated against the person's own baseline, not against a threshold.** `why_in_the_news` on the same person returned `state: "usual"`, `vs_usual 0.92`, `readers_per_day 42,250` against `usual_per_day 45,829`, `surge: null` and `unexplained_rise: false` with an empty `why` list. That is a "nothing happened" answer that a search-volume tool cannot give, because it knows what normal looks like for that person.

**Risers come with the moment that caused them.** `who_is_rising` at `window 7d`, `limit 5` returned **Roman Kopylov** (RU, MMA) at **103.53x his usual attention** with **21,482 readers a day** and `unexplained: true`, **Shakira Caine** at **94.8x** with a linked moment, `kind death_self`, dated **2026-12-01**, headline *"Her husband Michael Caine died on 1 December"*, and **Sara Curtis** at **87.6x**. The unexplained flag is as useful as the explained one: a 100x rise with no source is a signal to look, not a fact to publish.

**Search resolves names to ids, including the ones that are not the person you meant.** `search_person` on `Elon Musk` returned **elon-musk** (Q317521, founders, US, born 1971, **34,847 readers a day**) first, then **Errol Musk** (**3,770**) and **Maye Musk** (**2,577**), so the ambiguity is priced rather than hidden.

**Moments are dated and sourced.** `get_moments` at `limit 4` returned a `politics_office` moment dated **2026-12-07**, *"Jonathan Kreiss-Tomkins becomes Governor of Alaska"*, with the reason *"went from about 1,400 readers a day to 9,864"* (**7.24x**), plus Wikidata and Wikipedia source links; the next row was a `death_self` moment for Cornelia Froboess at 83.

**History and comparison are gated on the free tier, and they say so.** `get_attention_history` and `compare_people` both returned **HTTP 200 with `isError: true`** and the text *"Reader series on your plan reach back to 2026-12-03. Paid plans open soon: join early access at fame.am/developers."* Every successful response also carries `meta.trimmed` of **10 rows** at a **48-hour delay** with an upgrade URL, so the free surface is a truncated, delayed slice rather than the whole series.

## Why this matters for operators

Attention is a supply chain, and most teams only see it after it has shipped.

- **It measures reading, not searching.** Readers per day across every language is a different quantity from a keyword index, and it is the quantity a publisher or a brand actually competes for.
- **The baseline is personal.** `vs_usual` compares a person to their own normal week, so a quiet celebrity at 0.92 and a rising athlete at 103.53 are both legible.
- **Every rise can be traced to a dated source.** A moment carries its kind, its date, the people it moved with a multiple each, and links to the original reports.
- **The boards are free to read.** Rankings, risers, moments and person records answer with no key, which makes this usable for research before any budget exists.

## Limits recorded

- **Board order is not strictly the readers the board prints.** On the world board, rank 3 (Messi, **50,532** readers a day) reports more readers than rank 2 (Ronaldo, **47,052**). Treat a board position as the publisher's ordering and read the `readers_per_day` field when the number matters.
- **Every board reports `total: 250`.** The world board and `country:US` both returned 250, which reads as a page cap rather than a population count.
- **History and comparison are gated.** Both answer `isError: true` on the free tier with a plan notice, so no series and no comparison were measured in this pass.
- **Free-tier data is trimmed and delayed.** `meta.trimmed` states **10 rows** and **48 hours** with an upgrade link; the boards' `readers_per_day` values are live, and `get_person` last-day figures carry a date.
- **Some rises are unexplained by design.** `who_is_rising` marks a 103x mover `unexplained: true` with `why: null`, which is honest and still needs a human to source it.

## FAQ

### Does Fame MCP need an API key?

No for the boards. `initialize`, `tools/list`, `list_kinds_and_scopes`, `get_rankings`, `who_is_rising`, `get_moments`, `search_person`, `get_person` and `why_in_the_news` all answered with no credential on 2026-12-09. The reader series and the people comparison are plan-gated and return an upgrade notice instead of data.

### Who is the most-read public figure in the world right now?

On 2026-12-09 the world board returned **Donald Trump first at 62,921 readers a day**, Cristiano Ronaldo second at **47,052** and Lionel Messi third at **50,532**, each with a `change_vs_usual` ratio against their own baseline.

### How does it know why someone's attention rose?

Each rise is tied to a dated moment with a kind from a closed list of **20** (a match result, a release, an office taken, a death, a media appearance and so on), the people it moved with a per-person multiple, and source links. A rise with no moment is flagged `unexplained: true` rather than given a story.

### What can I query by?

Four scopes: `world`, `country:<ISO code>` across **209** countries, `category:<field>` across **41** fields, and `tag:<slug>` across **270** tags, with 15 output languages.

## See Also

- [Hiring Signals MCP - 208,350 Open Jobs Measured](/hermes/mcp/servers/external/hiring-signals-mcp/) - the same demand-side measurement applied to companies hiring
- [AppSpy MCP - App Store Rating Deltas](/hermes/mcp/servers/external/appspy-mcp/) - public opinion measured where products, not people, carry it
- [Peerspot MCP - 228 Products Ranked by Buyers](/hermes/mcp/servers/external/peerspot-mcp/) - attention and satisfaction in the software market
