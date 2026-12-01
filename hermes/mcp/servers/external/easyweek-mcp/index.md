---
title: "EasyWeek MCP - 54 Booking Tools, 19 of Them Irreversible"
description: "A booking system's whole back office on MCP: 27 read tools, 8 writes and 19 that the vendor itself flags destructive, behind one OAuth scope."
category: "Operations"
stars: "n/a (closed hosted product with an MIT-licensed companion repository, easyweek/easyweek-mcp, 0 stars; official registry io.easyweek/business 1.4.3 and io.easyweek/booking 1.0.0; directory card stamped 2026-11-30T21:01Z)"
added: 2026-11-30
source: "mcp.so feed card /servers/easyweek-mcp, a keyless initialize on https://mcp.easyweek.io/mcp the same day, the protected-resource document, the authorization-server document at api.useruid.com/p/easyweek, the vendor api.md tool reference (54 tools with access annotations), the GitHub repository metadata for easyweek/easyweek-mcp, and the official MCP registry, all read 2026-11-30 between 21:30Z and 23:50Z"
relevance: "★★★"
tags: [bookings, appointments, scheduling, service-business, crm, oauth, remote-mcp, destructive-tools]
last_updated: "2026-11-30"
---

# EasyWeek MCP

**A booking business runs on a schedule, and the schedule is edited dozens of times a day: a client moves an appointment, a staff member takes a break, a review needs an answer, a no-show needs cancelling. EasyWeek puts that back office on MCP in 54 tools, and the number that matters is not the 54 - it is the split the vendor publishes beside every tool: 27 read, 8 write, and 19 flagged destructive. That is the highest irreversible share this catalog has recorded, and it is the right place to start reading a booking server, because cancelling a client's appointment notifies them and cannot be undone.**

```
Server type:   remote Streamable HTTP
Endpoint:      https://mcp.easyweek.io/mcp  (Business server)
Second server: https://booking-mcp.easyweek.io/mcp  (consumer booking server)
Auth:          OAuth 2.1, S256, dynamic registration; scopes mcp:business, mcp:messaging
Tools:         54 in 14 groups: 27 read, 8 write, 19 destructive
Protocols:     the resource document declares 2026-07-28 only
Registry:      io.easyweek/business 1.4.3, io.easyweek/booking 1.0.0
Repository:    github.com/easyweek/easyweek-mcp, MIT, 0 stars
Vendor:        EasyWeek (easyweek.io), booking and business software for service businesses
```

## What answered without an account

A keyless `initialize` on **https://mcp.easyweek.io/mcp** returned **HTTP 401** with the body `{"error":"Unauthorized"}` and this header, which carries both halves of the discovery:

```
WWW-Authenticate: Bearer resource_metadata="https://mcp.easyweek.io/.well-known/oauth-protected-resource",
                  scope="mcp:business mcp:messaging"
```

The protected-resource document answers **200**:

```json
{"resource":"https://mcp.easyweek.io/mcp",
 "authorization_servers":["https://api.useruid.com/p/easyweek"],
 "scopes_supported":["mcp:business","mcp:messaging"],
 "bearer_methods_supported":["header"],
 "resource_documentation":"https://mcp.easyweek.io/api.md",
 "mcp_protocol_versions":["2026-07-28"]}
```

Two things stand out. The server **publishes its own tool reference as a resource**, `api.md`, 43 KB of it, which is where the 54 tools and their access annotations below come from; an operator can read the whole surface before signing in. And the document declares **one protocol revision, 2026-07-28**, rather than a range, which is either a deliberate statement of what this server speaks or a version list that has not been widened yet. The handshake was never negotiated in this pass, because the request is refused at authentication first, so treat that line as the document's claim.

The authorization server lives at **api.useruid.com/p/easyweek**, not at the MCP host, so `mcp.easyweek.io/.well-known/oauth-authorization-server` answers **404**. The correct document answers **200** and is rich: `id.easyweek.app/oauth/authorize` as the authorize endpoint, `authorization_code`, `refresh_token` and **`client_credentials`** grants, S256 only, dynamic registration, revocation, and **fifteen** published scopes:

`openid`, `profile`, `email`, `address`, `contexts`, `bookings`, `clients`, `staff`, `reports`, `mcp`, `mcp:business`, `mcp:messaging`, `mcp:support`, `mcp:support:moderation`, `mcp:website`.

That gap is the design to note: the platform can mint tokens far broader than the MCP resource needs, and the protected-resource document narrows a connection to **two** of them. A client asking for `bookings` or `clients` is asking for the platform API, not this server.

## Fifty-four tools, and the split that matters

The vendor's `api.md` annotates every tool as `read`, `write` or `destructive`, and the counts reconcile exactly: **27 + 8 + 19 = 54** across **14 groups**.

| Group | Tools | Read | Write | Destructive |
| - | - | - | - | - |
| Bookings | 9 | 3 | 2 | 4 |
| Staff | 8 | 3 | 2 | 3 |
| Orders | 5 | 2 | 1 | 2 |
| Reminders | 5 | 3 | 0 | 2 |
| Workspace | 4 | 3 | 0 | 1 |
| Locations | 4 | 2 | 1 | 1 |
| Services | 4 | 2 | 0 | 2 |
| Images | 3 | 0 | 1 | 2 |
| Customers | 3 | 2 | 0 | 1 |
| Messaging | 3 | 3 | 0 | 0 |
| Reviews | 2 | 1 | 0 | 1 |
| Vouchers | 2 | 1 | 1 | 0 |
| Availability | 1 | 1 | 0 | 0 |
| Goods | 1 | 1 | 0 | 0 |

