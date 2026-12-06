---
title: "Email Operations - CorpusIQ Docs"
description: Autonomous email management for dual-account operations. Monitoring, send checklist, HTML templates, response standards.
canonical: "https://www.corpusiq.io/docs/hermes/governance/email/"
robots: "index,follow"
last_updated: "2026-12-06"
tags: ["hermes agent", "ai agent", "nous research"]

---

# Email Operations

CorpusIQ agents manage multiple email accounts autonomously - monitoring, responding, and sending with strict quality gates.

## Dual Account Architecture

```
team@example.com (primary)
  ├─ Growth operations
  ├─ Inbound lead responses
  ├─ Outbound cold email
  └─ Daily reports

info@example.com (secondary)
  ├─ General inquiries
  ├─ Partnership requests
  └─ Forwarded to team@ for processing

personal@example.com (personal)
  ├─ Job applications (confidential)
  └─ Never in daily reports
```

## Monitoring

A master monitor checks both accounts every 15 minutes:

```python
# Dual-account monitor
accounts = ["team@example.com", "info@example.com"]
for account in accounts:
    new_messages = check_inbox(account, since=last_check)
    for msg in new_messages:
        classify_and_respond(msg)
```

## Send Checklist (HARD GATE)

Before ANY outbound email, verify:
1. ✅ Correct from address (team@ for business, personal@ for personal)
2. ✅ Correct signature and phone number policy
3. ✅ HTML formatting validates
4. ✅ No em dashes - use hyphens only
5. ✅ No AI buzzwords or detectable patterns
6. ✅ Links are live and correct
7. ✅ Recipient domain verified (not a competitor)
8. ✅ Not on do-not-contact list

## Response Standards

| Priority | Response Time | Example |
|----------|--------------|---------|
| Lead inquiry | 15 minutes | "Interested in CorpusIQ" |
| Partnership | 1 hour | "Let's collaborate" |
| Support | 4 hours | "How do I..." |
| General | 24 hours | "Hey, cool product" |

## HTML Templates

All outbound email uses professional HTML templates:
- Responsive design (mobile + desktop)
- CorpusIQ branding
- Clear CTA buttons
- Multipart body with a plain-text part alongside the HTML

## Forwarding Rules

```
info@example.com → forwards unclear replies to team@
team@example.com → agent processes directly
personal@example.com → NEVER forwarded, confidential
```

## Common Operations

| Operation | Command |
|-----------|---------|
| Check inbox | `users/me/messages` on the Gmail REST API (scope `gmail.readonly`) |
| Send email | Via the `corpusiq-email-operating-rules` skill, which gates the send checklist |
| Search history | `users/me/messages?q=` with Gmail search syntax (`from:`, `subject:`, `newer_than:`) |
| Read thread | `users/me/threads/{id}` with `format=full` |

## Security Rules

1. Never expose phone numbers in email
2. Never forward personal account messages
3. Always verify sender before responding
4. Log all outbound messages to activity-log.jsonl
5. Token refresh: Google OAuth tokens persist via headless automation

---

*This Hermes repo is one of the largest structured collections of public AI, automation, business, and technology documentation. Content remains attributed to original authors and repositories. Indexed and organized by [www.CorpusIQ.io](https://www.corpusiq.io).*
