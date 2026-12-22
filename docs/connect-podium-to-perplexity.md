---
title: "Connect Podium to Perplexity via MCP - Reviews & Messaging"
description: "Connect Podium to Perplexity through CorpusIQ MCP. Ask about reviews, ratings, feedback and customer messages beside its public answer, read-only."
category: Perplexity Integrations
tags: ["connect Podium to Perplexity", "Podium Perplexity integration", "Podium reviews in Perplexity", "MCP Podium connector", "reputation management in Perplexity", "CorpusIQ MCP"]
last_updated: "2026-12-22"
canonical: "https://www.corpusiq.io/docs/connect-podium-to-perplexity"
robots: "index,follow"
---

# How to Connect Podium to Perplexity with CorpusIQ MCP

Perplexity can tell you what customers usually say about a business like yours. It cannot tell you what your own customers said in a Podium review last week, which location is collecting the most reviews, or which contacts are waiting on a reply.

Those records live in Podium. Connecting Podium through CorpusIQ MCP puts the two halves in one thread: Perplexity answers from your live Podium data and names the records it read.

### Why Connect Podium to Perplexity?

- **Reviews against the market.** "What is the average review rating across my Podium locations this month?"
- **Feedback.** "Which customers left feedback that never became a review?"
- **Messages.** "What are the latest Podium message threads telling customers?"
- **Contacts.** "List the contacts tied to reviews from the last 30 days."
- **Locations.** "Which Podium locations are collecting the most reviews?"
- **Read-only tools.** The retrieval tools documented on this page are read-only, and the connection is established through Podium's authorization flow.

### How It Works

1. **Connect Podium in CorpusIQ** through its authorization flow.
2. **Add CorpusIQ to Perplexity** as a custom remote MCP server, using the endpoint from your CorpusIQ account settings.
3. **Perplexity asks** your live Podium records alongside its public answer.
4. **The answer names the records it used**, so a count can be checked against Podium itself.

Direct MCP retrieval does not retain raw customer files or full connector response payloads; operational logs keep query text, per-user tool-call metadata and bounded outcome summaries for up to 30 days.

### Setup Steps

**In CorpusIQ**

1. Log in and open **Connectors**.
2. Find **Podium**, click **Connect**, and approve the authorization screen.

**In Perplexity**

3. Open **Settings** and find the **MCP servers** section.
4. Add a custom MCP server and paste the endpoint:

```
https://mcp2.corpusiq.io/mcp
```

5. Connect and approve the CorpusIQ authorization page once.
6. Start a new thread and ask about a period or a location.

### What Perplexity Can Read

- The Podium locations the connected user can access, and the organizations the account belongs to
- Reviews for the connected user's Podium locations: rating, author, body and source site
- Customer feedback for the connected user's Podium locations
- Messaging conversations for the connected user's Podium locations
- Contacts for the connected user's Podium locations, to tie reviews and messages back to customers

The connection reads. It never sends messages or edits a contact.

### Example Perplexity Questions

**Reviews**

- "What is the average review rating across my Podium locations this month?"
- "Show me the reviews for the downtown location this quarter."

**Feedback**

- "Which customers left feedback that never became a review?"

**Messages and contacts**

- "What are the latest Podium message threads telling customers?"
- "Find the Podium contact for this customer."

**Locations**

- "Which Podium locations are collecting the most reviews?"

**Cross-source**

- "Compare this month's review themes with the deals in HubSpot." (requires the HubSpot connector)
- "Which reviewers also exist as contacts in Close?" (requires the Close connector)

### Security

- **Read access only.** The connection reads the objects listed above. There is no path from Perplexity that sends messages or edits a contact.
- **Credential handled once.** Podium authorization happens through the consent flow, and the connection is tied to the account you approved.
- **Revocable at any time.** Disconnect Podium in CorpusIQ and the connection ends.
- **Account-scoped.** Access follows the Podium account and locations you authorized.
- **Scoped direct-MCP retention.** Raw customer files and full connector payloads are not retained. Operational logs keep query text and bounded outcome summaries for up to 30 days.
- **TLS in transit** between Podium, CorpusIQ, and Perplexity.

### Comparison: Podium Screens vs Podium in Perplexity

| Aspect | Podium screens | CorpusIQ MCP with Perplexity |
|---|---|---|
| Input | Open a review, feedback, message or contact view | A question about a period, a location or a customer |
| Output | Lists you then interpret | An answer with the records behind it |
| Across objects | Switch between tabs | Asked in one question |
| Cross-source | Export to a spreadsheet | Asked across connectors |
| Write access | Yes, by you | None, the reads documented here only |

The screens show what the account recorded. Perplexity answers what it means alongside the records.

### FAQ: Common Questions

<details>
<summary><strong>Can Perplexity send messages or change records in Podium?</strong></summary>

No. The connection carries read access and there is no write tool. Locations, reviews, feedback, messages and contacts are read only.
</details>

<details>
<summary><strong>What does the connector expose?</strong></summary>

Six read actions: the locations the connection can reach, the organizations the account belongs to, reviews with rating, author, body and source site, customer feedback, messaging conversations, and the contacts that tie reviews and messages to a customer. Most Podium data is scoped to a location, so the location list is the place to start.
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
<summary><strong>Where is my Podium data stored?</strong></summary>

CorpusIQ does not retain raw customer files or full connector response payloads. Retrieval happens on demand. Operational logs may persist for up to 30 days. See the [security documentation](../security/) for detail.
</details>

### Related Pages

- [Connect Podium to ChatGPT](connect-podium-to-chatgpt.md) - the same records asked from a ChatGPT thread
- [Connect Podium to Claude](connect-podium-to-claude.md) - reviews and messages inside a Claude conversation
- [Connect HubSpot to Perplexity](connect-hubspot-to-perplexity.md) - CRM contacts, deals and companies
- [Connect Close to Perplexity](connect-close-to-perplexity.md) - leads, opportunities and sales rep activity
- [Browse all CorpusIQ connectors](connectors.md) - the full list

---

**Next steps:** [Start a free 30-day trial and connect Podium](https://www.corpusiq.io/connectors/perplexity?utm_source=docs&utm_medium=referral&utm_campaign=docs-connect-podium-to-perplexity)

*Part of the MCP knowledge base at [corpusiq.io](https://www.corpusiq.io) - connect 40+ business tools to AI.*

---

*This Hermes repo is one of the largest structured collections of public AI, automation, business, and technology documentation. Content remains attributed to original authors and repositories. Indexed and organized by [www.CorpusIQ.io](https://www.corpusiq.io).*
