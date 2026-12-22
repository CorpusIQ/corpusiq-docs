---
title: "DeedArc MCP - UK Bridging Loan Quotes and Deal Chat"
description: "Keyless guest quote and contact tools plus OAuth deal tools for UK bridging finance: indicative quotes, saved cases, Deal Chat citations and deal files."
category: "Finance"
stars: "n/a (hosted vendor server; registry 1.0.0 published December 21, 2026)"
added: 2026-12-21
source: "mcpservers.org sitemap addition and Official MCP Registry io.github.akii-technologies/deedarc-mcp-server 1.0.0 read 2026-12-21; POST initialize, tools/list and eight tools/call requests on https://mcp.deedarc.com/mcp/guest and https://mcp.deedarc.com/mcp read 2026-12-22T04:11Z; https://deedarc.com/mcp read the same day"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, finance, uk, bridging-loans, property, oauth, quotes, deal-chat]
last_updated: "2026-12-21"
---

# DeedArc MCP

**A UK bridging finance broker's MCP server with two doors: a keyless guest connection that runs an indicative loan quote as a review-and-confirm conversation, and an OAuth account connection that puts saved cases, deal files and a cited Deal Chat in front of the assistant.**

```
Server type:   Remote, Streamable HTTP
Guest URL:     https://mcp.deedarc.com/mcp/guest (keyless, 2 tools)
Account URL:   https://mcp.deedarc.com/mcp (OAuth, 9 tools per vendor docs)
Tools:         2 public; 7 account tools require a connected DeedArc account
Contract:      DeedArc MCP contract 1.0.0, reviewed 2026-12-20
Protocols:     2026-07-28, 2025-11-25 or 2025-06-18 (vendor documentation)
Registry:      io.github.akii-technologies/deedarc-mcp-server 1.0.0 (Official MCP Registry)
Category:      Finance / UK property finance
Docs:          https://deedarc.com/mcp
```

## The handshake, measured

A keyless `initialize` at `https://mcp.deedarc.com/mcp/guest` answered **HTTP 200** in `text/event-stream` on protocol **2025-06-18** as `deedarc` **1.0.0**, with the `tools` capability. The standard URL `https://mcp.deedarc.com/mcp` answered the same way without a token, and its `tools/list` returned only the two public tools; calling `list_deals` there keylessly returned `isError: true` with a `404 not_found` payload. The server carries its own instructions for continuation: use the tools for supported requests, give one clickable link for steps the tools cannot do, and ask which role the person is in when the destination changes.

The public well-known OAuth paths on the resource host (`/.well-known/oauth-protected-resource`, its `/mcp` suffix and `/.well-known/oauth-authorization-server`) each answered **HTTP 404** with a JSON not-found body. The vendor page links a separate MCP authorisation specification and lists supported protocols; no protected-resource metadata was discoverable at those paths at this pass.

`tools/list` on the guest connection returned **2** tools: `get_indicative_quote` and `get_deedarc_contact`.

## The nine tools, as documented

The vendor's `/mcp` page names **nine** tools: two public, seven account tools that require a connected DeedArc account and the user's permission.

| Tool | Access | What it does |
|---|---|---|
| `get_indicative_quote` | Public | Runs the bridging quote as review, then price. The agent collects facts in conversation; the server returns the next missing question. |
| `get_deedarc_contact` | Public | Verified phone number, contact form URL and privacy details. Sends no message. |
| `list_deals` | Account | Finds a case by reference and checks its stage, who needs to act and what comes next. |
| `list_deal_files` | Account | Lists file names, editions and availability for one deal before a question is asked. |
| `ask_deal` | Account | Deal Chat: asks a private question about the case or selected files; answers carry supporting calculations, citations and gaps. |
| `get_deal_chat` | Account | Reads the authorised part of Deal Chat history. |
| `open_deal_source` | Account | Opens the passage cited in an answer, with file edition and page or section. |
| `prepare_support_message` | Account | Drafts a message for review; only the user can send it from the review page. |
| `get_support_receipt` | Account | Checks the receipt for a prepared message; only `received` confirms DeedArc has it. |

The page states the permission model: borrowers pick their own cases; lender reviewers see only the information shared with their selected desk; and the assistant never sees more than the user authorised.

## The quote flow, driven

All money is in **GBP pence**, in whole-pound increments. The quote is deliberately a two-step flow: ask for a **review**, show the reviewed answers, then send **price** with the same facts and the matching `review_id`.

