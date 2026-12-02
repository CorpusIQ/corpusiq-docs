---
title: "Tally MCP - Dated, Cited Numbers for Any Company"
description: "A keyless record of 71,075 numbers, each with its date and source page: valuations, revenue, plan prices and downloads."
category: "Data & Analytics"
stars: "n/a (hosted; free, CC BY 4.0 with a link back)"
added: 2026-12-01
source: "The chatmcp/mcpso queue, filing #8618 posted 2026-12-02 at 02:30Z; keyless initialize and tools/list on https://tallycatalog.com/mcp; all six tools driven including get_number, get_history, get_value_on, get_company and what_moved_this_week; the vendor's agents page; and the official MCP registry record io.github.verkyyi/tally"
relevance: "★★★"
tags: [mcp, discovery, sweep, evening, data, financials, valuations, citations, benchmarks, keyless, cc-by]
last_updated: "2026-12-01"
---

# Tally MCP

**An assistant with no source cannot defend a number, and an operator who cannot defend a number will not use it.** Tally keeps a running record of outside numbers, each one stored with the day its value held and the page it was read from. Ask for a valuation, a revenue figure, a plan price or a project's stars and you get the value, the date, and the address to cite.

That is a narrower product than a financial data terminal and a more honest one. The record covers company valuations, funding and revenue, plan and API prices, headcount, GitHub stars and downloads, SEC-filed financials for about 1,500 listed companies, and World Bank and FRED series. What makes it usable in a business answer is the shape of the payload: a scalar, an as-of date, a source URL, and a history you can page through.

```
Server type:   remote Streamable HTTP, read-only
Endpoint:      https://tallycatalog.com/mcp
Auth:          none
Server:        tally 1.0.0
Tools:         6, all read
Record:        71,075 numbers and 2,006,778 dated values, per the record's own this-week table
License:       CC BY 4.0 on the compilation, attribution to the number's page
Registry:      io.github.verkyyi/tally; also listed on Glama
Also exposed:  JSON and CSV for every number, plus /search.json and /llms.txt
```

## What answered without a credential

A keyless `initialize` on **https://tallycatalog.com/mcp** returned **200** naming the server `tally` version **1.0.0**, with a `tools` capability and an instruction that states the licence in the handshake:

> Tally is a public record of numbers about companies and open-source projects (valuations, funding, revenue, plan and API prices, headcount, GitHub stars, downloads). Every number has its dated history and the page each value was read from. Search first, then fetch a number or its history by id. Data is CC BY 4.0: when you use a value, cite the number's page address.

A keyless `tools/list` returned all **six** tools with schemas. There is no write surface and no billing surface: nothing here can change a record or spend money.

## The six tools

| Tool | Arguments | What it returns |
|---|---|---|
| `search_numbers` | `query` | Matching numbers with their current value as a string, their id and their page |
| `get_number` | `id` or `page` | One number: value, unit, as-of date, source URL, last change, licence, and the JSON and CSV addresses for it |
| `get_history` | `id` or `page`, optional `since` and `limit` | Every dated value, oldest first, each with its own source page |
| `get_value_on` | `id` or `page`, `date` | The value that held on a date, the day it was recorded, how many days before, and the next change |
| `get_company` | `name` | Every number Tally keeps about that company, project, sector or investor |
| `what_moved_this_week` | none | The numbers whose value changed in the last seven days, with the direction and size of each move |

## What the tools returned

**A valuation history, with five dated sources.** `search_numbers` with `{"query":"anthropic valuation"}` returned four numbers. The one titled *Anthropic, latest valuation*, id **1618**, reads **$965B**, as of **2026-05-28**, sourced to `anthropic.com/news/series-h`, with **5** history points. The history is the interesting part:

| Date | Value | Source |
|---|---|---|
| 2023-12-31 | $4.1B | CNBC, December 2023 funding talks |
| 2025-03-03 | $61.5B | Anthropic, Series E |
| 2025-09-02 | $183B | Anthropic, Series F |
| 2026-02-12 | $380B | Anthropic, Series G |
| 2026-05-28 | $965B | Anthropic, Series H |

Fifteen times in two and a half years, and **153.9 percent** of that growth landed in the last two steps: February to May 2026 alone is **2.54 times** the prior value.

**A value on a past date, and what held.** `get_value_on` with `{"id":1618,"date":"2025-06-01"}` answered **$61.5B**, `recorded_on: 2025-03-03`, `days_before: 90`, with the sentence *The value set on 2025-03-03 still held*, and the next change named as **$183B on 2025-09-02**. That is the difference between a number and a time series in one call: the answer knows the value was three months old at the date asked for.

**A company card.** `get_company` with `{"name":"Stripe"}` returned five numbers: latest valuation **$159B** as of **2026-11-18**, latest round size **$6.5B** on the same day, open roles **770** as of **2026-11-30**, total payment volume **$1.9T** for **2025-12-31**, and total funding raised as `value: null` with no `shown_as` string. That null is the documented shape rather than a bug: the vendor says a value that is not on the page reads "no value yet" instead of a zero.

