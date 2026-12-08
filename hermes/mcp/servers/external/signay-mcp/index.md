---
title: "Signay MCP - US Company Formation Costs for Founders Abroad"
description: "Three keyless tools that price a U.S. LLC or C-Corp formed from abroad over 1-3 years, answer founder questions, and hand back a pre-filled start link."
category: "Business Operations"
stars: "0 (Aqua319d/signay-mcp, created 2026-12-08; no license declared)"
added: 2026-12-08
source: "The mcp.so /feed card (submitted 2026-12-08T17:38Z) and mcp.so /servers/signay detail page read 2026-12-08; keyless initialize, tools/list and six tools/call responses on https://api.signay.com/api/public/mcp (estimate_company_cost for Wyoming LLC and Delaware C-Corp, search_founder_guides on EIN-without-SSN and Form 5472, create_formation_link for an eligible UK founder and for a refused U.S. resident); GET status on the endpoint returning {name signay-mcp, status ok, protocol mcp-streamable-http}; the vendor pages https://signay.com/llms.txt, https://signay.com/skills.md and https://signay.com/pricing; and the public repository Aqua319d/signay-mcp"
relevance: "★★"
tags: [mcp, discovery, sweep, midday, business-formation, incorporation, cost-estimator, keyless, founder]
last_updated: "2026-12-08"
---

# Signay

**Founders abroad price a U.S. company through a dozen blog posts, then discover the second-year bill after they have already filed. This server answers both numbers in one call - the formation package and the state's own annual payment - and refuses to guess the part that is a decision rather than a fact.**

The catalog carries company-data surfaces that read a register after the company exists. Signay sits earlier: it is the cost and the first questions before formation, scoped to the one founder shape the vendor actually serves - a person who lives outside the U.S. and owns 100% of the company themselves.

```
Server type:   remote Streamable HTTP, stateless JSON, 3 tools, keyless
Endpoint:      https://api.signay.com/api/public/mcp
Auth:          none, read-only, stores nothing, no sign-in
Server:        signay-mcp 1.0.0 on protocol 2025-03-26
Operator:      Signay Corporate Services Inc., a Delaware corporation (File 10762006)
States:        Wyoming and Delaware only; LLC or C-Corp
Formation:     Wyoming $299, Delaware $499, state filing fee included, $0 Signay formation fee
Renewals:      optional, never charged automatically - RA $99, address $99, phone $89 a year
Checked:       prices read live from Signay settings on 2026-12-08
```

## What answered without a credential

A keyless `POST` `initialize` returned **200** naming the server `signay-mcp`, version **1.0.0**. Requesting protocol **2025-06-18**, the server negotiated **2025-03-26**, which is one of the two versions its own `skills.md` lists. A plain `GET` on the endpoint returned **200** with `{"name":"signay-mcp","status":"ok","protocol":"mcp-streamable-http","docs":"https://signay.com/skills.md"}`.

A keyless `tools/list` returned exactly **3 tools**, every one flagged `readOnlyHint: true`, `destructiveHint: false`:

- `estimate_company_cost` - multi-year cost with the state's official annual payment budgeted in every year.
- `search_founder_guides` - deterministic keyword search over Signay's own English and French founder guides, returning excerpts with canonical `signay.com` links.
- `create_formation_link` - eligibility check plus a pre-filled `signay.com/formation` link, so the founder finishes in their own browser.

The server's `instructions` state the boundary in its own words: Signay forms Wyoming and Delaware companies for founders outside the U.S. who own 100% alone, and the agent must never collect a passport number, SSN/ITIN, a residential address, email, phone or payment details in chat.

## The calls, driven

**`estimate_company_cost` for a Wyoming LLC over 3 years**, optional renewals included, returned year 1 **$359** (formation package **$299** plus the Wyoming annual report license tax minimum **$60**) and years 2 and 3 **$347** each ($99 registered agent + $99 address + $89 phone + $60 state). Totals: **$873** to Signay, **$180** to the state, **$1,053** overall.

| Scenario | Year 1 | Year 2 | Every later year | Signay | State | Overall, N years |
|---|---|---|---|---|---|---|
| Wyoming LLC, 3 years (renewals on) | $359 | $347 | $347 | $873 | $180 | $1,053 |
| Delaware C-Corp, 2 years (renewals off) | $724 | $225 | - | $499 | $450 | $949 |

**`estimate_company_cost` for a Delaware C-Corp over 2 years**, renewals off, returned year 1 **$724** (formation **$499** + Delaware franchise tax minimum **$175** on the Authorized Shares method + annual report fee **$50**) and year 2 **$225** ($175 + $50). Totals: **$499** Signay, **$450** state, **$949** overall. The answer explains that the $175 franchise minimum covers 5,000 authorized shares or fewer, that more shares raise it, and that the Assumed Par Value Capital method starts at $400.

Both answers carry the same timelines: Wyoming formation **2 business days**, Delaware **2-4 business days**; an EIN Assignment Notice in about **10 business days** for an owner without an SSN (about **2** with one); the paper EIN letter by mail in **3-6 weeks**, scanned to Mailroom on arrival.

**`search_founder_guides` for "Do I need an SSN or ITIN to get an EIN?"** returned three excerpts. The first is the operative one: on Form SS-4 line 7b the IRS accepts "foreign" or "N/A" only when the responsible party has neither an SSN nor an ITIN and cannot obtain either, and the field must not be left blank. The other two cover opening Mercury/Stripe from the UK and the real cost of "free" LLC formation, each with its canonical link.

**`search_founder_guides` for "Form 5472 deadline"** returned three more, led by the point most foreign founders miss: no U.S. revenue does not mean no Form 5472, because an owner's capital contribution to a foreign-owned disregarded LLC is itself a reportable transaction under Part V of the IRS instructions.

**`create_formation_link` for an eligible founder** (non-U.S. resident, single 100% owner, UK, Wyoming LLC) returned `eligible: true` and a pre-filled link `https://signay.com/formation?state=wyoming&utm_source=mcp&utm_medium=agent&utm_campaign=other&utm_content=uk_wyoming_llc`, with a four-step handoff (open link, verify email with a one-time code, enter details and pay, e-sign) and an `autoRenewal: false` flag.

## What it refuses, and what it does not cover

**`create_formation_link` for a U.S. resident** returned `eligible: false` with one reason - *Signay's current formation packages are for founders who live outside the United States* - and a `learnMore` pointer to `/service-scope`, rather than a link. The scope is enforced, not merely described.

Four limits are recorded rather than smoothed:

- **Only Wyoming and Delaware.** Every other state is outside both `estimate_company_cost` and the formation product, so the estimator is not a fifty-state filing calculator.
- **One founder shape.** Non-U.S. resident, single individual owning 100%. Multi-member LLCs, U.S. residents and co-founder splits are refused by design.
- **Annual U.S. tax filings are not included.** The answer says so in `notIncluded`: they are quoted separately and handled by partner CPAs. This is a formation-cost tool, not a tax service.
- **The included U.S. phone is a VoIP SMS number**, and the guardrails state that Upwork does not support VoIP numbers; banks and Stripe make their own KYC decisions and require a real ID and a real address. Signay presents facts only, not tax or legal advice, and does not choose LLC versus C-Corp for the founder.

### Does this replace an accountant or a lawyer?

No, and it does not claim to. It is the pre-formation cost and the first factual questions, with the entity choice left to the founder and the recurring tax work pushed to partner CPAs outside the package.

### Which company types and states does it cover?

Wyoming and Delaware, each as an LLC or a C-Corp. The estimator returns the state's own annual payment in every year, and the formation link carries the state choice into checkout.
