---
title: "Email Platform Pricing MCP - Seven Providers"
description: "Price Klaviyo, Mailchimp, Brevo and four more email platforms at any contact count, with the billing traps that turn a cheap quote into a bigger bill."
category: "Marketing"
stars: "n/a (hosted, keyless, read-only)"
added: 2026-12-09
source: "chatmcp/mcpso issue #9329 filed 2026-12-09T12:34:44Z; POST initialize, tools/list and four tools/call calls against https://espcost.com/api/mcp on 2026-12-09 at 17:05Z; vendor pricing claims verified_at 2026-12-09 inside every response"
relevance: "★★☆"
tags: [mcp, discovery, sweep, midday, email-marketing, pricing, esp, cost, klaviyo, mailchimp, brevo, keyless, calculator]
last_updated: "2026-12-09"
---

# Email Platform Pricing MCP

**Email platform pricing is quoted per contact tier, per send allowance and per billing cycle, so the same 100,000 emails a month costs $82 on one platform and $489 on another.** This server answers that question for seven providers from one endpoint, names the plan it would pick, and attaches the billing rules that make the cheapest sticker wrong at renewal.

```text
Server type:   Hosted, remote
Endpoint:      https://espcost.com/api/mcp
Server:        espcost-mcp 1.0.0, protocol 2025-06-18
Tools:         3
Cost:          none; no account, no key, no session id
Numbers:       list prices in USD, claims verified_at 2026-12-09
```

## The handshake, measured

`initialize` with no credential and no session id answered **200** as **espcost-mcp** version **1.0.0** on protocol **2025-06-18**, and its instructions block names the seven platforms and the verification date before a single call is made: *"Read-only USD pricing for Klaviyo, Mailchimp, Omnisend, Brevo, MailerLite, ActiveCampaign, and Kit. Verified 2026-12-09."* `tools/list` returned **3** tools, every one read-only.

| Tool | What it does |
|---|---|
| `calculate_email_marketing_cost` | Ranked USD quotes for every platform that matches the contact count, send rate, scenario and Shopify filter |
| `compare_email_providers` | Two platforms side by side at the same volume, with the cheaper id, the monthly and annual gap and a comparison URL |
| `get_provider_pricing_details` | One platform's plan ladder, free tier, billing model and the published billing traps at the requested volume |

The inputs are closed and they define the scenario: `contacts` from **0** to **500,000**, `sends_per_month` from **0** to **100** (default **4**), `billing_cycle` of `monthly` or `annual`, `scenario` of `all`, `ecommerce`, `creators`, `b2b` or `smb`, and an optional `shopify_only` filter. Any platform id outside the seven is refused.

## Four calls driven

**At 25,000 contacts and 100,000 monthly emails, the spread between first and last is 6x.** `calculate_email_marketing_cost` at `contacts 25000`, `sends_per_month 4`, `scenario ecommerce`, `billing_cycle monthly` returned seven quotes: **Brevo Starter $82 a month** ($984 a year), **MailerLite Comfort $179** ($2,148), **Kit Creator $199** ($2,388), **Omnisend Standard $282** ($3,384), **Mailchimp Standard $310** ($3,720), **Klaviyo Email $400** ($4,800) and **ActiveCampaign Starter $489** ($5,868). Each row carries an `annual_savings_vs_klaviyo_usd` figure so the ranking is computed against the most expensive option, and four of the seven are flagged `charges_unsubscribed_contacts: true`.

**The head-to-head compares like for like and returns the gap.** `compare_email_providers` on `klaviyo` against `mailchimp` at 25,000 contacts returned **Mailchimp as cheaper by $90 a month, $1,080 a year**, with a comparison URL at `espcost.com/compare/klaviyo-vs-mailchimp`. Klaviyo bills on **active profiles** and states that suppressed profiles with an unsubscribed consent status do not count; Mailchimp counts **unsubscribed and non-subscribed contacts** toward the limit and bills the **peak contact total for the month**, so dropping contacts later in the period does not lower that bill.

