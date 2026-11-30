---
title: "Connect Calendly to ChatGPT via MCP - Booked Meetings"
description: "Connect Calendly to ChatGPT through CorpusIQ MCP. Ask which demos were booked, who showed up, and which event types fill the week."
category: ChatGPT Integrations
tags: ["connect Calendly to ChatGPT", "Calendly ChatGPT integration", "MCP Calendly connector", "Calendly data to ChatGPT", "meeting booking analysis", "CorpusIQ MCP"]
last_updated: "2026-11-30"
canonical: "https://www.corpusiq.io/docs/connect-calendly-to-chatgpt"
robots: "index,follow"
---

# How to Connect Calendly to ChatGPT with CorpusIQ MCP

A booking link is a record of intent. Someone chose a slot, answered the intake questions, and either showed up or did not. Most teams never read that record as data, because it lives in a tool nobody reports from.

Connecting Calendly through CorpusIQ MCP turns the booking history into something you can question in plain English inside ChatGPT, next to the CRM and revenue figures that explain what those meetings were worth.

## What Questions Can You Ask?

**Booked versus held**

- "How many demos were booked last month, and how many actually happened?"
- "Show me every discovery call from the last 30 days with the invitee name."
- "Which day of the week has the most cancellations?"

**Event mix**

- "How many bookings did each event type take this quarter?"
- "Which event type has the worst attended-to-booked ratio?"
- "What is my availability across the next two weeks?"

**Intake quality**

- "Summarise the intake answers from the demo calls booked this month."
- "Which prospects said their team was larger than 50 when they booked?"

**Cross-source**

- "For meetings with accounts that have an open deal, how did the deal stage change afterwards?" (requires the HubSpot or Close connector)
- "Which campaign sent the most people to the demo link last quarter?" (requires an ads connector)

## FAQ: Common Questions

<details>
<summary><strong>Can ChatGPT book, reschedule or cancel a meeting?</strong></summary>

No. The connection reads events, invitees, event types and availability. Creating, rescheduling, cancelling and inviting are not available, and no write permission is requested at the consent screen.
</details>

<details>
<summary><strong>Does it work with a free Calendly account?</strong></summary>

Yes. Any Calendly tier can be connected. How much history comes back depends on what the account holds.
</details>

<details>
<summary><strong>Why are invitee answers missing on some events?</strong></summary>

Calendly exposes intake answers only for event types where you enabled custom questions. Events booked through a link without questions return the invitee record and nothing more.
</details>

<details>
<summary><strong>I run a personal and a work Calendly account. Which one does it read?</strong></summary>

Whichever account you approved. Each account is authorized on its own, so connect both if the bookings you need are split across them.
</details>

<details>
<summary><strong>How current is the data?</strong></summary>

Live. Events are read at the moment you ask, so a booking made an hour ago is visible to the next question.
</details>

<details>
<summary><strong>What is retained after a query?</strong></summary>

Direct MCP retrieval does not retain raw customer files or full connector response payloads. Operational query logs keep query text and bounded outcome summaries for up to 30 days.
</details>

## How It Works

1. You connect Calendly in the CorpusIQ dashboard and approve the read permissions on Calendly's consent screen.
2. CorpusIQ exposes scheduled events, event types, invitees, availability and profile details as MCP tools.
3. You add the CorpusIQ MCP server to ChatGPT. See the [Quick Start guide](quick-start.md).
4. ChatGPT retrieves the matching events and answers from them.
5. The answer names the event type or period it used, so the figure can be checked against Calendly.

## Setup Guide

1. **Sign up** at [corpusiq.io](https://www.corpusiq.io). The 30-day trial needs no credit card.
2. **Connect Calendly.** Dashboard, then Connectors, then Calendly, then sign in and approve the read access the consent screen asks for.
3. **Connect ChatGPT.** Add the CorpusIQ MCP server per the [Quick Start guide](quick-start.md).
4. **Verify.** Ask "how many events were booked through each event type this quarter". Real event type names mean the connection is live.
5. **Explore.** Then ask which booked demos never happened, which is the question a booking dashboard does not answer directly.

## Related Pages

- [Calendly connector reference](connectors/calendly.md) - what the connection can see and the per-account scoping rule
- [Connect Calendly to Claude](connect-calendly-to-claude.md) - the same booking questions in Claude Desktop
- [Connect Calendly to Perplexity](connect-calendly-to-perplexity.md) - bookings beside outside market context
- [Connect Close to ChatGPT](connect-close-to-chatgpt.md) - the pipeline those booked calls feed
- [Connect HubSpot to ChatGPT](connect-hubspot-to-chatgpt.md) - deals and contacts behind each meeting
- [Connect Google Analytics to ChatGPT](connect-google-analytics-to-chatgpt.md) - the campaigns that send people to the booking link
- [Browse all CorpusIQ connectors](connectors.md) - the full list
- [How to Connect Business Data to ChatGPT](how-to-connect-business-data-to-chatgpt.md) - the general setup

---

**Next steps:** [Start a free 30-day trial and connect Calendly](https://www.corpusiq.io/connectors/chatgpt)

*Part of the MCP knowledge base at [corpusiq.io](https://www.corpusiq.io) - connect 40+ business tools to AI.*
