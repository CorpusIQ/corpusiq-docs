---
title: "Bizabee MCP - A Landing Page From One Sentence"
description: "Two keyless tools that turn a business description into a hosted lead page in about 75 seconds, with a seven-day guest draft and a claim link."
category: "Commerce & E-Commerce"
stars: "n/a (hosted; free tier with welcome credits, Pro $20/mo)"
added: 2026-12-02
source: "The mcp.so feed card filed 2026-12-02T09:51Z and the chatmcp/mcpso queue filing #8642 beside it; keyless initialize and tools/list on https://mcp.bizabee.com/mcp; one full generation driven from create_landing_page through four status polls to a live preview; the generated page read at https://www.buzland.co/l/scottsdale-mobile-dog-grooming; the official MCP registry record com.bizabee/landing-page-builder 1.0.0 and 1.0.1; and the vendor pricing page"
relevance: "★★"
tags: [mcp, discovery, sweep, night, landing-pages, lead-generation, publishing, keyless, smb]
last_updated: "2026-12-02"
---

# Bizabee MCP

**Most page tools in this catalogue publish something you already made. Bizabee makes the page.** Give it one sentence about a business and it writes the sections, the headline, the offer and the form, hosts the result, and hands back a preview link plus a claim link. Two tools, no credential, about seventy-five seconds on a one-paragraph brief.

That is a different job from [HTML Pub](/hermes/mcp/servers/external/htmlpub-mcp/), which ships HTML you wrote to your own domain, and from [Yapp](/hermes/mcp/servers/external/yapp) and Just Publish, which turn an artifact into a URL. Those assume a design exists. This one assumes the owner has a sentence.

```
Server type:   remote Streamable HTTP, two tools
Endpoint:      https://mcp.bizabee.com/mcp
Auth:          none for the guest tier
Server:        Bizabee 1.30.0
Tools:         create_landing_page, get_generation_status
Draft life:    7 days from creation (expires_at returned on every poll)
Registry:      com.bizabee/landing-page-builder 1.0.1 latest (1.0.0 published 09:38:15Z, 1.0.1 at 09:45:40Z)
Pricing:       Free $0 with welcome credits; Pro $20/mo; Scale $99/mo
```

## What answered without a credential

A keyless `initialize` returned **200** naming the server `Bizabee` version **1.30.0** on protocol **2025-06-18** - the endpoint's own version, which does not match the registry's **1.0.1**, and both numbers are recorded rather than reconciled, with tools, resources and prompts capabilities declared, and an instruction string that states the whole contract in four sentences:

> Bizabee creates professional, mobile-friendly landing pages for businesses (lead-generation pages, booking pages, campaign pages, and simple business sites). ... Flow: create the draft from whatever the user has already told you, then poll generation status until status is 'ready' (usually 1-2 minutes). The hosted preview_url is not live while building and is only returned once status is 'ready', so share preview_url and claim_url when the page is ready. Drafts are temporary guest pages; claiming transfers the draft to a Bizabee account where the user can edit, publish, and optionally run ad campaigns.

A keyless `tools/list` returned exactly **two** tools with full schemas:

| Tool | Required | Optional | Returns |
|---|---|---|---|
| `create_landing_page` | `description` | `business_name`, `website_url`, `goal` (`leads` \| `bookings` \| `sales` \| `awareness`), `language` | `page_id`, `status: queued`, `claim_url`, `poll_after_ms` 25000, `ownership_status: guest` |
| `get_generation_status` | `page_id` | none | `status`, `stage`, `progress_percent`, `preview_url`, `claim_url`, `expires_at`, plus a `user_message` written for the owner |

**The MCP surface is narrower than the product, and that is worth saying plainly.** The vendor's homepage sells lead pages plus social posts that Bizabee writes, schedules and publishes, with pixel and UTM tracking. The MCP server exposes the pages half only. There is no tool that creates a post, schedules one, or reads analytics.

## The generation, driven end to end

One call, with the smallest useful brief and `goal: bookings`:

```json
{"description": "A dog grooming salon in Scottsdale Arizona offering mobile appointments, priced from $60.",
 "goal": "bookings"}
```

It answered **200** in about a second with `status: queued`, a `page_id`, a `claim_url` carrying a signed token, `ownership_status: guest`, and `poll_after_ms: 25000`. Three polls later, at roughly **75 seconds**, the page was ready:

| Poll | Status | Stage |
|---|---|---|
| 1 | `generating` | Writing your Feature Grid section… |
| 2 | `generating` | Adding visuals - 1 of 4 ready |
| 3 | `ready`, `progress_percent` 100 | preview URL returned |

The stage strings are the useful part for a client: they are written for a person waiting, and they tell you the order of work (structure first, then images).