The 19 destructive tools are the ones an owner should read by name, because the vendor's own descriptions are where the consequences live:

`cancel_booking` **cancels a booking and notifies the customer, irreversible, with a confirm step**; `refund_order` **voids the invoice and is irreversible, once per order**; `complete_booking` closes a booking and records its payment to an account; `pay_order` marks an open order paid through a payment account; `reschedule_booking` and `update_booking` move or change a booking one thing per call; `set_staff_working_hours` replaces a staff member's working hours; `remove_image` takes an image off a logo, icon, location, service or staff member; `reply_to_review` answers a review in public; `cancel_staff_invitation` breaks a pending invitation link and frees the seat; `save_staff`, `save_service`, `save_service_category`, `save_customer`, `update_location`, `update_workspace`, `add_image`, `set_reminder_status` and `update_reminder_template` change or delete state with the vendor's own confirm instruction.

The eight writes are narrower: `create_booking`, `create_blocked_spot`, `create_order`, `invite_staff`, `resend_staff_invitation`, `create_voucher_template`, `get_photo_upload_link` (a 30-minute link for a phone upload) and `rescore_marketplace_listing`.

The 27 reads are the ones an assistant can run without asking: bookings by day, location, staff, status; staff and their schedules; services and categories; locations; customers by phone or email; point-of-sale balances; reviews; reminders; message history; workspace and setup status; availability and the earliest free slot; goods; voucher templates.

## Times are the location's clock, and errors are results

The vendor's design decisions are worth stealing in their own right, because they are the two places a booking integration usually breaks.

**Every time argument is the location's wall clock**, written as the location reads it, `YYYY-MM-DDTHH:MM`, with no offset applied by the server: *"for a booking pass the `starts_at` of a free slot from `get_availability` as it is."* A value that does not match its pattern is refused before it reaches EasyWeek, with the pattern in the error. Answers carry times with an offset (`2026-10-25T13:00:00+01:00`) and name the IANA zone. For a service business across a DST boundary that is the difference between a correct reschedule and a lost hour.

**An EasyWeek error comes back as a normal result, not a transport error**, in the shape `{"error": sentence, "status": code, "details"?, "retry_after_seconds"?}`. That means a client reading only the HTTP status will show nothing at all when a call fails at the vendor; the guide's practical advice is that any consumer of this server must read the body. The documented 4xx sentences are precise enough to act on, including `409` for a state that refuses the action and `422` with an `errors` map keyed by the argument names sent.

Lists paginate with `meta{page, per_page, total, has_more}`. There is no MCP-level cursor.

## Two servers, and one of them is not for the owner

EasyWeek publishes a consumer server beside the business one, and the split is the cleanest example of a pattern this catalog keeps finding: **the Booking server** at `booking-mcp.easyweek.io` finds a salon, barber or studio, shows free time and hands back a booking link; the **Business server** at `mcp.easyweek.io` manages the workspace. The owner connects the second and never needs the first.

The registry carries both as first-party records: `io.easyweek/business` at **1.4.3** and `io.easyweek/booking` at **1.0.0**, both remote Streamable HTTP. It also carries a third-party wrapper, `io.usefulapi/easyweek` at **1.0.0** and **1.1.0**, which exposes a subset of bookings and customers through its own host. Same lesson as [Mailshake](/hermes/mcp/servers/external/mailshake-mcp/): read the namespace before the name.

The companion repository, `easyweek/easyweek-mcp`, is **MIT**, carried **0 stars** at the read, and was pushed **2026-11-30T19:33:12Z**, one hour before this entry's probe. It is client configuration and documentation for a hosted server, not the server itself.

## What is not stated

- **No pricing on the MCP page.** The connection is presented as part of an EasyWeek business account; the docs do not publish an MCP-specific price, and this entry does not infer one.
- **No per-tool scopes.** Two scopes exist and the split is by channel, `mcp:business` and `mcp:messaging`, not by read versus write. A connection that can read today's bookings can also cancel one, subject to the client asking first.
- **No measured tool call.** No account was created for this pass, so the 54 tools and their annotations are the vendor's published reference, and the endpoint behaviour at the boundary is measured: 401, the header, the two documents.

## Frequently asked questions

### Which tools should a cautious owner disable first?

The 19 destructive ones, and the vendor's own tool descriptions make the list explicit. `cancel_booking` and `refund_order` are the two that cannot be undone at all; both carry the vendor's instruction to confirm the specific booking or order with the person before calling.

### Does an assistant need a separate credential?

No. OAuth 2.1 with dynamic registration, signed in with the EasyWeek account, scope `mcp:business`. Clients that support fixed headers are not part of the documented path here.

### Are the time zones handled by the server?

By convention, not by conversion. Times are the location's wall clock and the server refuses a value outside its pattern; the client is told to pass a slot's `starts_at` back exactly as `get_availability` returned it.

### Can this run without a browser sign-in?

Not as documented. The only flow published is interactive OAuth; the platform's `client_credentials` grant belongs to EasyWeek's own platform API, and nothing in the MCP documents offers it to this resource.

## See also

- [Operations and scheduling tooling in the external catalog](/hermes/mcp/servers/external/) for the wider scheduling shelf
- [CorpusIQ connectors](/connectors) for the read-only connectors CorpusIQ ships for business data sources
- [EasyWeek MCP tool reference](https://mcp.easyweek.io/api.md) for the full 54-tool table this entry counts
- [EasyWeek MCP repository](https://github.com/easyweek/easyweek-mcp) for the vendor's client setup instructions
