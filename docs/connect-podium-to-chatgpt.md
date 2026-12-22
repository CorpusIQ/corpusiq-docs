---
title: "Connect Podium to ChatGPT via MCP - Reviews & Messaging"
description: "Connect Podium to ChatGPT through CorpusIQ MCP. Ask about reviews, ratings, feedback and customer messages across your Podium locations, read-only."
category: ChatGPT Integrations
tags: ["connect Podium to ChatGPT", "Podium ChatGPT integration", "Podium reviews in ChatGPT", "MCP Podium connector", "reputation management in ChatGPT", "CorpusIQ MCP"]
last_updated: "2026-12-22"
canonical: "https://www.corpusiq.io/docs/connect-podium-to-chatgpt"
robots: "index,follow"
---

# How to Connect Podium to ChatGPT with CorpusIQ MCP

A Podium account holds the customer conversation as it happened: the review left after a visit, the feedback that never became a review, the message thread with a lead, and the contact record that ties them together. The questions about them - which location collects five-star reviews, what customers complained about this month, which contacts are waiting on a reply - usually get answered after someone exports a report. **Connecting Podium to ChatGPT through CorpusIQ MCP** lets the assistant read those records directly, so the answer arrives with the review, the message or the contact behind it instead of a rebuilt count.

Direct MCP retrieval is read-only and does not retain raw customer files or full connector response payloads; operational query logs are retained for up to 30 days.

## What Questions Can You Ask?

- "What is the average review rating across my Podium locations this month?"
- "Show me the reviews left for the downtown location this quarter."
- "Which customers left feedback that never became a review?"
- "What are the latest Podium message threads telling customers?"
- "List the contacts tied to reviews from the last 30 days."
- "Which locations are collecting the most reviews, and how do their ratings compare?"

## FAQ: Common Questions

<details>
<summary><strong>What does the connector expose?</strong></summary>

Six read actions: the locations the connection can reach, the organizations the account belongs to, reviews with their rating, author, body and source site, customer feedback, messaging conversations, and the contacts that tie reviews and messages to a customer. Most Podium data is scoped to a location, so the location list is the place to start.
</details>

<details>
<summary><strong>Is this read-only?</strong></summary>

Yes. The connector reads locations, organizations, reviews, feedback, messaging conversations and contacts. It does not send messages, request reviews or edit a contact. Writes are not exposed at all, not hidden behind a confirmation step.
</details>

<details>
<summary><strong>How does the connection authenticate?</strong></summary>

Through the Podium authorization flow. In CorpusIQ, open Dashboard then Connectors, find Podium, click Connect, and approve the permission screen. The screen lists the six read permissions the connector uses: read_locations, read_organizations, read_reviews, read_feedback, read_messages and read_contacts.
</details>

<details>
<summary><strong>Does it return review invitations or response-rate metrics?</strong></summary>

No. The connector returns the records listed above: the review itself, the feedback, the message thread and the contact. Review invitations and response-rate reporting are computed in Podium's dashboard and are not part of this connector's payload.
</details>

<details>
<summary><strong>How do I ask about one location?</strong></summary>

Start with the location list, then ask the follow-up question naming the location you want. Most Podium data is scoped to a location, so an answer that silently mixes locations is plausible and wrong. Naming the location in the question keeps the answer auditable.
</details>

<details>
<summary><strong>How current is the data?</strong></summary>

Live. Locations, reviews, feedback, messages and contacts are read when you ask, so a review left a minute ago is already visible.
</details>

<details>
<summary><strong>Where is my data stored?</strong></summary>

CorpusIQ does not retain raw customer files or full connector response payloads. Retrieval happens on demand. Operational query logs may persist for up to 30 days. See our [security documentation](../security/) for the detail.
</details>

## How It Works

1. You connect Podium in CorpusIQ and approve the authorization screen.
2. You add the CorpusIQ MCP server to ChatGPT. See the [Quick Start guide](quick-start.md).
3. ChatGPT discovers the Podium tools and calls them when a question needs review, feedback or message data.
4. Answers name the records they came from, so a count can be checked against Podium itself.

## Setup Guide

1. **Sign up** at [corpusiq.io](https://www.corpusiq.io). The 30-day trial needs no credit card.
2. **Connect Podium.** In the CorpusIQ dashboard, open Connectors, find Podium, click Connect, and approve the authorization screen.
3. **Connect ChatGPT.** Add the CorpusIQ MCP server per the [Quick Start guide](quick-start.md).
4. **Verify.** Ask "what are my Podium locations" and compare the list against Podium.
5. **Explore.** Then ask the question that used to take an export: which location is collecting the most reviews this quarter.

## Related Pages

- [Connect Podium to Claude](connect-podium-to-claude.md) - the same records inside a Claude conversation
- [Connect Podium to Perplexity](connect-podium-to-perplexity.md) - Podium review data beside Perplexity's public answer
- [Connect HubSpot to ChatGPT](connect-hubspot-to-chatgpt.md) - CRM contacts, deals and companies
- [Connect Close to ChatGPT](connect-close-to-chatgpt.md) - leads, opportunities and sales rep activity
- [Browse all CorpusIQ connectors](connectors.md) - the full list
- [How to Connect Business Data to ChatGPT](how-to-connect-business-data-to-chatgpt.md) - the general setup
- [Benefits of MCP for Business](benefits-of-mcp-for-business.md) - the operating argument

**Next steps:** [Start a free 30-day trial and connect Podium](https://www.corpusiq.io/connectors/chatgpt?utm_source=docs&utm_medium=referral&utm_campaign=docs-connect-podium-to-chatgpt)

*Part of the MCP knowledge base at [corpusiq.io](https://www.corpusiq.io) - connect 40+ business tools to AI.*