**The plan ladder shows the price above the quote.** `get_provider_pricing_details` on `klaviyo` at 25,000 contacts returned **Email $400** and **Marketing $505** on a contact-based model, a free tier capped at **250 active profiles and 500 emails a month**, and the traps written out: paid plans do not stop sending when the profile limit is passed, the account is moved to a higher profile tier on the next cycle, and the optional automatic upgrade on message volume is a **separate** mechanism from the profile-limit upgrade.

**The calculator is honest about its ceiling.** At **500,000** contacts only two platforms return a number, **Brevo Professional $1,479 a month** ($17,748 a year) and **Kit Creator $2,499** ($29,988), while the other five return `status: custom_quote` with null prices rather than a made-up figure. At **0** contacts in the `creators` scenario exactly two free plans remain, MailerLite Free and Kit Free, both at **$0**. A request at **600,000** contacts is refused with `isError: true` and the text *"contacts: maximum is 500000"*, inside an HTTP **200**.

Switching the same 25,000-contact scenario to `billing_cycle annual` moves four of the seven: Brevo **$73.75** a month, MailerLite **$161.10**, Kit **$166** and ActiveCampaign **$391**, while Klaviyo, Mailchimp and Omnisend return the monthly figure unchanged with an annual total at exactly twelve times it.

## Why this matters for operators

Platform choice is usually made on a free trial and renewed on a tier that was never modelled at the current list size.

- **The bill is quoted at your list size, not at a package.** Contact count and send rate are the two variables that move the price, and both are inputs.
- **The billing model travels with the number.** Whether unsubscribed contacts are charged is a field on every row, and it is what makes two quotes at the same price different in practice.
- **The free tier is priced too.** Profile caps and email allowances are returned, so the step from free to paid is visible before you cross it.
- **The refusal is explicit.** Five of seven providers return `custom_quote` at the top of the range, which is a truthful answer where a fabricated number would be worse.

## Limits recorded

- **List prices, not quotes.** Every response states `verified_at 2026-12-09` and links the vendor pricing page; a sales offer, an annual prepay or a discount code is not modelled.
- **Seven platforms only.** Constant Contact, Sendinblue's successors, HubSpot and Braze are not in the enumeration.
- **No annual discount on three platforms.** Klaviyo, Mailchimp and Omnisend return the same monthly figure on the annual cycle, so a discount there is not surfaced.
- **500,000 contact ceiling.** Above it the tool refuses rather than extrapolating, and five providers already return `custom_quote` at the ceiling.
- **Pricing only.** There is no deliverability, feature or migration data, so a decision on this tool alone is a decision on price.

## FAQ

### Does ESP Cost MCP need an account or an API key?

No. `initialize`, `tools/list`, `calculate_email_marketing_cost`, `compare_email_providers` and `get_provider_pricing_details` all answered with no credential and no session id on 2026-12-09, and every response carried `verified_at: 2026-12-09`.

### What does email marketing cost at 25,000 contacts?

At 25,000 contacts and four sends per contact each month (100,000 emails), monthly billing returned **Brevo $82**, MailerLite **$179**, Kit **$199**, Omnisend **$282**, Mailchimp **$310**, Klaviyo **$400** and ActiveCampaign **$489** a month, or **$984** to **$5,868** a year.

### Which platform is cheaper, Klaviyo or Mailchimp?

At **25,000 contacts** Mailchimp came back **$90 a month and $1,080 a year cheaper** than Klaviyo. The comparison also states the billing rule behind the gap: Klaviyo bills on active profiles and excludes suppressed unsubscribed profiles, while Mailchimp counts unsubscribed contacts and bills the peak contact total for the month.

### What happens above 500,000 contacts?

The tool refuses. Brevo returns **$1,479** a month and Kit **$2,499**, the other five return `custom_quote` with no price, and a request at 600,000 contacts comes back as an error reading *"contacts: maximum is 500000"* inside an HTTP 200 envelope.

## See Also

- [Mailercloud MCP - Email Marketing Operations](/hermes/mcp/servers/external/mailercloud-mcp/) - the operations inside the platform once the tier is chosen
- [Email Love MCP - Newsletter Templates and Source](/hermes/mcp/servers/external/email-love-mcp/) - the creative side of the same send
- [SOC 2 Cost MCP - Audit and Platform TCO](/hermes/mcp/servers/external/costofsoc2-mcp/) - the same discipline applied to a compliance purchase, renewal included