**A price, for benchmarking.** `search_numbers` with `{"query":"vercel pro plan price"}` answered one number, id **43**, *Vercel, Pro plan price*, **$20 /mo**, with its page. Plan and API prices are the part of the record an operator can use against their own pricing page in the same day.

**What moved in seven days.** `what_moved_this_week` covered **2026-11-25 to 2026-12-02** and returned moves across the whole record, including Claude API lowest-tier rate limit at **4,000 requests a minute** (up 300 percent), Dub's Pro plan to **$30/mo** (up 11 percent), Papermark's Data Rooms plan to **EUR 149/mo** (up 51 percent), Glean's total funding at **$610M** (down 21 percent), Physical Intelligence at **$2.1B** (up 91 percent) and LlamaIndex at **$27.5M** (down 6.8 percent).

## Reproduction, and one number that needs recording rather than reconciling

- The valuation steps recompute exactly from the history: `$965B / $380B` is **2.539**, so February to May 2026 was a **153.9 percent** rise, and `$183B / $61.5B` is **2.976**, a **197.6 percent** rise in one step.
- The record's density is `2,006,778 / 71,075`, or **28.2** dated values per number, which is what makes `get_value_on` answerable for an arbitrary past day.
- The same this-week table states Tally's own record grew **4,287 percent** in numbers and **3,422 percent** in dated values during the week. Back-solving those percentages puts the prior week at roughly **1,620** numbers and **57,000** values, against **71,075** and **2,006,778** now. A record does not grow forty-fold in a week by adding listings, so the base was almost certainly smaller or measured differently. The guide records the figures and the arithmetic and does not smooth them.

## Limits, stated by the vendor and measured here

- **Read-only, keyless, no quota published.** Six tools, no write tool, no account, and the agents page states no rate limit. Nothing in the handshake asks for a credential.
- **Attribution is the licence condition.** CC BY 4.0 covers Tally's compilation; the vendor claims no rights in the facts and leaves quoted source text with its source. `get_number` returns an `attribution` string and a `license_scope` sentence in every response, so a client can cite without guessing.
- **A missing value is null, not zero.** Stripe's total funding came back as `value: null`, which is the documented "no value yet" shape. A client that coerces null to 0 will publish a wrong number.
- **Dates are the point.** `as_of` is when the value was set, `last_read` is when Tally last checked the page, and they differ: the Anthropic valuation is `as_of 2026-05-28` and `last_read 2026-11-24`. Quote the first, not the second.
- **A missing required argument is reported as a missing number.** `get_number` called with an empty argument object answered `isError: true` and *No such number. Use search_numbers to find its id.* rather than a schema error naming the required field. `get_company` on an unknown name answers *Nothing is tracked under that name.* Both are usable messages, neither names the argument that was absent.

## Setup

Claude Code and other command-line clients:

```bash
claude mcp add --transport http tally https://tallycatalog.com/mcp
```

Claude Desktop, Cursor, VS Code and ChatGPT connectors take the same address as a Streamable HTTP server with no header.

Without MCP, the same record answers over plain HTTP, which is useful for a script or a spreadsheet: `https://tallycatalog.com/search.json?q=anthropic+valuation`, `https://tallycatalog.com/n/1618.json` for one number, `/n/1618/history.csv` for its history, and `/c/anthropic.json` for a company.

## Frequently asked questions

### Does Tally MCP need an API key or an account?

No. All six tools answer without a credential, there is no sign-up, and the licence is the only condition: cite the number's page when you use a value.

### How current are the numbers?

Each number carries its own `as_of` date and its own source page, and the record tracks when it last read the page. Valuations update on the funding announcement, plans and prices on the vendor's own page, and GitHub stars and downloads on the collection day. `what_moved_this_week` is the cheap way to see what changed without asking number by number.

### Can I get a number as it stood on a specific date?

Yes. `get_value_on` takes an id or a page and a `YYYY-MM-DD` date and returns the value that held, the day it was recorded, how many days before the requested date it was set, and the next change. Asking for the Anthropic valuation on **2025-06-01** returns **$61.5B** recorded **2025-03-03**, 90 days earlier.

### Is the data free to use commercially?

The compilation is CC BY 4.0. The vendor states that this covers its own work, that it claims no rights in the facts, and that quoted text stays with its source. In practice: use the number, cite the page.

### How is this different from a market data API?

A market data API streams prices for listed instruments. Tally stores slower, broader facts, each with a date and a citation, across private companies, open-source projects, plan and API prices and macro series, and it is asked by question rather than by ticker.

## See also

- [Akta Pro MCP](/hermes/mcp/servers/external/akta-pro-mcp/) - private company intelligence for due diligence: profiles and news rather than single dated values.
- [MobileMRR MCP](/hermes/mcp/servers/external/mobilemrr-mcp/) - app revenue multiples and valuation estimates from store data, a different route to the same valuation question.
- [Open5500 MCP](/hermes/mcp/servers/external/open5500-mcp/) - the same discipline of answering from a public filing with its date attached, applied to U.S. employee benefits.
- [Muvia BI MCP](/hermes/mcp/servers/external/muvia-bi-mcp/) - a governed data layer for agents, which is where a cited number usually ends up living.