- **`get_deedarc_contact`** with `{}` returned `verified_on` **2026-12-19**, `expires_on` **2027-03-19**, `phone_display` **+44 7575 539853**, `contact_url` `https://deedarc.com/contact/#property-enquiry`, `reply_channel` `email`, `privacy_url` `https://deedarc.com/privacy/#enquiries`, `privacy_email` `privacy@deedarc.com` ("Privacy requests only"), the registered office DeedArc Ltd, 82a James Carter Road, Mildenhall IP28 7DE, United Kingdom, and safety guidance to leave out passwords and documents. It sent no message.
- **`get_indicative_quote`** with `{}` returned `status: "needs_input"`, `next_question: "Who will borrow the money?"` and fourteen `missing_fields` (borrower, purpose, region, property, value, cash, payoff, months, exit, charge, property check mortgage, company formation, deadline and deadline basis).
- **A malformed review request** that put `companyFormation` inside `deal` returned `isError: true` with `code: "invalid_input"` and a precise correction: put `value_pence`, `cash_pence`, `payoff_pence`, `months` and `propertyCheck` inside `deal`; keep `agreed_price_pence`, `companyFormation`, `deadline` and `deadlineBasis` at the top level; use integer pence; only supply `propertyCheck.priority` when `mortgage` is `other`.
- **A full review request** for a UK company buying a GBP 700,000 commercial property in England with GBP 350,000 cash over 6 months, first charge, no existing mortgage, no director occupation, company registered, target funding date 2027-01-15: an intermediate call returned `needs_input` asking whether a director or family member will live in the property and for a funding date; with both supplied it returned `status: "ready_for_review"`, the full `display_text` review ("Property value GBP 700,000 ... Cash needed GBP 350,000 ... Existing mortgage There is no mortgage ... Company registered"), and a `review_id` with `expires_at` **15 minutes** later.
- **The price step** with that `review_id` and the same facts returned `status: "no_price"` and `display_text: "Indicative pricing is paused. Try again later."` on two attempts eight seconds apart (04:11Z on 2026-12-22). The review half worked; the price half was paused by the vendor at the moment of the probe. That is recorded here as measured, not as a product claim.

The quote's own instructions set the guardrails an assistant should follow: show no estimated rates, costs or loan-to-value ratios before pricing, never divide cash by value, keep the review ID private, and report only the ratios returned with `status: "priced"`.

## Where the paid product goes

DeedArc is a UK bridging loan broker: the site compares bridging loans and lenders, and its own quote instructions state "DeedArc is the broker. The bridging lender takes the charge." The MCP page does not publish a separate MCP price; the public guest tools need no account, while saved cases, Deal Chat, deal files and citations need a DeedArc account. The site also runs Deal Chat for saved cases on the web, a REST API and webhooks for borrowers and lenders.

## Where this earns its place

The catalog's UK property finance surface is calculators: [Fox Davidson MCP](/hermes/mcp/servers/external/fox-davidson-uk-mortgage-calculators-mcp/) runs fifteen keyless UK property finance calculators, including bridging costs and buy-to-let stress tests, and [AllClear Lending MCP](/hermes/mcp/servers/external/allclear-lending-mcp/) names US business lenders. DeedArc is the **first server in the tree that runs a UK bridging loan quote as a conversational flow and puts a broker's saved deal workspace behind the same connector**: a review-and-confirm quote, then authorised cases, deal files, Deal Chat answers with citations, and support-message drafting gated behind a human send.

## Verification

- `initialize` at `https://mcp.deedarc.com/mcp/guest` answered HTTP 200 (text/event-stream) on protocol 2025-06-18 as `deedarc` 1.0.0; the standard `https://mcp.deedarc.com/mcp` answered the same without a token, listing only the two public tools.
- `tools/list` on the guest connection returned 2 tools; a keyless `list_deals` on the standard URL returned `isError: true` with `404 not_found`.
- `get_deedarc_contact` driven and returned the verified phone, contact URL, privacy contact and registered office with `verified_on` 2026-12-19 and `expires_on` 2027-03-19; no message sent.
- `get_indicative_quote` driven through needs_input, a validation error, a full review (`status: "ready_for_review"`, `review_id`, 15-minute expiry) and two price attempts (`status: "no_price"`, "Indicative pricing is paused. Try again later.").
- Well-known OAuth documents on `mcp.deedarc.com` answered 404; the vendor page links its own MCP authorisation specification instead.
- Official MCP Registry `io.github.akii-technologies/deedarc-mcp-server` 1.0.0, published 2026-12-21T10:58:53Z, isLatest.
- No account was created, no message was sent and no OAuth token was held.

## Frequently asked

### Can I get an indicative quote without a DeedArc account?

Yes. Connect to `https://mcp.deedarc.com/mcp/guest` with no authentication and call `get_indicative_quote`. It returns the next missing question until the facts are complete, then a review to confirm; the price step needs the review ID. At this pass the price step answered that indicative pricing was paused.

### What does the price step return when it works?

The vendor page says a priced result carries `loan_to_value_percent` and `loan_to_price_percent` computed on the gross loan, and that an assistant should report only the ratios returned with `status: "priced"`. No priced result was observed in this pass because the vendor paused indicative pricing.

### What can an assistant do with a saved case?

With a connected DeedArc account and the user's permission: list the cases the user authorised, list the files on a deal, ask Deal Chat a question with cited answers, read Deal Chat history, open the cited source passage, and draft a support message for the user to send. Lender reviewers only see what is shared with their desk.

### Does the phone lookup send anything?

No. `get_deedarc_contact` returns the verified phone number, the contact form link and privacy details and sends no message; the response includes `verified_on` and `expires_on` dates for the details.

### Where does the data live?

DeedArc Ltd is registered in the United Kingdom at 82a James Carter Road, Mildenhall IP28 7DE. Contact and privacy details are on `deedarc.com`; the guest lookup publishes a privacy contact for privacy requests.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 21, 2026 (Evening)](/hermes/mcp/sweeps/sweep-december21-2026-evening)
- [Fox Davidson MCP - UK Property Finance Calculators](/hermes/mcp/servers/external/fox-davidson-uk-mortgage-calculators-mcp/)
- [AllClear Lending MCP - Named Lenders, Real Programs](/hermes/mcp/servers/external/allclear-lending-mcp/)