## What the generated page actually is

The preview answered **200** at **381,778 bytes** with the description turned into a real page:

- **Title and headline:** `My business - We bring dog grooming to your doorstep`, with the H1 `We bring dog grooming to your doorstep`. The headline is the vendor's rewrite of the brief, not the brief.
- **Sections:** *Why Choose Mobile Grooming*, *Mobile grooming in Scottsdale*, *Schedule Your Grooming*.
- **The offer survived:** the `$60` from the brief is on the page, and the calls to action are **Book Now** and **Book a Visit**.
- **A working form:** eight named fields (`slug`, `campaign_id`, `source`, `name`, `email`, `phone`, `topic`, `message`) submitting to a thank-you action across `submitLandingPageForm`.
- **Structured data:** a `LocalBusiness` JSON-LD block carrying the name, the description and a hero image served from the vendor's image resolver.
- **Tracking scaffolding:** `gtag` and `fbq` calls are present and unconfigured, which matches the pricing page's promise that pixels are a paid-tier setting.

## The limits, measured rather than discovered later

- **Guest pages expire.** Every status poll carried `expires_at` **2026-12-09T10:05:44Z**, seven days from creation. Claiming transfers the draft to an account; until then the page is temporary.
- **The free page carries a badge.** The guest tier renders a *Powered by Bizabee.com* line in the footer.
- **It is public and indexable while it lives.** No `robots` meta was present, so a guest page is a genuinely public URL that a crawler may keep after expiry.
- **A missing phone number becomes a fake one.** No phone was supplied, and the page printed **`(555) 000-0000`** rather than omitting the field. A live page with an invented number is worse than a page without one, and this is the one defect worth fixing before you share a link.
- **The business name defaults literally.** With `business_name` omitted the page and its JSON-LD read *My business*. Pass `business_name` every time.
- **Custom domains are paid.** Free and Pro pages live on the vendor's host (`buzland.co`); a custom domain is a Pro feature at **$20 a month**, which also carries **6 landing pages a month**, **100 credits** and one brand. **Scale** at **$99 a month** raises that to five brands, **400 credits** and ten domains.
- **Not tested:** where a submitted lead lands. The form posts, but the destination belongs to a claimed account and this pass did not create one, so the lead-delivery path is unverified rather than working.

## Where it fits

This is a first-page tool, not a website. The owner who has a service, a price and a service area but no site gets a credible booking page inside two minutes, and the page carries the price and a form rather than a brochure. It is the same shelf as **Convika**, a landing-page ops platform behind OAuth 2.1 with version history and custom domains, and [HTML Pub](/hermes/mcp/servers/external/htmlpub-mcp/) by Leadpages on the enterprise end; Bizabee sits at the smallest end, where the input is a sentence and the account is optional until the owner wants to keep the page.

## Setup

```bash
claude mcp add --transport http bizabee https://mcp.bizabee.com/mcp
```

Any Streamable HTTP client takes the same URL with no header. Ask for the page with `business_name`, `goal` and a phone number in the description, then poll `get_generation_status` on the returned `page_id` until `status` reads `ready`.

## Frequently asked questions

### Does Bizabee MCP need an API key or an account?

Not for a draft. A keyless `initialize` answered **200**, `tools/list` listed both tools, and `create_landing_page` generated a hosted page with no credential and no sign-up. The account only enters when the owner claims the page to keep it, edit it, point a domain at it or run ads.

### How long does a page take?

About **75 seconds** on a one-sentence brief: one queued response, two generating polls, then ready with a preview URL. The server's own guidance is one to two minutes, and it asks clients to poll every 25 seconds.

### Can the assistant choose the page type?

Yes. `goal` takes `leads`, `bookings`, `sales` or `awareness`, and the brief above used `bookings` to get a scheduling call to action. The other optional fields are `business_name`, `website_url` and `language`.

### Is the page mine?

The draft is a guest page with a `claim_url` that carries a signed token and expires in seven days. Claiming it transfers ownership into a Bizabee account, where publishing, custom domains and ads become available on the paid tiers.

## See also

- [HTML Pub MCP](/hermes/mcp/servers/external/htmlpub-mcp/) - publish HTML you already wrote to a live page on your own domain.
- [Yapp MCP](/hermes/mcp/servers/external/yapp) - turn a page, PDF or report into a public URL in seconds.
- [External MCP Server Catalog](/hermes/mcp/servers/external/) - the full shelf, including Convika, Just Publish and EdgeOne Pages on the page-publishing side.
- [Clearcut MCP](/hermes/mcp/servers/external/clearcut-mcp/) - what the labels on the products you sell actually mean, which is the other half of selling a service to a local customer.
