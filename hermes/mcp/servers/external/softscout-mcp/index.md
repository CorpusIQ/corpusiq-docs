---
title: "SoftScout MCP - Software Pricing for a Team Size"
description: "Keyless MCP over 2,000 business apps: find software by need, get seat prices for your team size, and compare up to four apps on vendor-sourced facts."
category: "Procurement"
stars: "n/a (free hosted directory, no account and no key)"
added: 2026-12-07
source: "chatmcp/mcpso issue #9119 (December 7, 2026 midday supplement); POST initialize, tools/list and three tools/call requests on https://softscout.app/mcp read 2026-12-07 at 18:05Z; vendor page https://softscout.app/for-ai; registry record app.softscout/softscout"
relevance: "★★★"
tags: [mcp, discovery, sweep, midday-supplement, software, procurement, pricing, saas, comparison, seat-pricing, keyless, remote-mcp]
last_updated: "2026-12-07"
---

# SoftScout MCP

**Software buying is where AI answers are most confidently wrong: a model remembers a 2023 price, misses the seat minimum and recommends a tool that does not fit the team.** SoftScout answers the same question with the vendor's own published plan ladder and does the seat arithmetic: what 1 to 4 apps cost for N people, on every plan, monthly and yearly.

```text
Server type:   Remote, Streamable HTTP, stateless
Endpoint:      https://softscout.app/mcp
Auth:          none, no account, read-only
Tools:         7
Coverage:      2,000+ business apps in 300+ categories (vendor's stated figure)
Ranking:       no paid placement; facts come from vendors' own sites
Registry:      app.softscout/softscout
Publisher:     SoftScout (founded 1999, relaunched for AI clients)
```

## The handshake, measured

`initialize` with no credential answered **200** as `softscout` version **1** on protocol **2025-06-18**. `tools/list` answered **200** with **7** tools:

| Tool | Argument shape | What it does |
|---|---|---|
| `find_software` | `need` required; `team_size`, `industry`, `budget` (`free`/`low`/`any`), `limit` | Apps for a described need, with starting price and best-for |
| `list_categories` | none | Every category that has apps, with its group and app count |
| `get_category` | `category` | Apps in one category, in SoftScout's order, with key features |
| `get_software` | `app` | One app's full listing: plans, features, integrations, vendor pages |
| `price_for_team` | `apps` array, `team_size` | Cost of 1 to 4 apps at N users, on each plan, monthly and yearly |
| `compare_software` | `apps` array of 2 to 4 | Side-by-side feature matrix, pricing and a shareable compare link |
| `search_help_docs` | `app`, `question` | Checks a detail in the app's own help centre, with links |

Two argument names are stricter than a guessing client expects: `find_software` wants `need` (not `query`) and `price_for_team` wants `apps` as an array (not `software` as a string). Both mistakes come back as a readable correction - `need is required: say what the software should do.` and `Give 1 to 4 apps.` - inside an HTTP **200** envelope with `isError: true`. That is the right failure mode for a tool whose callers are models.

## Three calls, with the numbers

**Find by need.** `find_software` with `need: "invoicing and expense tracking for a 12-person agency"`, `team_size: 12`, `budget: "low"`, `limit: 5` returned five invoicing apps, each with a starting price, a team-size band and the vendor page. FreshBooks came back at **$23/mo** billed monthly for service businesses, Invoice Ninja on a free plan from **$14/mo**, Wave on a free plan at **$19/mo** Pro, and Zoho Invoice free. Every result carried a `best_for` line that names the size of business it suits, which is the part a model usually omits.

**Price a team.** `price_for_team` on `["asana", "monday.com"]` for **15** users returned the full ladder for both:

| App | Cheapest fitting plan | Monthly | Yearly (per month) | Per user |
|---|---|---|---|---|
| Asana | Starter | $202.35/mo | $164.85/mo | $13.49 monthly, $10.99 yearly |
| Asana | Advanced | $457.35/mo | $374.85/mo | $30.49 monthly, $24.99 yearly |
| monday.com | Basic | $180/mo | $135/mo | $12 monthly, $9 yearly |
| monday.com | Standard | $210/mo | $180/mo | $14 monthly, $12 yearly |
| monday.com | Pro | $360/mo | $285/mo | $24 monthly, $19 yearly |

The ladder also states where a plan does **not** fit: Asana Personal and monday.com Free are marked "does not fit 15 users (2 max)". That single line is the check most AI software advice fails, because a free plan with a two-seat cap is not a free option for a fifteen-person team.

**Compare.** `compare_software` on the same pair returned a six-row feature matrix - board view, custom fields, Gantt, templates, dependencies, workload - all true on both, plus `compare_url` at `softscout.app/compare/asana-vs-monday-com`. Two apps priced 12% apart per seat are feature-identical on these six rows, so the decision turns on the ladder and the fit band rather than a feature checklist.

## Why this matters for operators

The catalog already carries two software-comparison surfaces: [Saaskly](/hermes/mcp/servers/external/saaskly-mcp/), which is UK/EU-focused on B2B IT and telecom, and [directree](/hermes/mcp/servers/external/directree-mcp/), a thin honest directory. SoftScout adds the part both lack: **seat arithmetic on the vendor's own plan ladder**, at any team size, with the plans that do not fit named explicitly.

That matters because software cost questions are team-size questions. "What does Asana cost?" has no answer; "$202.35 a month for fifteen people, or $164.85 billed yearly" does. An agent that can produce the second sentence and cite the ladder is doing procurement work rather than summarising marketing pages.

Two design choices are worth trusting: order and picks are **not for sale** on the vendor's own statement, and apps built by SoftScout's founder are **labelled as such** in the listing.

## Limits recorded

- Read-only directory. It does not connect to your account, does not see your negotiated rate and cannot buy anything.
- Prices are the vendor's published list at crawl time. Enterprise tiers return "contact sales", which is an answer about opacity rather than a price.
- Coverage is the vendor's stated **2,000+ apps in 300+ categories**; smaller or vertical catalogues may be absent, and absence is not evidence a product does not exist.
- Links returned by the tools carry `?ref=mcp`, and result URLs point back to SoftScout's own listing rather than the vendor's page - attribution, not a redirect to the vendor.
- The vendor logs what agents ask, with no personal details, on its own statement. Nothing was written during this pass and no account was created.

## FAQ

### Can an agent get a real price for a specific team size?

Yes, for published plans. `price_for_team` multiplies the vendor's own per-seat ladder by the team size and returns monthly and yearly figures per plan, e.g. Asana Starter at **$202.35/mo** or **$164.85/mo billed yearly** for **15** users. Plans with a seat cap below the team size are marked as not fitting rather than returned as the cheapest option.

### How is this different from asking a model what software costs?

A model returns a remembered number. This server returns the plan ladder it crawled, states the team-size band each app suits, and links the listing every fact came from. The difference shows up on the cheapest-plan trap: a free plan capped at two users is labelled as not fitting a fifteen-person team.

### Who pays for placement in the results?

Nobody, on the vendor's own statement: order, search and answers are never for sale, and apps built by SoftScout's founder are labelled in the listing. That claim is recorded here as the vendor's, not independently audited.
